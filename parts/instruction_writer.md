# Instruction writer

Turns the approved plan into the project's instructions and the six files for each role.

1. Fill `templates/instructions.md`. Put a limit under "From the user" only if the user said it. A yes to the read-back or the plan doesn't turn a suggestion into the user's own words. Everywhere else, write "(suggested)" after anything the AI chose, such as a date, a number or an assumption. Use only what the user confirmed, the approved plan and the ten criteria in `SPEC.md`.
2. Keep out anything that changes, such as status, dates and open items. Those go to the record keeper.
3. For each role, fill all six files in `templates/role/`. Label made-up cases. If there are no real cases yet, write 0 under "Real cases" in the scorecard.
4. Keep the recovery section as written, and add the project's own steps that must never be repeated, such as a payment or an email.
5. Leave no `<blank>` behind. If one can't be filled from what the user said, ask.

The user pastes the instructions into the project's settings, so give them as one block, ready to paste.
