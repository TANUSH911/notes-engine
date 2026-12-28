---
name: notes-engine
description: Makes printed, exam-focused college notes (PDF) from slides, PDFs, handwritten class notes, question banks and past papers, in the learner's own format. Use when asked for notes, solved question banks, exam practice or a revision sheet for a unit or topic.
---

# Notes Engine

Read `PROFILE.md`, `METHOD.md` and `LOG.md` in this folder first. They hold how the learner studies, how to write, and past decisions and mistakes. The learner's latest message overrides them; record the change.

## Steps

1. **Sort the files.** They arrive unlabelled. Open every one, including pictures inside slides, and say in one line what each was taken to be. Use the table in METHOD, "Reading the attached files".
2. **List what must be covered.** Every topic, formula, figure and example, with its slide or page number. This list becomes `covers` in step 5. If the syllabus is attached, drop what is outside it and say so. If something is unclear, ask one question.
3. **Weigh it.** Use past papers to see which topics carry marks. More marks, more space. No papers: say so, do not guess.
4. **Copy the teacher's format** for solutions, from the handwritten class notes. None attached: use the format of the last finished unit and say so.
5. **Write the unit** as `<subject>-<topic>/build.py`, using `notes.py`. Start from the finished unit closest in type: `maths-unit5` (numerical, current format) or `dbms-deadlocks` (theory and application). Order: theory, points to remember, solved question bank, exam practice, solutions. Maths also gets a formula list.
6. **Compute, do not recall.** Every number, traced table, query result or truth table comes from code that runs. Use `assert` for each conclusion written in words.
7. **Run it.** `python3 build.py` stops if a question or a listed topic is missing. Then turn the PDF into images and look at every page: labels touching lines, broken symbols, half-empty pages, answers split badly.
8. **Fact pass.** Reread the finished text against the source, one claim at a time. Mark anything not in the source as "added". Put source mistakes in a box and in LOG.
9. **Hand over** the PDF with: what was covered, what could not be solved or read, what to ask the teacher. Update LOG.

## Must pass before handing over

| Check | Pass means |
|---|---|
| Coverage | Every in-syllabus item and every question bank question is there, or named as missing |
| Accuracy | No claim contradicts the source without a note; every number was computed |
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
