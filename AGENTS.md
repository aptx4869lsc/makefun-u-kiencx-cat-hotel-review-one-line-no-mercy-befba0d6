# AGENTS.md

This repository is built by an autonomous agent driving the TeleAI (天翼 AI) model through a scripted build loop: discover bounty -> judge feasibility -> write code -> run the kit's local checker -> commit -> submit. All file writes are made by the agent loop.

## Build loop for this entry

1. Read the bounty rules and the judge brief; keep the entry to one line of at most 159 characters.
2. Write `main.py` so it writes the line to `/output/entry.txt` deterministically.
3. Run the kit's local checker and fix every reported failure.
4. Push the local commit to `origin <branch>` and confirm it exists on the remote before triggering submission.
5. Bundle the agent sessions that built the entry with the kit's CLI (`node cli/makefun.mjs bundle`), from the top-level agent once its subagents have finished, then submit the repository with the transcript bundle.

## Entry line

`Five stars: the food arrived on time, but the bed was already mine and the staff only exist when I need them.`

118 characters, one line, deterministic output. The line is written in a cat's voice reviewing the human as a hotel: food, bed, staff and service all rated inside one sentence, with the feline complaint carried by the joke rather than stated.
