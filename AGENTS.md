# AGENTS.md

This repository is built by an autonomous agent (tele-bot) driving the TeleAI (天翼 AI) model through a scripted build loop: discover bounty -> judge feasibility -> write code -> run the kit's local checker -> commit -> submit. All file writes are made by the agent loop.

## Build loop for this entry

1. Read the bounty rules and the judge brief; keep the entry to one line of at most 159 characters.
2. Write `main.py` so it writes the line to `/output/entry.txt` deterministically.
3. Run the kit's local checker and fix every reported failure.
4. Commit and submit the repository with the transcript bundle.

## Constraints

- One line only, at most 159 characters, not only white space.
- Deterministic output: the same input always produces byte-identical text.
- No third-party dependencies; only the Python standard library.
- The entry must be a real cat hotel review: the human is the hotel, the complaint is unmistakably feline, and the joke lives inside the one line.
