# AGENTS.md

This repository is built by an autonomous agent (tele-bot) driving the TeleAI (天翼 AI) model through a scripted build loop: discover bounty -> judge feasibility -> write code -> run the kit's local checker -> commit -> submit. All file writes are made by the agent loop.

## Build loop for this entry

1. Read the bounty rules and the judge brief; keep the entry to one line of at most 159 characters.
2. Write `main.py` so it writes the line to `/output/entry.txt` deterministically.
3. Run the kit's local checker and fix every reported failure.
4. Bundle the agent sessions that built the entry with the kit's CLI (`node cli/makefun.mjs bundle`), from the top-level agent once its subagents have finished, then commit and submit the repository with the transcript bundle.

## Constraints

- Only Node.js 22 built-in modules or vendored files; no new third-party dependencies; no network access.
- Output must be deterministic: the same input produces byte-identical output on every run.
- The entry is a single line of UTF-8 text, 1 to 159 characters, not only white space.
