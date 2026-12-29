# Learning methodology

Version 0.5 · 29 Dec 2026 · Order, exam pattern, file reading, slide decks, writing rules, memory, subject rules, design, evidence.

"Checked" = searched on 23 Dec 2026; I read abstracts and summaries, not full papers.
"General knowledge" = not looked up yet, so treat as weaker.

## Default order for every unit (CONVENTIONS 07)

1. **Index**, made by `build()`. Right after it: subject, unit, topics covered, topics excluded.
2. **Theory** that a first-time reader can follow: the question it answers, a tiny example, then the rule. See "Explain, do not just state". Difficult topics end with Common Mistakes.
3. **Points to remember**, one short list, then what to redraw from memory. See "Make it stay in memory".
4. **Formula sheet**, for maths and wherever formulas exist: formula, meaning of each symbol, conditions, units, when to use it.
5. **Question bank solved**, every question, numbered as in the sheet, written the way it should appear in the exam. Mark the few that cover every method with a star, for when time is short.
6. **Exam practice**, a few new questions set the way a fair BMSCE teacher would: not too hard, mostly application, with marks. Labelled as made by the engine.
7. **Practice solutions**, from the next page, each with its full question repeated above it. The recall plan closes the last page.

### BMSCE CIE pattern (from three DBMS papers: Jul 2022, Feb 2024, Dec 2024)

| Part | Marks | Style |
|---|---|---|
| A | 5, no choice | Define, list, explain with an example |
| B | 15, three questions of 5, no choice | "Analyze", "find the output", "identify", "complete the query" |
| C | 20, two questions of 10, internal choice | Design or solve from a given situation |

Other subjects may differ. Check their papers first when attached.

### Reading the attached files

| File | Used for |
|---|---|
| Slides, PDF, textbook | What to cover, and the facts |
| Handwritten class notes | Solution format: step order, wording, layout, method the teacher uses |
| Question bank | What to solve |
| Past papers | Which topics carry marks, question style |

- Say in one line what each file was taken to be, so a wrong guess is caught early.
- If the class notes and the textbook use different methods, follow the class notes and mention the difference.
- If the class notes contain a mistake, keep the format, correct the mistake and say so.
- Unreadable handwriting: ask, never guess.

This fits the evidence for beginners: studying worked solutions before attempting problems [2], then retrieval at the end [1].

### When the source is a slide deck (from DBMS Units 2 and 3, 29 Dec 2026)

- **Read every slide**: text, tables, pictures, scans, speaker notes, hidden slides. `inventory.py` keeps one row per slide. Each slide is used, or the reason for leaving it out is written down.
- **Find the hidden questions.** Slides ask in titles, too: "Why do we remove...?", "Is this relation in 2NF?". Every one gets a full answer. Slides have no question numbers, so use unit and slide: U3-S147.
- **A slide's answer is a claim, not a fact.** Recompute it from the slide's own data, including anything called "given", such as a list of keys. 27 boxes of corrections were needed in two decks.
- **Show a correction as** *Slide says*, *Check*, *Correct*, beside the question it affects, and in LOG. Harmless slips go in one table, "Small slips on the slides". Say whether it was proved from the data or looked up in the textbook.
- **Only a schema on the slide?** Add a few rows, labelled "added", so that each step has a visible result.
- **Faint or missing part?** Say how it was read, and what changes if it is read differently.

## Explain, do not just state (from learner feedback, 28 Dec 2026)

Correct and complete is not enough. The reader has only what is written above the line they are on.

**Theory, in this order for every topic**

1. **The question** this topic answers, in one plain sentence.
2. **A tiny case** small enough to list or draw completely, so the answer can be seen without a formula.
3. **The rule or formula**, shown to give the same answer as the tiny case.
4. **Each twist on its own**, with its own small example first, then the rule it teaches.
5. **How to recognise it** in a question, and the steps.

**Nothing appears from nowhere**

- Every number, symbol, letter and term is introduced before it is used. A rule that mentions (−3y) needs an example with −3y above it.
- Say where each number in a solution comes from: "1 block + 23 letters = 24 items", not "24".
- Say what a symbol means each time a new section starts using it. Never rely on a formula list further on.

**Every solved question has two parts**

1. **Think box** (`think()` in `notes.py`): *what it tests*, meaning the skill or trap the question was set for, and *how to think*, meaning the clue that gives the method and the idea in plain words.
2. **Exam answer**: complete steps, as they should be written.

- Good questions deserve the most explanation. If a question has an unusual twist (missing data, a bound instead of a value, a formula used backwards), explain the twist first.
- Where possible, end with a check the reader can do: a list, a picture, a smallest case, or a rough size.
- Questions of the same type still get a think box, but only for what is new in them.
- The think box stops before the result: "Is a gap of 3 minutes large when the times jump between 15 and 32?", not "3 minutes means nothing" (CONVENTIONS 25).
- The first example of each method is written out in full: Given, Find, the clue, the table lookup, every step. Later examples of the same method keep the complete question and all steps, and drop explanations the reader already has. This keeps a unit printable.

**Teaching a choice**

- **Ask what would count as evidence.** A keyword is only a clue. "Improved" means lower for a response time and higher for marks. Define the quantity, or the order of subtraction, first; then the direction follows.
- **Same data, different question.** Put two questions with the same numbers side by side and name the one difference that changes the method.
- **Show one wrong solution per difficult method**: the tempting step, why it fails, the repair.
- **Two short recall questions after each theory topic**, with the key at the end of the notes.

**Short means no wasted words. It never means skipped steps.**

## Make it stay in memory (from learner feedback, 29 Dec 2026)

Asked for in the learner's words: "very structured and in a way that I can remember everything". The parts are based on the evidence below; whether they work for this learner is not tested yet, so put recall scores in LOG.

1. **One small example for the whole unit.** The same little table or situation carries every new idea, until it no longer fits. The teacher's example comes second.
2. **A map at the start**, showing how the topics connect.
3. **A way to choose the method**: a decision diagram, or a table from clue words to method ("every" means ÷, "not" means −).
4. **A near miss beside each rule**: the case that looks right and is wrong.
5. **Memory tricks with a reason.** Say why the trick works and where it stops. No reason, no trick.
6. **Two tables after Points to remember**: "Redraw these from memory", and "Wrong result? Find the step".
7. **A one-page revision sheet** as the last page, easy to find and to take along: what is compared, what counts as evidence, where the table value comes from, what may be concluded.
8. **About ten ★ questions**, each for a different skill.
9. **A recall plan just before the revision sheet**: tomorrow, day 3, day 7, each naming what to redraw and which questions to solve with the notes closed.

## Writing rules

- One idea per block. Say why it exists, then the rule, then an example with real values.
- Keep the exam term and explain it in plain words beside it.
- Give every small rule its own line with its reason. Rules without a reason were the ones missed (PROFILE 7).
- Use a picture when the content has structure, flow or position. Labels go on the picture. Never as decoration.
- Compare things that get mixed up in one table, side by side.
- One analogy only for a hard abstract idea.
- After each exam solution, say how marks are lost. Base it on schemes and on LOG when possible.

## Subject rules

| Type | Theory shows | Solved answers show | Exam practice asks | Check with |
|---|---|---|---|---|
| Maths | How to choose the method, how to read the tables, formula list | Every step with stacked fractions, then the answer in words | New numbers, same methods as the bank | Code recomputes everything with unrounded values. If printed steps are rounded, say how far a check by hand may differ |
| DBMS | Definitions, diagrams, comparison tables | Full query or full design; the table after every step, and why a row was kept or rejected | Given a table, schedule or requirement: analyze, trace, design | Run queries; code for keys, normal forms, schedules |
| DLC | Circuit, truth table and working together | Step tables with every register or signal | Design a circuit, trace an algorithm, minimise | Code simulates the circuit or algorithm |
| OOP and programming | Concept, smallest working program, its output | Complete program and output | Find the output, find the error, write a class for a situation | Compile and run it |
| Data structures, algorithms | Idea, steps, picture after each step, cost | Trace on given data | Trace on new data, choose a structure and justify | Run it on the same data |
| Pure theory | Short points sized to marks | Points, diagram, example | Apply it to a situation | Second read against the source |

Only the Maths and DBMS rows have been tested so far.

## Page design (print first)

- A4, 12pt, wide margin on the binding side, black on white. Nothing depends on colour alone.
- Bold only for words that earn marks. Boxes only for things to remember or to ask about.
- Diagrams beside the text they explain, to save paper.
- Full list: CONVENTIONS 19. All styling sits in `CSS` in `notes.py`, so it changes in one place.

## Evidence behind the method

| Technique | Verdict | How the engine uses it | Basis |
|---|---|---|---|
| Active recall / retrieval practice | **Core** | Every topic ends with closed-book questions; answers on another page | Checked [1] |
| Spaced repetition | **Core** | Retest next day, day 3, day 7 | Checked [1] |
| Worked examples | **Core** for numericals, SQL, algorithms | Full solution, then one with steps missing, then one alone | Checked [2] |
| Dual coding (words + diagram) | **Core** where content has structure or flow | Labels sit on the diagram, not in a separate key | Checked [3] |
| Cognitive load | **Core**, as a rule for cutting | One idea per block; remove decoration | Checked [4] |
| Elaborative interrogation ("why is this true?") | **Use** | One "why it exists" line per concept | Checked [1] |
| Feynman technique (self-explanation) | **Use** | "Explain it to the examiner" prompt, at the end of a topic. Not inside worked examples: one meta-analysis found such prompts reduced their benefit [2] | Checked [1], as self-explanation |
| Interleaving | **Use in Practice mode only** | Mix problem types that look alike; not for theory reading | Checked [5] |
| Mind maps | **Use, but you draw it** | Engine gives a one-page map; you redraw it from memory | Checked [6] |
| Analogies and stories | **Limited** | One per hard abstract idea, with where it breaks down. Never as decoration | Partly checked [4] |
| Chunking | **Use** | Group long lists into 3-4 named parts | General knowledge |
| Progressive disclosure | **Use** | One-line answer, then explanation, then exam depth | General knowledge |
| Highlighting, summarising, rereading | **Do not rely on** | Bold only the words that earn marks | Checked [1] |
| Matching a "learning style" | **Reject** | Format follows content, not a visual/verbal label | Checked [7] |

## Sources

1. Dunlosky et al. (2013): practice testing and distributed practice rated high utility; elaborative interrogation, self-explanation and interleaving moderate; highlighting, summarising and rereading low. https://www.pubmed.gov/26173288/
2. Worked examples in mathematics, meta-analysis: medium effect, g = 0.48. https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf
3. Mayer, multimedia learning: consistent support for words with graphics and for labels placed next to the part they describe. https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf
4. Interesting but irrelevant detail lowers learning (58 studies); the average harm looks small, and one 2021 study did not find it consistently. https://www.sciencedaily.com/releases/2020/03/200319103223.htm and https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8442593/
5. Brunmair and Richter (2019): moderate overall (g = 0.42), small and variable for maths, caution for text. https://pubmed.ncbi.nlm.nih.gov/31556629/
6. Schroeder et al. (2018): making concept maps g = 0.72, studying ready-made ones g = 0.43. https://link.springer.com/doi/10.1007/s10648-017-9403-9
7. Hattie and O'Leary (2025): effect of matching instruction to style d = 0.04. https://link.springer.com/article/10.1007/s10648-025-10002-w
