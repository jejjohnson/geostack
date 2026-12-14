// Post what the review skill returned (.github/workflows/claude-review.yml):
// one inline comment per finding on a changed line, one summary comment that a
// re-run replaces, and a check run named "GeoStack review" that ends neutral.
// The format is rules F1-F9 of docs/design/review_commands.md.

const fs = require('fs');

const SUMMARY_TAG = '<!-- geostack-review-summary -->';
const MARK = { P1: '🔴 P1', P2: '🟡 P2' };

function heading(f) {
  const pre = f.pre_existing ? ' · 🟣 pre-existing' : '';
  return `${MARK[f.priority]}${pre} · \`${f.path}:${f.line}\` · ${f.title}`;
}

function findingBody(f) {
  const tag = `<!-- geostack-review-finding:v1 priority=${f.priority} reviewer=${f.reviewer} pre_existing=${f.pre_existing} -->`;
  return [
    `**${heading(f)}**`,
    '',
    f.scenario,
    '',
    `**Fix:** ${f.fix}`,
    '',
    '<details><summary>Why this was flagged</summary>',
    '',
    `${f.reviewer} reviewer (${f.reviewer_model}) · confirmed by the orchestrator (Opus), which ${f.confirmed_by} · rule: ${f.rule}`,
    '',
    '</details>',
    '',
    tag,
  ].join('\n');
}

// the head-side line numbers each file's patch shows, where GitHub accepts a
// review comment
function commentableLines(files) {
  const lines = new Map();
  for (const file of files) {
    const set = new Set();
    let line = 0;
    for (const row of (file.patch || '').split('\n')) {
      const hunk = row.match(/^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@/);
      if (hunk) {
        line = Number(hunk[1]);
      } else if (row.startsWith('-')) {
        continue;
      } else if (row.startsWith('+') || row.startsWith(' ')) {
        set.add(line);
        line += 1;
      }
    }
    lines.set(file.filename, set);
  }
  return lines;
}

function order(a, b) {
  return (a.pre_existing - b.pre_existing) || a.priority.localeCompare(b.priority);
}

module.exports = async function post({ github, context, core }) {
  const { owner, repo } = context.repo;
  const pr = context.payload.pull_request;
  const sha = pr.head.sha;
  const label = process.env.LABEL;
  const runUrl = `${context.serverUrl}/${owner}/${repo}/actions/runs/${context.runId}`;

  let report = null;
  try {
    report = JSON.parse(process.env.REPORT || '');
  } catch {
    report = null;
  }

  let summary;
  let title;
  let table = '';
  if (report === null) {
    title = 'GeoStack review did not finish';
    summary = `The review for \`${label}\` on ${sha.slice(0, 7)} returned no report; see [the run](${runUrl}).`;
  } else {
    fs.writeFileSync('geostack-review.json', JSON.stringify(report, null, 2));
    const findings = [...report.findings].sort(order);
    const files = await github.paginate(github.rest.pulls.listFiles, {
      owner, repo, pull_number: pr.number, per_page: 100,
    });
    const lines = commentableLines(files);
    const inline = findings.filter((f) => lines.get(f.path)?.has(f.line));

    if (inline.length > 0) {
      await github.rest.pulls.createReview({
        owner, repo, pull_number: pr.number, commit_id: sha, event: 'COMMENT',
        comments: inline.map((f) => ({ path: f.path, line: f.line, side: 'RIGHT', body: findingBody(f) })),
      });
    }

    const ran = report.reviewers
      .map((r) => `${r.name} (${r.model}): ${r.candidates} raised, ${r.confirmed} confirmed`)
      .join('; ');
    const block = (fs_) => fs_.map((f) => {
      const where = lines.get(f.path)?.has(f.line) ? '' : ' (not on a changed line, so not inline)';
      return `- **${heading(f)}**${where}`;
    }).join('\n');
    const now = findings.filter((f) => !f.pre_existing);
    const pre = findings.filter((f) => f.pre_existing);
    const parts = [
      SUMMARY_TAG,
      `### GeoStack review · \`${label}\` · ${sha.slice(0, 7)}`,
      '',
      `Reviewers: ${ran}. [Run](${runUrl}).`,
      '',
    ];
    if (findings.length === 0) {
      parts.push('No findings survived verification.');
    } else {
      if (now.length > 0) parts.push('**Findings**', '', block(now), '');
      if (pre.length > 0) parts.push('**Pre-existing** (not introduced here; candidates for an issue)', '', block(pre), '');
      const notInline = findings.filter((f) => !lines.get(f.path)?.has(f.line));
      for (const f of notInline) parts.push('', findingBody(f));
    }
    summary = parts.join('\n');

    title = findings.length === 0
      ? 'GeoStack review found no issues'
      : `GeoStack review: ${now.filter((f) => f.priority === 'P1').length} P1, ${now.filter((f) => f.priority === 'P2').length} P2, ${pre.length} pre-existing`;
    if (findings.length > 0) {
      table = ['| Severity | Where | Problem |', '| --- | --- | --- |',
        ...findings.map((f) => `| ${MARK[f.priority]}${f.pre_existing ? ' 🟣' : ''} | \`${f.path}:${f.line}\` | ${f.title.replace(/\|/g, '\\|')} |`),
      ].join('\n');
    }
  }

  const body = report === null ? `${SUMMARY_TAG}\n${summary}` : summary;
  const comments = await github.paginate(github.rest.issues.listComments, {
    owner, repo, issue_number: pr.number, per_page: 100,
  });
  const old = comments.find((c) => c.user?.type === 'Bot' && c.body?.startsWith(SUMMARY_TAG));
  if (old) {
    await github.rest.issues.updateComment({ owner, repo, comment_id: old.id, body });
  } else {
    await github.rest.issues.createComment({ owner, repo, issue_number: pr.number, body });
  }

  await github.rest.checks.create({
    owner, repo, name: 'GeoStack review', head_sha: sha,
    status: 'completed', conclusion: 'neutral',
    output: { title, summary: table || summary.replace(SUMMARY_TAG, '').trim() },
  });

  if (report === null) core.setFailed(title);
};
