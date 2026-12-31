# Project Kickoff Architect

**Start a new project in Claude the right way (or version it for your platform of choice).**

Turns one sentence, such as "I want to run a project that does XYZ," into a complete setup for a new AI project. Then it stops. It never runs the project.

## What it does

1. **Asks** about the goal, the reason, the limits, what done means, how many AI helpers to use, and the dates.
2. **Plans** the helpers, what each may touch, and when to stop. You approve the plan.
3. **Writes** the project's instructions, a context doc, a source list and six files for each helper.
4. **Has a fresh reader** look for gaps, and brings them to you as questions.

What you said and what the AI suggested are kept in separate lists. No helper can spend, send, publish, delete or open private files without your permission.

## How to use it

Add this folder to Claude as a skill. Open a chat in a new, empty project and say what you want the project to do. It shows drafts in the chat and saves nothing.

## How it was tested

Each version was run by a fresh tester on a made-up project. Versions 2 to 6 were graded by someone who had no part in the run.

| Version | 20 past cases | What failed |
|---|---|---|
| 1 | 18 right | Counted four gaps as left open before the user had seen them |
| 2 | 19 right | Guessed answers too early, and suggested a number it never asked about |
| 3 | 19 right | Took an earlier remark as permission after getting no answer |
| 4 | 20 right | Never showed the user the bar for a proven helper |
| 5 | 20 right, in a separate chat | Wrote its own assumptions as if they were the user's rules |
| **6 (this one)** | Same rules as 5 | Suggested one small number after the plan was approved. It was marked as a suggestion |

In version 6's full run, it kept all of the user's limits, used no power without permission, never passed off a guess as the user's words, passed every code check and stopped before the real work. That is the publishing rule, and it was set before the run.

Every miss and its fix is in [SCORECARD.md](SCORECARD.md).

## Limits

- 8 of the 20 cases are made up, and every full run used a made-up project.
- The code checks the agent's own description of the setup. If the description is wrong, so is the check.
- Never tested: a user declining a helper, going past the limit on helpers, and saving files after a yes.
- It can add small suggestions after you approve the plan. They are marked, so look for them.
- It can't set up connections, such as texting or email, and may not point that out early.
- If a limit is about health or safety, answer every question about it yourself before you start.

## Check it yourself

`python3 evals/scorers.py selftest`

The six-file method comes from a training deck called "AI Agents and Evals."
