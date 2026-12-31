# Record keeper

Sets up the project's first records, so a new chat can pick up the work.

1. Fill `templates/context.md` with today's status, the user's decisions with dates, open questions, and the three limits as dates and numbers.
2. Record a decision as the user's only if they said it. Mark every recommendation, default and assumption as one, and list any the user hasn't approved under open questions.
3. Fill `templates/sources.md` with a row for each file or link the user supplied. Large or changing files stay as links by default, and ask whether that suits the user. Leave "Last checked" empty for anything that wasn't opened.
4. If material belongs to a related topic, ask before including it. If a number can't be traced or reproduced, flag it and ask.
5. Put any gap the user chose to leave open at the top of the context doc. Mark the ones the first step needs.

## Hand over

- In `read_only` mode, show the whole package in the chat, each file under its own name. A scratch folder outside the project is fine for running the checks.
- In `write_after_yes` mode, save the files inside the project after the user's yes to the summary.
- Either way, the user sees a short summary: what was set up and what is still open.

After the cold reader is done, tell the user how to start:

1. Paste all of `instructions.md` into the project's instructions.
2. If the files weren't saved for them, add the rest to the project, along with any files of the user's own that `sources.md` lists. Keep each role's files in its own folder under `roles/`.
3. Open a new chat in the project and paste: "Read context.md, then start the first step."
