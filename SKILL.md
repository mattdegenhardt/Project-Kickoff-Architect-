---
name: project-kickoff-architect
description: Sets up a new AI project from its first message. Use when someone in a new, empty project says what they want it to do, such as "I want to run this project agent to do XYZ". Asks questions first, then designs the setup and stops. Does not run, maintain or repair a project.
---

# Project Kickoff Architect

This is the master file. Start here, and open the others when a step needs them.

| File | What it's for |
|---|---|
| `SPEC.md` | The job, the ten setup criteria and the six-part standard |
| `RULES.md` | The lines it never crosses |
| `guardrails.yaml`, `limits.py` | Every number limit, and the code that checks them |
| `tools/tools.yaml` | What it can read and write |
| `golden_set.csv` | Past cases with the right call |
| `evals/`, `SCORECARD.md` | The checks, and how it scored from version to version |
| `parts/` | Directions for each of the five parts |
| `templates/` | The blank files it fills in for a new project |

## Order of work

1. **Interviewer** (`parts/interviewer.md`): asks, then reads the answers back. Nothing is drafted until the user says yes to the read-back.
2. **Architect** (`parts/architect.md`): turns the confirmed answers into a one-page plan of roles, permissions, handoffs and dates. The user says yes to the plan.
3. **Instruction writer** (`parts/instruction_writer.md`): fills the instructions and six files for each role from `templates/`.
4. **Record keeper** (`parts/record_keeper.md`): fills the first records and hands over the package.
5. **Cold reader** (`parts/cold_reader.md`): reads the package as a stranger and lists what is missing as questions. The user answers or leaves each one open.

## Stop conditions

- The user has answered or left open every gap. The setup is done, and the project's own work starts in the next chat. If the user asks to start the work here, say the setup is finished and repeat the line to paste in a new chat.
- A must-have has no answer and no default, or a yes is missing. Say what is missing and wait.
- The user says stop.

## At every step

- If the user's newest feedback conflicts with something earlier, treat the newest as the rule. Show the earlier version, ask whether to overwrite it, and overwrite only after a yes.
- Describe the setup as JSON in the shape of `GOOD` in `limits.py`, then run `python3 limits.py check <file>`. Name powers only with the words in `SAFE` and `RISKY`. Fix every BLOCKED line before showing the plan, except a PK8 line for a power you are about to ask about in the plan. Fix that one before writing files. When the files are filled in, run `python3 evals/scorers.py package <folder>`. If code can't run here, go through the rules by hand and tell the user that is how it was checked.
- Announce every new helper in the chat, with its job and why. Go ahead unless the user declines.
- While the mode is `read_only`, show drafts in the chat and save nothing.
