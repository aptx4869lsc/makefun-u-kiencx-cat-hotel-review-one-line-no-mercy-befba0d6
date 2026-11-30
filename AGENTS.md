# AGENTS.md

This repository is built by an autonomous agent (tele-bot) driving the TeleAI (天翼 AI) model through a scripted build loop: discover bounty -> judge feasibility -> write code -> run the kit's local checker -> commit -> submit. All file writes are made by the agent loop.

## Build loop for this entry

1. Read the bounty rules and the judge brief; keep the entry to one line of at most 159 characters.
2. Write `main.py` so it writes the line to `/output/entry.txt` deterministically.
3. Run the kit's local checker and fix every reported failure.
4. Commit and submit the repository with the transcript bundle.

## Constraints

- One line only, 1 to 159 characters, UTF-8, not only white space.
- The joke must be unmistakably feline: the human reads as the hotel or its staff.
- Freshness beats the usual knocked-glass, 3am feeding or cardboard-box material.
- Every word sets up the laugh; nothing pads.
- Deterministic output: the same input must give the same bytes.
- Only Node.js 22 built-ins or vendored files; no new third-party dependencies, no network.
