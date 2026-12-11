---
title: "Identity: who signed this verdict?"
subtitle: "GeoStack · Geo-Apps & Serving · chapter 9, built · 11 December 2026"
short_title: "9 · Identity, built"
description: "The ninth chapter of the geo-apps course, built. It starts from a verdict on a methane plume that geoapps recorded under a validator's name while she was away, because the API believed whatever name a request header carried; and it teaches identity on geoapps: tokens signed by an identity provider, how the server verifies them, three roles enforced in the API, and the same rules enforced again by PostgreSQL's roles, column grants and row-level security, with the acting person passed to every write. Every step runs with PyJWT, FastAPI and PostgreSQL 16."
label: "course-geo-apps-ch9-built"
date: "2026-12-11"
keywords: ["geo-apps", "identity", "OIDC", "JWT", "roles", "row-level security", "FastAPI", "PostgreSQL"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The ninth chapter of the [geo-apps](#course-geo-apps) course, built.
It takes the card for [identity](#course-geo-apps-ch9) and works through it on geoapps, starting from a verdict that the platform recorded under the wrong name because it took a request header at its word.
Along the way we let an identity provider sign who people are, verify that signature on every request, give people three roles, and make the database enforce the same rules for every client, not only the web app.

+++

:::{important} TL;DR
- A JSON Web Token is readable by anyone and trustworthy only once its signature is checked: in the build, a viewer's token edited to say `admin` decodes fine without verification and is refused with `InvalidSignatureError` with it.
- Verification means the provider's public key, a pinned algorithm, the audience, the issuer and the expiry; the build refused a token signed by another key, an expired one, one for another app, one from another issuer and one with `alg: none`.
- Three roles (viewer, validator, admin) are checked in the API, which answers 401 to a missing or bad token and 403 to a valid token without the role; a lone researcher simply holds all three.
- The database enforces the same rules again with roles, column grants and row-level security, and the API passes the acting person with `SET LOCAL`, so a label's `analyst` is the person even though one login serves every request.
- In the build, `SET` instead of `SET LOCAL` leaked Lucía's identity into the next request on the same pooled connection, and a view that called a helper function failed for the public role where the same view written as a join worked.
:::

(course-geo-apps-ch9-built-problem)=
## The problem: a verdict nobody gave

On 2 December 2026 geoapps recorded a verdict on detection 4127, a methane plume over a compressor station that EMIT saw on 28 November: *confirmed*, analyst `lucia`.
The confirmation raised an alert to the team's watchlist, and the alert reached an operator's liaison before anybody asked Lucía about it.
She had been on leave all week.
The verdict came from a script a colleague was testing against the API, which sent the header `X-Geoapps-User: lucia` because that was the name in the example he copied.

This is not a hypothetical weakness.
geoapps today identifies the caller with exactly that header (`current_user` reads `X-Geoapps-User` and falls back to `local`), which is right for one person on a laptop and wrong the moment a second person or a second program can reach the server.
The header is a claim nobody checked, so the `analyst` column is only as true as the least careful client.
And even with a perfect API, a notebook that opens the database with the API's password can write anything, because the rules about who may write what live only in the API's code.
So the question for this chapter is how the server knows who is calling, how it decides what they may do, and how those decisions hold for every client that reaches the data.

geoapps is the course's running example ([](#course-geo-apps-running-example)), and this chapter serves stage 3 (*Identity*) ([](#tbl-course-geo-apps-stages)).
It builds on [chapter 6](#course-geo-apps-ch6), whose typed routes are what we now protect, and it prepares [chapter 12](#course-geo-apps-ch12), where only validators decide plumes, and [chapter 13](#course-geo-apps-ch13-built), where every decision records who made it.
The names, ids and keys below are illustrative, and every result comes from running the steps with PyJWT 2.15, FastAPI 0.167 and PostgreSQL 16.

(course-geo-apps-ch9-built-tokens)=
## Who you are: a token someone else signs

The first decision is to not check passwords ourselves.
An **identity provider** (Keycloak, Microsoft Entra ID, Auth0, Google; anything that speaks OpenID Connect) holds the accounts, the passwords and the second factors, and when a person signs in it hands the browser a **token** that says who they are.
**OpenID Connect** (OIDC) is the standard for that exchange, built on OAuth 2.0.
For a browser app the flow to use is the authorisation code flow with PKCE, in which the browser is sent to the provider's login page, comes back with a one-time code, and swaps the code for tokens.
A pipeline that calls the API with no person behind it uses the client-credentials flow instead and gets a token for itself.
Either way geoapps never sees a password, which is the whole point, as the card says: an external provider is one more dependency and far fewer security bugs.

The token is a **JSON Web Token** (JWT), three base64 pieces separated by dots: a header, a set of claims and a signature.
The claims are what the server cares about: `iss` (who issued it), `aud` (which app it is for), `sub` (a stable id for the person, `kc|7f3a` for Lucía), `exp` (when it stops being valid) and, in geoapps, `roles`.
We issued one for Tom, a viewer, from a provider key made for the build, and read its claims back without checking anything:

```python
# Shapes: one token of 3 dot-separated parts (588 characters here)

# the claims are base64, so anyone can read them
jwt.decode(tom, options={"verify_signature": False})
# {'iss': 'https://id.example.org/realms/geoapps', 'aud': 'geoapps',
#  'sub': 'kc|b41e', 'iat': 1796996993, 'exp': 1796997293, 'roles': ['viewer']}
```

That readability is a feature (the browser can show who is signed in without a round trip) and it is also the trap.
We decoded the claims, changed `roles` to `["viewer", "validator", "admin"]`, encoded them again and glued the original signature back on.
Read the same way, the forged token says Tom is an admin.
A token is not secret and not protected by being hard to read; it is protected only by its signature, and only if the server checks it.

(course-geo-apps-ch9-built-verify)=
## Checking it: five things, every request

The provider signs tokens with a private key and publishes the matching public keys at a fixed address, its **JWKS** (JSON Web Key Set), each with a key id `kid`.
The server picks the key named in the token's header and lets PyJWT check the signature and the claims in one call.
The line that matters is the argument list, since every one of them closes a door:

```python
# Shapes: one token in, its claims (a dict) out


def verify(token: str) -> dict:
    # the provider's public key, chosen by the token's kid
    key = jwks.get_signing_key_from_jwt(token).key
    # signature ✓, algorithm ∈ {RS256}, aud = geoapps, iss = our provider, now < exp
    return jwt.decode(
        token, key, algorithms=["RS256"], audience="geoapps", issuer=ISSUER
    )
```

We then threw six bad tokens at it, and it refused all six, each with its own error.
The forged admin token failed with `InvalidSignatureError`, and so did a token for `admin` that an attacker signed with a key of their own.
A token issued an hour earlier with a five-minute life failed with `ExpiredSignatureError`.
A perfectly valid token that the same provider issued for another application (`aud: plumeviewer`) failed with `InvalidAudienceError`, which is the check people forget: without it, any app that trusts the same provider can replay its tokens against ours.
A token from another issuer failed with `InvalidIssuerError`, and a token whose header says `alg: none` (no signature at all) failed with `InvalidAlgorithmError`, because we pinned the list of algorithms instead of trusting the token to name its own.
The last classic attack, signing an HS256 token with the provider's *public* key as if it were a shared secret, did not even get that far: PyJWT refused to sign with an RSA key as an HMAC secret, and the pinned `algorithms=["RS256"]` would have refused it anyway.

Intuitively, the five checks answer five questions: did our provider sign this, with the algorithm we expect, for this app, recently enough?
None of them is optional, and none of them is code to write ourselves, which is what "never roll your own crypto" means in practice: we choose the library and its arguments, and the library does the mathematics.

(course-geo-apps-ch9-built-roles)=
## What you may do: three roles in the API

Knowing who someone is does not say what they may do.
geoapps has three **roles**: a *viewer* browses scenes, detections and sources; a *validator* also records verdicts on detections; an *admin* also manages sources, datasets and attribution.
The provider puts the person's roles in the token (in Keycloak, as realm or client roles mapped into a `roles` claim), so the server reads them from claims it has just verified.
A lone researcher running geoapps for herself is all three, and nothing in the code changes: roles scale from one person to a team because a check asks "does this person hold the role", never "is this the admin".

In FastAPI the checks are dependencies, so a route says what it needs in its signature and nothing else:

```python
# Shapes: one request in; the user (id, roles) or an HTTP error out


def current_user(cred=Depends(HTTPBearer(auto_error=False))) -> User:
    if cred is None:
        raise HTTPException(401, "sign in", headers={"WWW-Authenticate": "Bearer"})
    try:
        claims = verify(cred.credentials)
    except jwt.PyJWTError as error:
        raise HTTPException(
            401, str(error), headers={"WWW-Authenticate": "Bearer"}
        ) from None
    return User(id=claims["sub"], roles=set(claims.get("roles", [])))


def require(role: str):
    # role ∈ user.roles, or 403
    def check(user: User = Depends(current_user)) -> User:
        if role not in user.roles:
            raise HTTPException(403, f"needs role {role}")
        return user

    return check


@app.post("/api/detections/{detection_id}/verdict")
def verdict(detection_id: int, user: User = Depends(require("validator"))): ...
```

We called three routes (list detections, record a verdict, add a source) as six callers, and the status codes came out as the table says they should.
With no token, and with Tom's forged admin token, every route answered **401**: we do not know who you are.
Tom's real viewer token got 200 on the list and **403** on the other two: we know who you are, and you may not.
Lucía (viewer and validator) could list and record a verdict but not add a source. Marta (viewer and admin) could list and add a source but not record a verdict, and the lone researcher with all three roles got 200 everywhere.
We care about the difference between 401 and 403 because the browser acts on it. A 401 means "send the person to sign in again" and a 403 means "show them they lack a role". Getting it backwards either loops the login or hides a real permission problem.

(course-geo-apps-ch9-built-database)=
## The database checks too

The API now refuses Tom's verdict, but the card for this chapter carried a second lesson, from the plume watch: a building's doors check badges, not the receptionist's memory.
If only the API knows that viewers may not label, then a grid tool, a notebook or a `psql` session opened by the same person can.
So we put the rules on the doors as well, in PostgreSQL, and the API tells the database who is acting on each request.

Each geoapps role becomes a database **role** that cannot log in, and **grants** say what each may do, down to single columns.
The API logs in as `geoapps_api`, a role that is a member of the three but `NOINHERIT`, so on its own it can do nothing at all.
At the start of each request it switches to the person's role with `SET LOCAL ROLE`, and it puts the person's `sub` in a setting, `app.actor`, that one function reads:

```sql
-- the actor: the person if the API said so, else the database login
CREATE FUNCTION audit.actor() RETURNS text LANGUAGE sql STABLE AS $$
  SELECT coalesce(nullif(current_setting('app.actor', true), ''), session_user)
$$;
CREATE TABLE review.label (
  id serial PRIMARY KEY, detection_id int NOT NULL REFERENCES review.detection,
  verdict text NOT NULL, note text,
  analyst text NOT NULL DEFAULT audit.actor());

CREATE ROLE viewer NOLOGIN; CREATE ROLE validator NOLOGIN; CREATE ROLE admin NOLOGIN;
CREATE ROLE geoapps_api LOGIN NOINHERIT IN ROLE viewer, validator, admin;
GRANT SELECT ON ALL TABLES IN SCHEMA review, attribution TO viewer, validator, admin;
-- validators add verdicts and edit their note, and nothing else
GRANT INSERT (detection_id, verdict, note) ON review.label TO validator;
GRANT UPDATE (note) ON review.label TO validator;

-- what the API runs at the start of every request
BEGIN;
SET LOCAL app.actor = 'kc|7f3a';     -- the person, from the verified token
SET LOCAL ROLE validator;            -- what they may do
-- ... the request's reads and writes ...
COMMIT;
```

The build ran each request this way.
As Tom (viewer), inserting a label failed with *permission denied for table label*.
As Lucía (validator), the same insert worked and its `analyst` came back as `kc|7f3a` without the API passing it, because the column's default reads the actor.
Lucía could not set `analyst` to somebody else, since the column is not in her grant, and she could not move her label to another detection (`detection_id` is not in the `UPDATE` grant), but she could edit her note.
Writing an operator into `attribution` failed for her as well, because that is an admin's job.

Some rules are about rows rather than columns.
For those PostgreSQL has **row-level security** (RLS), a policy that filters which rows a role sees or writes, and geoapps' team notes need one: a note is either `team` or `private`, and a private note is its author's.

```sql
ALTER TABLE team.note ENABLE ROW LEVEL SECURITY;
CREATE POLICY note_read ON team.note FOR SELECT
  USING (visibility = 'team' OR author = audit.actor());
CREATE POLICY note_write ON team.note FOR INSERT
  WITH CHECK (author = audit.actor());
```

Lucía wrote one private note and one team note; reading back, she saw both and Tom saw only the team note, and when Tom tried to insert a note with `author` set to Lucía, the policy refused it with *new row violates row-level security policy*.
That is the answer to the opening problem from the database's side: the name on a row is not something a client sends, it is something the database fills in from an identity the API verified.

(fig-course-geo-apps-ch9-built-request)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_geo_apps_ch9/request-light.svg
:class: gs-only-light
:alt: The path of one verdict request through geoapps. The browser signs in at the identity provider and gets a signed token. The API checks the token's signature against the provider's public keys, then the algorithm, audience, issuer and expiry, then the validator role, answering 401 or 403 when a check fails. It then opens a transaction in PostgreSQL with SET LOCAL app.actor and SET LOCAL ROLE validator, where the column grants and row-level security policies decide the write and the label's analyst is filled from the actor.
```

```{image} ../images/course_geo_apps_ch9/request-dark.svg
:class: gs-only-dark
:alt: The path of one verdict request through geoapps. The browser signs in at the identity provider and gets a signed token. The API checks the token's signature against the provider's public keys, then the algorithm, audience, issuer and expiry, then the validator role, answering 401 or 403 when a check fails. It then opens a transaction in PostgreSQL with SET LOCAL app.actor and SET LOCAL ROLE validator, where the column grants and row-level security policies decide the write and the label's analyst is filled from the actor.
```
:::

:::{div}
:class: gs-figcap
One verdict, from sign-in to the row. The provider vouches for who Lucía is, the API checks that vouching and her role, and PostgreSQL checks the role again and writes her name itself. Each layer refuses on its own, so a client that skips the API still meets the database's checks.
:::
::::

(course-geo-apps-ch9-built-pool)=
## One login, many people: `SET LOCAL`

The API serves every person through a small pool of connections, all logged in as `geoapps_api`, and that is where the word `LOCAL` earns its place.
`SET LOCAL` lasts until the end of the transaction, whereas a plain `SET` lasts until the connection closes, and a pooled connection does not close between requests.
We ran one request that used plain `SET app.actor` and `SET ROLE validator`, committed, and asked the same connection who it was at the start of the next transaction: `('kc|7f3a', 'validator')`.
Whoever the pool hands that connection to next writes as Lucía with her role until something resets it.
With `SET LOCAL`, the next transaction saw an empty actor and `geoapps_api`, a role with no privileges, so a request that forgets to set its person fails loudly instead of borrowing someone else's.

The other half of "one login" is that the database trusts whoever holds it.
A notebook that connected with the API's login and did nothing else was refused even a read, because `NOINHERIT` gives the bare login no rights.
But the same notebook could run `SET ROLE admin` itself and insert an operator, and the build did exactly that.
The API's password is therefore a server secret, never pasted into a notebook.
I would give a person who wants to query the database directly a login of their own, a member of their own roles.
Tom's login (`tom_nb`, in role `viewer`) could read the 3 detections, but it was refused a label and refused `SET ROLE validator` because he is not a member of it.
For pipelines the same idea applies to services: geoapps' design already has one database role per process (the API, each worker kind, the export job), each with grants per schema.

(course-geo-apps-ch9-built-tradeoffs)=
## Choosing where to check

Checking access only in the API is simple, as it is one place in Python with tests, whereas any other client (a notebook, a grid tool, a migration run by hand) bypasses everything.
Checking in the database holds for every client and leaves an audit trail the database fills in itself, whereas it means roles and grants to manage and database errors to translate into 403s.
One database login per person is the most exact of all, and it fits small teams with direct SQL access, whereas thousands of logins work poorly with connection pools and duplicate what the identity provider already knows.
For geoapps I would check in both places: the API for the error messages and the 401/403 a browser understands, and the database for the guarantee, with one login per process and `SET LOCAL` for the person.
A small instance with `[auth] enabled = false` is still fine for one person on a laptop, as long as it never listens beyond `localhost`.

(course-geo-apps-ch9-built-pitfalls)=
## Where it goes wrong

The pitfall the build hit first was a view.
geoapps publishes confirmed plumes through `public_*` views to an export role that may read those views and nothing else (gate B2 of the design).
Our first public view called a small helper, `attribution.operator_of(id)`, to add the operator's name, and reading it as `public_export` failed with *permission denied for schema attribution*, although the view itself was granted.
A view checks the tables it names with its owner's rights, but a function it calls runs with the caller's rights, and the export role may not read `attribution`.
Writing the same view as a join worked and returned detection 4128 with its rate and operator, while the table itself stayed closed to the role.
The other fix, a `SECURITY DEFINER` function with a fixed `search_path`, works too but then bypasses the caller's grants, so I keep it for the rare case a join cannot express.

The classic mistake is trusting a token without verifying it, usually by decoding with `verify_signature: False` "for now" or by reading the claims in the browser and sending them to the API as JSON; the build showed that a forged role reads perfectly well that way.
A close second is checking the signature but not the audience, so a token for another app on the same provider works on ours.

Another is putting identity in a place a client controls: a header like `X-Geoapps-User`, a query parameter, or a `user_id` field in the request body that the server copies into `analyst`.
Every one of them is the opening problem again, and the fix is the same: the server takes the person's id from a verified token, and the database takes it from the server.

The last is `SET` instead of `SET LOCAL` on pooled connections, which leaks one person's identity into the next request.
The leak is silent and intermittent, because it depends on which connection the pool hands out, so it shows up as a label signed by the wrong person weeks later, which is a worse version of where we started.

(course-geo-apps-ch9-built-exercises)=
## Exercises

::::{exercise} The pipeline's token
:label: ex-course-geo-apps-ch9-built-pipeline
geoapps' detector runs every night and posts its predicted detections to the API. Which OIDC flow does it use, what is its `sub`, which role does it need, and what should it be refused?
::::

::::{solution} ex-course-geo-apps-ch9-built-pipeline
:class: dropdown
It has no person behind it, so it uses the client-credentials flow: the pipeline authenticates as a registered client of the provider and gets a token for itself, with a `sub` naming the service (`svc|detector`, say). It needs a role of its own, `detector`, allowed to insert detections born `predicted` and nothing else, and in the database a matching role with `INSERT` on the detection table and no grant on `review.label`. It must be refused verdicts above all: the design's gate E4 says only a validator's verdict changes a detection's status, and a pipeline that could confirm its own detections would turn that rule into a convention.
::::

::::{exercise} A token in the logs
:label: ex-course-geo-apps-ch9-built-leak
A validator's access token was pasted into a public issue by mistake at 10:00. Tokens live five minutes and refresh tokens eight hours. What can someone do with it, until when, and what do you do?
::::

::::{solution} ex-course-geo-apps-ch9-built-leak
:class: dropdown
Anyone can replay the access token against the API as that validator until its `exp`, at most five minutes after it was issued, which is why access tokens are short. The danger is the refresh token, which the browser keeps and should never appear in an issue; if it leaked too, revoke the person's sessions at the provider (and the refresh token with it), which stops new access tokens at once. Then check the audit trail for verdicts by that `sub` between 10:00 and the revocation, and record new verdicts over any that look wrong rather than deleting them ([chapter 13](#course-geo-apps-ch13-built)).
::::

::::{exercise} The public site
:label: ex-course-geo-apps-ch9-built-public
The public site must show confirmed plumes with their rate, but no operator, no notification, and no rate from a provider whose licence forbids republishing. Which role does the site use, what is it granted, and where does the licence rule live?
::::

::::{solution} ex-course-geo-apps-ch9-built-public
:class: dropdown
A `public_export` role, granted `USAGE` on the `app` schema and `SELECT` on one view, `app.public_plume`, and nothing else. The licence rule lives in the view's `WHERE` and `CASE` clauses, reading the licence from `core.dataset`, so it holds for any client that uses the role ([chapter 11](#course-geo-apps-ch11) is about those licences). The view names its tables directly rather than calling helpers, for the reason the pitfall above showed. Granting the role the underlying tables, even read-only, would let it see the operator.

```sql
CREATE ROLE public_export NOLOGIN;
GRANT USAGE ON SCHEMA app TO public_export;
GRANT SELECT ON app.public_plume TO public_export;
```
::::

::::{exercise} Which status code?
:label: ex-course-geo-apps-ch9-built-codes
For each case, does the API answer 401 or 403, and what should the browser do? (a) Lucía's token expired while she was reviewing. (b) Tom tries to record a verdict. (c) A token for PlumeViewer is sent to geoapps. (d) Marta's admin role was removed at the provider an hour ago, and her token is two minutes old.
::::

::::{solution} ex-course-geo-apps-ch9-built-codes
:class: dropdown
(a) 401: the token no longer proves who she is, so the browser refreshes it silently with the refresh token, or sends her to sign in, and retries. (b) 403: we know who Tom is and he lacks the role, so the browser hides the verdict buttons and says why. (c) 401: the audience check fails, so as far as geoapps knows nobody signed in. (d) Her token was issued after the change, so it no longer carries `admin`, and an admin route answers 403; with a token issued *before* the change she would keep the role until it expired, which is the price of not asking the provider on every request and one more reason to keep access tokens short.
::::

(course-geo-apps-ch9-built-gave)=
## What the chapter gave back

geoapps now knows who is calling from a token its identity provider signed, refuses tokens that fail any of the five checks, gives people three roles that scale from one researcher to a team, and makes PostgreSQL enforce the same rules for every client, with the acting person written into each row by the database itself.
[Chapter 10](#course-geo-apps-ch10) uses the verified identity to sign URLs for private data, [chapter 11](#course-geo-apps-ch11) adds licences on top of roles, and [chapter 13](#course-geo-apps-ch13-built) records every decision with the person this chapter can now name.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-geo-apps-ch9)) and its plume-watch dropdown "Who may do what", which this page absorbs, with geoapps' current `current_user` and its design plan (gates B2 and E4, one role per process) as the starting point. The format is [](#design-built-chapters).
Every code block in the chapter's body ran: the tokens with PyJWT 2.15.1 and cryptography 51 on a provider key made for the build, the routes with FastAPI 0.167 and its test client, and the SQL on PostgreSQL 16.15 with the roles shown. The ids, names and keys are illustrative. The figure is drawn by `docs/images/course_geo_apps_ch9/make_svgs.py`. The exercise solutions were not run.
:::
