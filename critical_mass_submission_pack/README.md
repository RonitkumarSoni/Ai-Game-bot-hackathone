# Critical Mass Bot Submission Pack

This package is a ready-to-edit starter submission set for the **Critical Mass – AI Bot-Making Competition** organized under Apeireon by NJACK, IIT Patna.

According to the rulebook, teams must submit:
- a single Python script named `teamname_bot.py`
- a text file or PDF describing the bot strategy

The competition asks participants to build a Python bot for the **Chain Reaction** game on a **12 x 8 board**, with a **maximum response time of 1 second per move**. The judging process includes round-robin preliminaries, semi-finals, and a grand finale. The rulebook also states that elegant and dynamic algorithms are preferred over heavily hard-coded approaches. fileciteturn0file0

## Files included

- `teamname_bot.py` — main starter bot script
- `requirements.txt` — minimal dependency file
- `BOT_STRATEGY.txt` — detailed strategy explanation file
- `SUBMISSION_CHECKLIST.md` — final pre-submission checklist
- `.gitignore` — optional local development helper

## Important

You should still compare the function signature and input-output behavior with the organizer's provided `dummy_bot.py` template before final submission, because the rulebook explicitly says submissions must follow that format. fileciteturn0file0

## Quick usage

1. Open `teamname_bot.py`
2. Replace placeholder team name if needed
3. Test against sample bots
4. Tune heuristic weights
5. Submit the bot file and strategy file

## What the bot currently does

- simulates Chain Reaction explosions
- generates valid moves
- evaluates positions with dynamic heuristics
- uses minimax + alpha-beta pruning
- uses iterative deepening with a time budget
- falls back safely before timeout

## Final note

This is a strong starter pack, not a guaranteed final-winning bot. The best results will come after testing and tuning against other bots.
