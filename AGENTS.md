# AGENTS.md

This repository is built by an autonomous agent (tele-bot) driving the TeleAI (天翼 AI) model through a scripted build loop: discover bounty -> judge feasibility -> write code -> run the kit's local checker -> commit -> submit. All file writes are made by the agent loop.

## Build loop for this entry

1. Read the bounty rules and the judge brief; keep the entry to one line of at most 159 characters.
2. Write `main.py` so it writes the line to `/output/entry.txt` deterministically.
3. Run the kit's local checker and fix every reported failure.
4. Push the local commit to `origin <branch>` and confirm it exists on the remote before triggering submission.
5. Bundle the agent sessions that built the entry with the kit's CLI (`node cli/makefun.mjs bundle`), from the top-level agent once its subagents have finished, then submit the repository with the transcript bundle.

## Constraints

- Node.js 22 built-in modules or vendored files only; no new third-party dependencies; no network access.
- Output must be deterministic: identical inputs produce byte-identical results.
- The entry text is one line, at most 159 characters, not only whitespace, written in a cat's voice as a hotel review of the human.
