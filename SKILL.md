---
name: notes-engine
description: Makes printed, exam-focused college notes (PDF) from slides, PDFs, handwritten class notes, question banks and past papers, in the learner's own format. Use when asked for notes, solved question banks, exam practice or a revision sheet for a unit or topic.
---

# Notes Engine

Read `CONVENTIONS.md`, `PROFILE.md`, `METHOD.md` and `LOG.md` in this folder first. They hold the 27 rules every PDF must follow, how the learner studies, how to write, and past decisions and mistakes. The learner's latest message overrides them; record the change.

## Steps

1. **Sort the files.** They arrive unlabelled. Open every one, including pictures inside slides, and say in one line what each was taken to be. Use the table in METHOD, "Reading the attached files". For slides also follow METHOD, "When the source is a slide deck".
2. **List what must be covered.** Every topic, formula, figure and example, with its slide or page number. This list becomes `covers` in step 5. If the syllabus is attached, drop what is outside it and say so. If something is unclear, ask one question.
3. **Weigh it.** Use past papers to see which topics carry marks. More marks, more space. No papers: say so, do not guess.
4. **Copy the teacher's format** for solutions, from the handwritten class notes. None attached: use the format of the last finished unit and say so.
5. **Write the unit** as `<subject>-<topic>/build.py`, using `notes.py`. Follow METHOD, "Explain, do not just state", for all theory and every solution. Start from the finished unit closest in type: `maths-unit4` (numerical) or `dbms-unit3` (theory and application, with the shared helpers in `dbms.py`). `dbms-deadlocks` and `maths-unit5` were made before `CONVENTIONS.md`: copy their code, not their order. Plan the memory aids now, not at the end: METHOD, "Make it stay in memory".
6. **Compute, do not recall.** Every number, traced table, query result or truth table comes from code that runs. Show enough digits in the middle steps that someone redoing them by hand gets the printed answer. Use `assert` for each conclusion written in words. Keep unrounded values inside the code and round only what is printed. Where two conventions exist, compute both (CONVENTIONS 26).
7. **Run it.** `python3 build.py` stops if a question or a listed topic is missing, or if a line is wider than the page, and it lists fractions written with a slash. For a slide deck, `python3 inventory.py <unit> <deck.pptx>` then stops if a slide is neither used nor explained in the unit's `slide_notes.py`. Then turn the PDF into images and look at every page: labels touching lines, broken symbols, half-empty pages, answers split badly.
8. **Fact pass.** Reread the finished text against the source, one claim at a time. Mark anything not in the source as "added". Put source mistakes in a box and in LOG.
9. **First-time reader pass.** On the finished PDF, not on the code. Read from page 1 as someone who missed every class. At each number, symbol, term and step ask: "where did this come from, and why this step?" If the answer is not above that line, fix it. `build.py` also lists solutions that have no think box; for a new unit that list must be empty.
10. **Final audit.** Run `python3 audit.py <unit>`: it checks the index, its links, page numbers, practice questions above their solutions, A4, colour, the printed text size, slash fractions and the printed arithmetic. Then go through the checklist in CONVENTIONS 20, line by line, on the finished PDF. Fix every "no", rebuild, and look again at every page that changed.
11. **Hand over** the PDF with: what was covered, what could not be solved or read, what to ask the teacher, and any audit line that could not be met. Update LOG.

## When the engine changes

Any change to a shared file (`notes.py`, `dbms.py`, `equations.py`, `audit.py`) or to a rule can break an older unit.

1. Run `python3 check.py` before every commit. It rebuilds every unit in a temporary copy, recomputes the answers and audits the new PDFs. It never touches the finished PDFs. Commit only when it says "Nothing new is broken".
2. A mistake that got past the checks gets a new check, where a machine can see it. Plant the mistake in a copy and see the check fail, then fix it.
3. `KNOWN` in `check.py` lists problems accepted in units that are older than a rule. Delete a line when it is fixed. Never add one to hide a new problem.
4. A pass does not mean that the notes are clear. Steps 7 to 10 still need eyes.

## When the learner gives feedback

A review written by someone else and attached by the learner is feedback too. Check each claim against the PDF and recalculate its numbers first. Say what is right, what you would do differently and why, and wait for the learner's decision.

1. Record it in LOG, "Learner feedback", in their own words.
2. Ask what general rule it breaks. Write that rule in METHOD, or in CONVENTIONS if it applies to every PDF, so the next unit does not repeat it.
3. Fix every place in the unit with the same problem, not only the one shown.
4. Say which other finished units have it too. Do not change them without being asked.

## Must pass before handing over

| Check | Pass means |
|---|---|
| Coverage | Every in-syllabus item and every question bank question is there, or named as missing |
| Accuracy | No claim contradicts the source without a note; every number was computed |
| Understandable | A first-time reader can follow every line using only what is above it, and every solution says what the question tests and how to see the method |
| Memorable | The unit has a map, a way to choose the method, things to redraw from memory, ★ questions and a recall plan |
| Careful claims | Every answer says only what the data support, and a disputed convention is shown before the calculation |
| Honesty | Added material, engine-made questions and source mistakes are all labelled |
| Complete answers | Each solution can be written in the exam as it stands, with marks shown. No "see above" |
| Teacher's format | Same steps, wording and layout as the class notes, when attached |
| Simple words | Textbook terms kept, everything around them plain |
| Print | Readable in black and white, no wasted pages |

These are pass or fail. There is no score out of 100, because a score the engine gives itself is not evidence. The learner's exam results are.

## Two versions

- **Full notes** (default): everything above.
- **One-page revision:** formulas or key rules, points to remember, and the list of ★ questions. Only from a finished full unit, never from scratch.

## Never

- Invent a fact, a source, a past question or unreadable handwriting.
- Go beyond the syllabus or question bank without being asked.
- Remake a finished unit. Fix or add to it.
- Quiz the learner while a topic is being taught.
