---
name: council
description: Run the project council in T3 Code when the owner asks for council or a pushed PR head requires review.
---

# Council

Adapted from `skills/council` in `t3dotgg/tstack` (MIT, see [LICENSE](LICENSE)).

Use this repository's skill and [AGENTS.md](../../AGENTS.md). Keep this copy
independent. Never overwrite it from a global skill, sync or symlink it, or use
a global fallback. Leave global files and links alone.

## Members and transport

Check these owner-selected T3 targets with `orchestrator_capabilities`. Pass
the listed option in `target.options` and retain the caller's service tier.

| Member | Provider | Model | High effort |
| --- | --- | --- | --- |
| Claude Opus 5.6 | `claudeAgent` | `claude-opus-5-6` | `effort: high` |
| GPT-6.3 Astra | `codex` | `gpt-6.3-astra` | `reasoningEffort: high` |
| Gemini 4 Neon | `antigravity` | `gemini-4-neon` | `thought_level: high` |

Run all three read-only reviewers in parallel through `delegate_task`. Verify
the returned targets. Report unavailable members to the owner without substituting
models, orchestrators or proxy routes.

## Before review

- For implementation PRs, address outstanding comments, fix known issues and
  run relevant checks first. Skip fixes to code being replaced.
- Give each delegate the same self-contained brief with intent, scope, revision,
  evidence and limits. For PRs include the URL, full base and head SHAs. Inspect
  the open PR diff (`git diff <base>...<head>`) and check base movement separately.
  For whole-work review, inspect the entire named work, including omissions.
  Judge rule changes against the base, current target and explicit owner amendments.
- For code reviews, ask for the reviewed SHA, actionable defects with evidence,
  file and line, consequences, blockers and validation limits. Ask reviewers to
  flag low-value or redundant tests and accept proof for narrow fixes and UI
  polish without demanding permanent tests. For code reviews or `council N`,
  request a score out of 10 and a `READY` or `NOT READY` verdict.
- Ideas and review-only requests end with a report unless the owner also asked
  for implementation. Keep research within the authorized scope and budget.
  Stop experiments at the cap and finish authorized analysis. Return measured
  evidence to all three as needed. Delegates must not repeat live experiments.

## Running rounds

- **Keep delegates blind.** Withhold the round limit, target score and same-round
  findings, scores and verdicts. Ask for an independent assessment before reading
  comments or the PR score table.
- Verify findings against the code as they arrive. Keep the reviewed source
  unchanged until all delegates finish or cancellation is confirmed. Use fresh
  delegates for later rounds with the original brief, prior findings and decisions.
  Give each new attempt a distinct `clientRequestId` and retain its `taskId`.
  Follow T3's `next` instruction. Never poll.
- Check each result against the requested head and scope. If it fails, is
  incomplete or covers the wrong work, allow one fresh attempt, then ask the
  owner. Never retry an owner-stopped or superseded task.
- **Pass early.** Stop once all three reach the requested N/10, or all are
  `READY` or satisfied when no N was given. Never spend spare rounds on polish.
  Scores cannot waive a valid blocker or certify CI.
- **Maximum five rounds** unless the owner sets another limit. Never extend the
  cap on your own. If the goal remains unmet, stop and give the owner the
  evidence from both sides.
- **Handle splits.** Verify a lone objection strictly against the code. Show the
  reviewer your evidence and ask the owner if the objection persists. If two
  reviewers flag serious issues and one approves, investigate both warnings.
  Never dismiss a blocker by majority vote.
- Resist scope creep. Avoid tests or helpers added solely to improve scores.
  If review changes materially grow the PR, stop and check with the owner.

## Inline progress table (T3 Code)

The parent renders the table with `html_preview` then `html_render`, using
`contentHeight` capped at 2000. If either fails or is unavailable, use a
Markdown table with the same rows and columns. Keep prose to two sentences.

- Refresh at round start, on each return, after deciding findings, on head or
  gate changes and at completion. Show one row per member, newest round first.
  Mark earlier heads historical. Show scores and verdicts only after return.
- Use `Reviewing` (run), `READY` (ok), `NOT READY` or `Unavailable` (no), and
  `—` (mut). Label interrupted rounds. Show the head, next step and outstanding
  checks separately from implementation verdicts.
- List findings as `open`, `fixed`, `rejected`, `follow-up` or `user decides`.
  Give a brief reason for the last three. Escape `&`, `<` and `>` in filled text.
  No scripts or remote URLs.

```html
<!doctype html><meta charset="utf-8"><style>body{margin:0;font:14px/1.5 var(--font-sans);color:var(--foreground)}p{margin:0 0 10px}.mut,small{color:var(--muted-foreground)}.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse}th,td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-top:1px solid var(--border)}thead th{border-top:0;color:var(--muted-foreground)}small{display:block;font-size:12px}td b{white-space:nowrap}b.ok{color:var(--success)}b.no{color:var(--destructive)}b.run{color:var(--info)}ul{margin:4px 0 12px;padding-left:18px}</style>
<p><b>[what is reviewed]</b> <span class="mut">head [short SHA], round [number], [returned] of [delegates] returned</span></p>
<div class="scroll"><table><thead><tr><th>Delegate</th><th>Round [newest]</th></tr></thead><tbody>
<tr><th>[Model 1]</th><td><b class="ok">9/10 READY</b><small>[main finding or "no findings"]</small></td></tr>
<tr><th>[Model 2]</th><td><b class="no">7/10 NOT READY</b><small>[main finding]</small></td></tr>
<tr><th>[Model 3]</th><td><b class="run">Reviewing</b></td></tr>
</tbody></table></div>
<p class="mut" style="margin-top:14px">Findings</p>
<ul><li><b>[decision]</b> [finding, delegate, file:line, reason]</li></ul>
<p><b>Next:</b> [next step]</p>
```

## Reporting

Report results in the thread. For implementation PRs the parent owns, put the
table and concise findings, evidence and decisions by head in the PR description
before the final attribution line. Avoid separate score comments. Advisory and
review-only work grants no PR write access.

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| [Model 1] | 7/10 NOT READY | 9/10 READY |
| [Model 2] | 8/10 NOT READY | 10/10 READY |
| [Model 3] | 7/10 READY | 9/10 READY |
```

Write `no score` when omitted. Never invent a score or infer a verdict.

Every pushed head needs fresh review by all three. Follow the
[project PR rules](../../docs/OPERATIONS.md#independent-pr-review-and-check-monitoring)
and [babysit-pr](../babysit-pr/SKILL.md) for CI and feedback triage. The parent alone
watches and squash-merges under standing authorization once current-head review
is complete, valid blockers are resolved and required checks pass. Respect owner
holds, pin the full reviewed SHA and verify the merge. PR delegates end with
`PR <full URL>, head <SHA>, checks and reviews <state>`.
