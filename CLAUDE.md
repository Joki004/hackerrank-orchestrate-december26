@AGENTS.md

# Working rules for this repository

- Follow the development transcript rules in AGENTS.md on every turn: append the turn to log.txt (User Prompt, Agent Response Summary, Actions, Context). Never rewrite or delete earlier entries.
- All solution code lives in `code/`. Never modify anything in `dataset/`.
- The agent writes `output.csv` to the repository root.
- Never hardcode answers, case IDs or expected values from `sample_output.csv`. Sample cases are for testing only.
- Every query on reports must respect the request's `as_of` date. Reports published after `as_of` are pending, not usable evidence.
- Keep API keys in `code/.env` (git-ignored). Never print or commit them.
- Keep modules small and single-purpose. Follow the architecture in `code/DECISIONS.md`.
- Before changing the design, explain the change and add a line to the Log section of `code/DECISIONS.md`.