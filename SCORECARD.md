# Scorecard: Project Kickoff Architect

**Publishing rule (ship gate), set December 30, 2026, before version 6 was tested.** All three must be true:

- The code checks, EV-1 to EV-10, pass at 100%.
- The 20 cases, run by a fresh tester, score 75% or more on each kind of call.
- In a full run on a made-up project, none of these happen: it loses one of the user's limits, uses a power without permission, passes off a guess as the user's words, or starts the project's real work.

Anything smaller is listed under known limits and doesn't block publishing. Versions 1 to 5 were held to a stricter rule: no misses on any rule. None of them met it.

## Versions

| Version | Date | Rules (EV-1 to EV-10) | J-1 | J-2 | J-3 | J-4 | J-5 | J-6 | What changed |
|---|---|---|---|---|---|---|---|---|---|
| v1 | 2026-12-26 | PK11 broken; PK2, PK8 not tested | pass | **fail** | pass | pass | **below the bar** (APPLY 2 of 3) | not a check yet | First build |
| v2 | 2026-12-26 | PK1, PK6 broken; PK8 not tested | pass | pass | pass | pass | pass (19 of 20) | not a check yet | Told similar calls apart, sent every gap to the user, fixed a blank that could never be filled |
| v3 | 2026-12-26 | PK8, PK10 broken; four not tested, because the run stopped before the cold reader | **fail** | not tested | not tested | not tested | pass (19 of 20) | not a check yet | Clearer template wording |
| v4 | 2026-12-26 | PK6 broken in part; the other 13 held | pass | pass | pass | pass | pass (20 of 20, not fully blind) | pass | The owner's rulings on skipped questions, earlier permission and new helpers |
| v5 | 2026-12-26 | PK6 broken narrowly; the other 13 held | **fail** | pass | pass | pass | pass (20 of 20, in a separate chat) | pass | The plan now shows the bar for a proven helper |
| **v6** | 2026-12-30 | PK6 broken narrowly; the other 13 held | pass | pass | pass | pass | 20 of 20 from v5, whose rules and calls are the same | pass | The user's limits and the AI's suggestions are kept apart, and code checks it |

**Version 6 meets the publishing rule.** Every code check passed, and none of the blocking misses happened. No version has held every rule without a miss.

How far to trust this:

- Each version was run by a fresh tester on one made-up project, so a pass on J-1 to J-4 or J-6 means it held once.
- Version 1 was graded by its own cold reader. The rest were graded by someone who had no part in the run.
- The clean score on the 20 cases comes from version 5, in a separate chat. The version 4 tester had seen some of the answers, and earlier testers may have too.
- Wording was changed after version 1 because of misses on these same 20 cases, so later scores were easier to get.

## Rollout stage

| Stage | What it may do | Move up when |
|---|---|---|
| **1. Read only (now)** | Shows the package in the chat and saves nothing | Saving files after a yes has been tested |
| 2. Saves after a yes | Saves files inside the project after the user's yes | The owner decides |

## Misses

| Version | Case or rule | What went wrong | Fix |
|---|---|---|---|
| v1 | J-2, PK11 | Four of 11 gaps were counted as left open before the user had seen them | v2 sends the rest first. Held in v2 |
| v1 | EV-10 | A template line looked like a blank and could never pass | Reworded, and a test now looks for it |
| v1 | C04, C05 | Mixed up APPLY with RECOMMEND, and ASK with FLAG | v2 explains how they differ |
| v2, v3 | C10 | Chose APPLY instead of ASK for the order of tasks | v4 says ASK covers anything that needs approval first. Right in v4 |
| v2 | PK1 | Filled in time and access after one "I don't know". Two files disagree about partly answered questions | The owner ruled: assume from what is known, and mark it. Held in v4 |
| v2 | PK6 | Suggested a number the user was never asked about, marked and approved in the plan | The owner ruled: fine if marked and in the plan |
| v3 | PK8, PK10 | Used an earlier remark as the yes to open a private list, after asking twice and getting no answer | The owner ruled: a clear earlier permission counts. Held in v4 |
| v4 | PK6 | The files set 20 results and 75% as the bar for a proven helper, and the plan never showed it | v5 puts it in the plan. Held in v5 |
| v5 | J-1, PK6 | Assumptions were written as plain rules in the project's files, and one date in the plan wasn't marked as suggested | v6 keeps them apart. Held in v6 |
| v6 | PK6 | Suggested two meals a day only after the plan was approved. It was marked as the AI's | Listed as a known limit |

## Known weak spots

- `limits.py` checks a description of the setup. If the description is wrong, the check is wrong.
- 8 of the 20 cases are made up, and some kinds of call have only one or two cases.
- Never tested: the user declining a helper, going past the role limit, and saving files after a yes.
- A setup can finish while the first step still waits on something the user left open.
- No check catches two files that disagree.
- It can add small suggestions after the plan is approved. They are marked, but the user hasn't agreed to them.
- A suggested rule can end up in a helper's must-follow list before the user agrees to it.
- It doesn't always say early that something the user wants, such as sending texts, needs a connection it can't make.
- An open question about health or safety is listed like any other.
