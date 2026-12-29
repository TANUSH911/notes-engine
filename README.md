# How to use your Notes Engine

1. Open a chat in Claude Code in this folder.
2. Attach what you have: slides or PDF, class notes, question bank, past papers. No labels needed.
3. Type, for example: **"Read SKILL.md and make notes for DLC Unit 3 from these files."**
4. Check the one-line list of what it thinks each file is. Correct it if it is wrong.
5. Print the PDF. Margins are wider on the binding side for double-sided printing.

**Useful requests**
- "Make the one-page revision for this unit."
- "Add these 5 questions to the unit." (do not remake it)
- "This part is not clear." (attach a screenshot) The engine fixes it everywhere in the unit and keeps the lesson for later units.
- "My teacher does this step differently." (attach a photo)
- After an exam: "Here is the paper. Compare it with the notes and update the engine."

**Photos of handwriting:** one page per photo, straight, in good light.

**To rebuild a PDF on another Mac:** install Python 3, `pip3 install scipy python-pptx pillow`, Google Chrome and Poppler (`brew install poppler`). Then run `python3 maths-unit5/build.py`, or the `build.py` of any other unit.

**To check that the engine still works:** run `python3 check.py`. It takes about a minute, tests every unit and does not change your PDFs. The last line says if something new is broken.

**What is what**

| File | What it holds |
|---|---|
| `SKILL.md` | The engine's steps and checks (the master prompt) |
| `CONVENTIONS.md` | The 27 rules every PDF must follow, and the final audit |
| `PROFILE.md` | How you learn |
| `METHOD.md` | How notes are written, and the rules for each subject |
| `LOG.md` | Decisions, mistakes in sources, your test results |
| `notes.py` | Page design, diagrams, automatic checks, PDF |
| `dbms.py` | Extra helpers for DBMS units: tables, relational algebra, keys and normal forms |
| `inventory.py` | Checks that no slide of a deck was skipped, and writes the unit's `slides.md` |
| `check.py` | One command that rebuilds and checks every unit |
| `audit.py` | Checks a finished PDF: index, links, page numbers, colour, text size, stacked fractions, arithmetic |
| `equations.py` | Recalculates the sums and comparisons printed in a unit |
| One folder per unit | The content and its PDF |

**In ChatGPT or a Claude Project:** upload `SKILL.md`, `CONVENTIONS.md`, `PROFILE.md`, `METHOD.md` and `LOG.md`. The text rules carry over; the automatic checks and the PDF design do not.
