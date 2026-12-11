---
title: "Concurrent writes: two validators, one plume"
subtitle: "GeoStack · Geo-Apps & Serving · chapter 13, built · 11 December 2026"
short_title: "13 · Concurrent writes, built"
description: "The thirteenth chapter of the geo-apps course, built. It starts from a methane plume that one validator confirmed and another rejected two minutes later without seeing the first verdict, so the alert went out and the record of the confirmation vanished; and it teaches concurrent writes on geoapps: guarding a write on what the person saw, locking a row for the length of a request, verdicts as append-only rows with an audit trail, optimistic locking with a version column for the rows people edit, conflicts as answers the app shows, and idempotency keys that make retries safe. Every step runs on PostgreSQL 16 with SQLAlchemy and FastAPI."
label: "course-geo-apps-ch13-built"
date: "2026-12-11"
keywords: ["geo-apps", "concurrency", "optimistic locking", "audit log", "idempotency", "PostgreSQL", "SQLAlchemy", "FastAPI"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The thirteenth chapter of the [geo-apps](#course-geo-apps) course, built.
It takes the card for [concurrent writes](#course-geo-apps-ch13) and works through it on geoapps, starting from a plume that two validators decided in opposite ways, two minutes apart, with the second never seeing the first.
Along the way we guard every write on what the person saw, keep verdicts as rows that are never edited, put a version on the rows people do edit, turn a conflict into an answer the app can show, and make a retried request harmless.

+++

:::{important} TL;DR
- Last write wins loses work silently: in the build, a confirmation at 10:05 raised an alert, a rejection at 10:07 overwrote it, and the database kept no trace that anybody had confirmed the plume.
- Guarding a write on what the person saw (`WHERE status = 'predicted'`) turns the second save into zero rows updated, which the API answers with a 409 and the app shows as "someone decided this first".
- Inside one request the guard needs the row's lock: two verdicts 50 ms apart without `FOR UPDATE` both succeeded and left two labels, and with it the second waited 0.16 s and was refused.
- Verdicts are append-only rows carrying who, when, confidence, model version and code SHA; rows people edit carry a `lock_version` with one owner, because a trigger and the ORM both bumping it made the next save from the form fail every time.
- An idempotency key makes a retry return the first answer: without one, a retried successful verdict came back as a 409, and with one it came back as the same 200 and the same label.
:::

(course-geo-apps-ch13-built-problem)=
## The problem: confirmed at 10:05, rejected at 10:07

On 5 December 2026, at about 10:00, Lucía and Tom both opened detection 4129 in the review queue, a plume over a tank battery in the Permian from an EMIT scene two days earlier.
Lucía looked at the enhancement map and the wind, decided it was a plume, and confirmed it at 10:05; the confirmation raised an alert to the team's watchlist.
Tom, looking at the same candidate in his tab, thought the shape followed a cloud shadow and rejected it at 10:07.
The review app of the time saved a verdict by writing the detection's status.
So the detection ended up `rejected`, the alert about it had already gone out, and nothing in the database recorded that Lucía had ever confirmed it.

Neither person did anything wrong, and neither request failed.
The problem is that Tom's save was based on a detection that had changed under him, and the app neither noticed nor kept what it overwrote.
That is the card's sentence in practice: two people must never silently overwrite each other, every change is checked against what the person saw, and every change is written down for good.
So the question for this chapter is how geoapps lets several people decide the same queue at once without losing a decision, and without making them wait for each other.

geoapps is the course's running example ([](#course-geo-apps-running-example)), and this chapter serves stage 4 (*Validation*) ([](#tbl-course-geo-apps-stages)).
It builds on [chapter 6](#course-geo-apps-ch6) for the API's error contract, on [chapter 12](#course-geo-apps-ch12) for the review queue and its verdicts, and on [chapter 9](#course-geo-apps-ch9-built) for knowing who each validator is.
The database side is [databases chapter 17](#course-databases-ch17-built), where two *loaders* collided at five in the morning; here the writers are people, and a person's transaction cannot stay open for the five minutes they spend thinking.
The ids, names and times are illustrative, and every result below comes from running the steps on PostgreSQL 16 with SQLAlchemy 2.1 and FastAPI.

(course-geo-apps-ch13-built-guard)=
## Check what the person saw

We replayed the morning in the build with two connections, one per validator.
Both read the detection at 10:00 and saw `predicted`.
Lucía's request set the status to `validated` and raised an alert; Tom's request, two minutes later, set it to `rejected`.
The result was what the team found: status `rejected`, 1 alert sent, and 0 rows anywhere recording Lucía's verdict.
This is **last write wins**, and it is the default behaviour of any app that writes a value without asking what was there.

Locking the row while each person decides is not the answer.
A lock held for the minutes a person thinks blocks everyone else for those minutes, and a lock held by a tab someone forgot to close blocks them for good.
We held one row's lock in one connection and asked for it in another with a `lock_timeout` of two seconds.
The second request was cancelled after 2.00 s with *canceling statement due to lock timeout*, which in a review app would be Tom staring at a spinner.

Instead, each save carries a condition: change the row only if it is still what the person saw.
This is **optimistic locking**, optimistic because it assumes conflicts are rare and pays only when one happens.
For a verdict, the thing the person saw is the status:

```sql
-- change it only if it is still what the person saw
UPDATE review.detection SET status = 'validated'
WHERE id = 4129 AND status = 'predicted';      -- Lucía, 10:05: 1 row
UPDATE review.detection SET status = 'rejected'
WHERE id = 4129 AND status = 'predicted';      -- Tom, 10:07: 0 rows
```

Lucía's update changed 1 row and Tom's changed 0, and zero rows is the whole signal: someone decided this detection after Tom opened it.
The API turns it into a **409 Conflict**, the HTTP status for "your request is fine, but the thing changed", and the app shows Tom the verdict he did not see (who, when, and what they decided) and lets him choose.
He may agree, or he may think Lucía is wrong, in which case the right move is a second verdict that says so, not an overwrite, and that is the next two sections.

(fig-course-geo-apps-ch13-built-timeline)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_geo_apps_ch13/timeline-light.svg
:class: gs-only-light
:alt: Two timelines of the morning of 5 December from 10:00 to 10:08, with Lucía above, the detection's row in the middle and Tom below. In the first, the old app writes the status directly: Lucía's confirmation at 10:05 makes the row validated and sends an alert, Tom's rejection at 10:07 makes it rejected, and no label records Lucía's verdict. In the second, geoapps guards each write: Lucía's confirmation at 10:05 adds a label and validates the row, Tom's save at 10:07 is refused with 409 because the row is no longer predicted, and Tom sees Lucía's verdict and decides what to do.
```

```{image} ../images/course_geo_apps_ch13/timeline-dark.svg
:class: gs-only-dark
:alt: Two timelines of the morning of 5 December from 10:00 to 10:08, with Lucía above, the detection's row in the middle and Tom below. In the first, the old app writes the status directly: Lucía's confirmation at 10:05 makes the row validated and sends an alert, Tom's rejection at 10:07 makes it rejected, and no label records Lucía's verdict. In the second, geoapps guards each write: Lucía's confirmation at 10:05 adds a label and validates the row, Tom's save at 10:07 is refused with 409 because the row is no longer predicted, and Tom sees Lucía's verdict and decides what to do.
```
:::

:::{div}
:class: gs-figcap
The morning of 5 December, as the build replayed it. With last write wins (top), Tom's rejection silently replaces Lucía's confirmation after its alert has gone out. With a guarded write (bottom), Tom's save is refused because the row is no longer what he saw, and the app shows him the verdict he missed.
:::
::::

(course-geo-apps-ch13-built-lock)=
## The race inside one request

The guard compares what the person saw with what is there now, which catches the five minutes of thinking.
There is a second, much shorter window: the milliseconds between a request reading the detection and writing it.
geoapps' `record_verdict` does real work in that window (it adds the label, sets the status, rechains the source's events and may raise alerts), so two verdicts arriving together can both read `predicted` before either writes.

We ran exactly that, two threads recording opposite verdicts on one detection 50 ms apart, each pausing 0.2 s between its read and its write.
Without a lock, both succeeded: the detection got two labels, Lucía's `confirm` and Tom's `reject`, and its status was whichever wrote last.
With `SELECT … FOR UPDATE` on the read, Lucía's request took the row's lock, Tom's read waited 0.16 s until her transaction committed, then saw `validated` and was refused with *detection 4129 is already validated*, leaving one label and the status she set.
This is the shape geoapps uses:

```python
# Shapes: one detection row, locked for the length of one request

det = session.scalar(
    select(Detection).where(Detection.id == detection_id).with_for_update()
)
# a verdict applies only to a detection that is still predicted (gate E4)
if det.status != Status.PREDICTED.value:
    raise NotReviewable(f"detection {detection_id} is already {det.status}")
session.add(Label(detection_id=det.id, verdict=verdict.value, analyst=analyst))
det.status = status_after(verdict).value
```

So geoapps holds a lock, but only for the request (a fraction of a second), never while a person reads; the person's minutes are covered by the status check, and the request's milliseconds by the lock.
The API maps `NotReviewable` to a 409, the same answer Tom got in the previous section, so the app handles both races one way.

(course-geo-apps-ch13-built-append)=
## Verdicts are rows, never edits

The opening problem lost Lucía's verdict because a verdict was a value in a column, and a value can be overwritten.
geoapps stores each verdict as a row of its own in `review.label`, and the detection's status is what those rows imply.
A row is **append-only** when it is inserted once and never updated or deleted.
For verdicts we enforce it twice, since the validator role is granted `INSERT` on the table and nothing else ([chapter 9](#course-geo-apps-ch9-built-database)), and a trigger refuses updates and deletes even from the table's owner.

```sql
CREATE FUNCTION review.append_only() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'review.label is append-only: record a new verdict instead'
    USING ERRCODE = 'restrict_violation';
END $$;
CREATE TRIGGER label_append_only BEFORE UPDATE OR DELETE ON review.label
  FOR EACH ROW EXECUTE FUNCTION review.append_only();
```

In the build, a validator's `DELETE` and `UPDATE` failed with *permission denied for table label*, and the same statements as the owner failed with the trigger's message.
Changing one's mind is still possible, it just leaves a trace: a later verdict that supersedes an earlier one is a new row, and the history of who said what about detection 4129 is a query, not a reconstruction.
This is the same move as the event verdicts of [databases chapter 8](#course-databases-ch8-built-verdicts), and the reason is the same: a judgement is a fact about a person at a time, and facts are added, not edited.

The label row is also the **audit log**, so it records enough to answer the questions people ask later.
The card lists them: who decided (the `analyst`, filled by the database from the verified identity), when, the decision, how sure they were, and which model version and which code produced the detection they judged.
The row the build wrote for one verdict was `(5002, 'confirm', 2, 'kc|7f3a', 'plumenet-1.4.2', '9e1c0b7', 'b6f2-41c9')`: detection, verdict, confidence on a 1–3 scale, analyst, model version, code SHA and the request's key, which the last section explains.
With the model version on every label, [chapter 17](#course-geo-apps-ch17) can later ask how often validators overturned a given detector version, which is the loop this course is building towards.

(course-geo-apps-ch13-built-versions)=
## Rows people edit: a version column

Not everything is a verdict.
A notification to an operator is drafted, edited, made ready and sent, and people change its text and its state; an attribution's note is revised; a watchlist's area is redrawn.
These rows are edited in place, and for them the thing the person saw is not a status but the whole row, so the row carries a counter, `lock_version`, that goes up by one on every save.
A save says *update this row if it is still at the version I loaded*, exactly as the status guard did:

```sql
-- the save from the review app: succeeds only at the version the person read
UPDATE notify.notification SET state = 'ready'
WHERE id = 31 AND lock_version = 1;      -- 0 rows: someone saved first
```

Notifications also move through states (`draft → ready → sent → acknowledged → responded → closed`, with a few side paths), and a move that skips a step is a mistake the schema can refuse.
Write S for the set of states and T ⊆ S × S for the allowed moves; a change from state s to state s′ is accepted exactly when

```{math}
:label: eq-course-geo-apps-ch13-built-transition
(s, s') \in T
```

where T is a table of rows, one per allowed move.
Intuitively, the process is data, so adding a step is an `INSERT` and not a deploy.
One trigger on the table checks the move against T, logs it with the actor, and bumps `lock_version`, so no client can forget to.

In SQLAlchemy, telling the mapper that `lock_version` is the row's version makes every `UPDATE` include `AND lock_version = <the value loaded>` and raise `StaleDataError` when it matches no row.
Because the trigger bumps the counter, we tell the mapper not to (`version_id_generator=False`) and reads the new value back instead.
The form carries the version the person saw, so a save makes two checks: the version on the form against the row just loaded (an edit during the person's minutes), then the mapper's `WHERE` (an edit between that load and the commit).

```python
# Shapes: one notification row with lock_version


class Notification(Base):
    __tablename__ = "notification"
    __table_args__ = {"schema": "notify"}
    id: Mapped[int] = mapped_column(primary_key=True)
    state: Mapped[str]
    note: Mapped[str | None]
    # bumped by the trigger; the ORM only checks it
    lock_version: Mapped[int] = mapped_column(server_default=text("1"))
    __mapper_args__ = {"version_id_col": lock_version, "version_id_generator": False}


def save(session, notification_id, *, seen_version, **changes) -> int:
    n = session.get(Notification, notification_id)
    # check 1: an edit while the person was reading
    if n.lock_version != seen_version:
        raise NotificationConflict(notification_id, n.lock_version)
    for name, value in changes.items():
        setattr(n, name, value)
    try:
        # check 2: an edit between the load and this commit
        session.commit()
    except StaleDataError as error:
        session.rollback()
        raise NotificationConflict(notification_id, None) from error
    return n.lock_version
```

In the build, Ana moved notification 31 from `draft` to `ready` from a form at version 1 and the save returned version 2.
Marta, whose form was also at version 1, then saved a note and was refused (*row at 2, form at 1*).
After the app showed her Ana's change she saved again from version 2, and it went through at version 3.
Moving another notification straight from `draft` to `closed` was refused by the trigger with *draft to closed is not allowed*.
The conflict is a result the app expects, not an error it crashes on, and what the person sees is the other person's change next to their own, then a choice.
We could merge the two field by field, whereas for linked fields (a notification's state and its text, a label's decision and its mask) a silent merge produces a combination nobody chose, so for review data I would show both and let the person decide.

(course-geo-apps-ch13-built-retry)=
## Retries: the same request twice

The last race is with ourselves.
A browser on a hotel's wifi sends Lucía's verdict, the response is lost on the way back, and the client retries.
The first request succeeded, so the detection is `validated`, and the retry is refused because the detection is no longer `predicted`.
In the build, the first request returned 200 with label 4 and the retry returned **409** *detection 5001 is already validated*, so Lucía's screen told her that her own verdict had failed, although the database had it exactly once.

A request is **idempotent** when doing it twice has the same effect as doing it once.
For a request that creates something, the usual tool is an **idempotency key**. The client makes a random key per user action (not per attempt) and sends it as a header, and the server stores the key with what the request created, inside the same transaction.
A retry with the same key finds the stored result and returns it instead of trying again:

```python
# Shapes: one verdict request with an Idempotency-Key header

with conn.transaction():
    if idempotency_key:
        done = conn.execute(
            "SELECT id, verdict FROM review.label WHERE request_key = %s",
            (idempotency_key,),
        ).fetchone()
        if done:
            return {"label": done[0], "verdict": done[1], "replayed": True}
    # ... the locked, guarded verdict of the previous sections, storing the key ...
```

With a key, the first request returned 200 with label 5 and the retry returned the same 200 with label 5 and `replayed: true`, and the table held one label either way.
Storing the key in the label itself (a `UNIQUE` column) means two copies of the same request racing each other cannot both insert, since the second hits the unique constraint even if both passed the lookup.

(course-geo-apps-ch13-built-tradeoffs)=
## Choosing a concurrency control

Optimistic locking holds no lock while a person thinks and detects every conflict, whereas the second person has to look again and sometimes redo their edit.
Pessimistic locking, holding `SELECT … FOR UPDATE` from the moment a person opens a row, means no conflicts at all, whereas a lock held for minutes blocks everyone, and an abandoned tab blocks them until the connection dies.
Last write wins is the simplest and is fine for data nobody else edits (a person's own preferences), whereas for shared review data it is silent data loss.
Field-level merging gives fewer refusals and suits documents with independent fields, whereas it is complex and surprising when fields belong together.
For geoapps I would use the combination this chapter built: append-only verdicts guarded by status, a row lock only for the length of a request, `lock_version` on the few rows people edit in place, and idempotency keys on every request that creates something.
Conflicts grow with the number of validators, so the review queue should also make them rarer in the first place (assigning candidates, or showing who has a candidate open), which [chapter 12](#course-geo-apps-ch12) can do without any of the guarantees above depending on it.

(course-geo-apps-ch13-built-pitfalls)=
## Where it goes wrong

The pitfall the build hit first was a counter with two owners.
We let the ORM bump `lock_version` as usual and kept a trigger that also added one, and the first save looked fine.
But the app returned version 2 to the form while the row was at 3, so the next save from that form was refused (*row at 3, form at 2*).
A second commit in the same session failed too, with `StaleDataError`, because its `WHERE lock_version = 2` matched nothing.
Every person would see a conflict on every second save, with nobody else editing.
Give the counter one owner: when the database owns it, as here, tell the ORM with `version_id_generator=False`; when the ORM owns it, drop the trigger's bump.

The classic mistake is the one we started from, last write wins, usually because a save writes the whole object back without a condition.
Close to it is deleting a decision to correct it, which removes the evidence that the decision was ever made and makes "who confirmed this plume, and on what model?" unanswerable.

Another is holding a lock while a person thinks, often by opening a transaction when the page loads and committing when the form is saved; the build's 2.00 s lock timeout is what every other validator would hit.
Keep transactions to the length of one request, and let the version or the status carry what the person saw across the minutes in between.

The last is a session setting.
SQLAlchemy expires every loaded attribute at commit by default (`expire_on_commit=True`), so reading the saved object's new `lock_version` after the request's session closed failed in the build with `DetachedInstanceError`; with `expire_on_commit=False` the same read returned version 5.
A request-scoped session that returns the saved object in the response wants `expire_on_commit=False`.

(course-geo-apps-ch13-built-exercises)=
## Exercises

::::{exercise} Overturning a verdict
:label: ex-course-geo-apps-ch13-built-overturn
A week later, Marta (an admin) looks at detection 4129 again with a second scene and decides Lucía was wrong: it was a cloud shadow. Labels are append-only and `record_verdict` refuses a detection that is no longer `predicted`. Design how an admin overturns a verdict, and what happens to the alert that already went out.
::::

::::{solution} ex-course-geo-apps-ch13-built-overturn
:class: dropdown
Add a separate route and repository function for overturning, allowed only to admins, that takes the detection's row lock, checks the status Marta saw (`validated`), and inserts a new label with the new verdict and a `supersedes` reference to Lucía's label, then sets the status. Nothing is deleted, so the history reads: confirmed by Lucía at 10:05 on 5 December, overturned by Marta on 12 December, with her note. The alert cannot be unsent, so the overturn should send a follow-up to the same watchlist ([chapter 16](#course-geo-apps-ch16)) saying the plume was retracted and why, and any events rechained from the detection are rechained again.
::::

::::{exercise} Two checks, one action
:label: ex-course-geo-apps-ch13-built-two-rows
An attributor accepts an attribution and, in the same action, moves the notification it belongs to from `draft` to `ready`. Both rows carry `lock_version`. Write the outline of the function: what it loads, what it checks, what can conflict, and what the person sees if it does.
::::

::::{solution} ex-course-geo-apps-ch13-built-two-rows
:class: dropdown
One session and one transaction. Load both rows; compare each `lock_version` with the version the form carried for it; set the attribution's status and the notification's state; commit. Three things can refuse it: either version check (someone else edited either row) and the state-machine trigger (the notification is no longer in `draft`). All three roll back the whole action, so the attribution is never accepted with the notification left behind. The person sees which row changed and its current values, then decides again.
::::

::::{exercise} Which status code?
:label: ex-course-geo-apps-ch13-built-codes
For each case, what does the API answer and what does the app show? (a) Tom rejects a detection Lucía confirmed while he was looking. (b) Lucía's verdict request is retried with the same idempotency key. (c) A validator's verdict names a detection id that does not exist. (d) Ana tries to move a notification from `draft` to `sent`.
::::

::::{solution} ex-course-geo-apps-ch13-built-codes
:class: dropdown
(a) 409: the detection changed after Tom opened it; the app shows Lucía's verdict, when and by whom, and offers Tom the overturn route if he is an admin or a note asking for a second review if not. (b) The first request's 200, replayed with the same label; the app shows nothing unusual. (c) 404, from the `LookupError` in `record_verdict`; the app reloads the queue. (d) The trigger refuses the move with a check violation, which the API maps to 422 (the request is well formed but not allowed by the rules); the app shows the allowed next states, `ready` here.
::::

::::{exercise} Many validators
:label: ex-course-geo-apps-ch13-built-scale
A campaign brings ten validators to a queue of 400 candidates a day, and conflicts become common. Without weakening any guarantee from this chapter, how would you make them rare?
::::

::::{solution} ex-course-geo-apps-ch13-built-scale
:class: dropdown
Stop two people from opening the same candidate in the first place, while keeping the guards as the safety net. The queue can hand out candidates (each request for "next" takes one with `FOR UPDATE SKIP LOCKED` and marks it assigned to that person for, say, fifteen minutes), or it can show who currently has a candidate open, using presence over a websocket. Either way, an assignment that expires or a person who opens a candidate anyway still meets the status guard and the 409. So the softer mechanism never has to be perfect.
::::

(course-geo-apps-ch13-built-gave)=
## What the chapter gave back

geoapps now lets several people decide the same queue at once: every verdict is checked against what the person saw, locked only for the length of its request, kept as an append-only row with who, when, confidence, model version and code SHA, and safe to retry; and the rows people edit in place carry a version with one owner, with conflicts shown to the person instead of lost.
[Chapter 14](#course-geo-apps-ch14) applies the same guards to attribution, [chapter 16](#course-geo-apps-ch16) raises alerts only from validated detections, and [chapter 17](#course-geo-apps-ch17) sends these labels, with their model versions, back down the stack.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-geo-apps-ch13)) and its two plume-watch dropdowns, "People editing rows" and "Editing from apps", which this page absorbs, with geoapps' `record_verdict` and its data model (§13) as the design the chapter arrives at. The format is [](#design-built-chapters).
Every code block in the chapter's body ran on PostgreSQL 16.15, with psycopg 3 for the two-connection and threaded cases, SQLAlchemy 2.1 for the version column and FastAPI's test client for the retries; the ids, names and times are illustrative. The figure is drawn by `docs/images/course_geo_apps_ch13/make_svgs.py`. The exercise solutions were not run.
:::
