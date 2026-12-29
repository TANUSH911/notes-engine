# Log

Newest at the bottom. Every decision, test score and change goes here.
To continue in a new chat, give it this whole folder and say: "Read all files, then continue from the last LOG entry."

## Decisions

| # | Date | Decision | Why | Status |
|---|---|---|---|---|
| 1 | 23 Dec 2026 | Markdown files are the product; run as a Claude Code skill, Project as backup | Can read sources, check answers with code, and render PDFs at no extra cost | Active |
| 2 | 23 Dec 2026 | Delayed recall outranks same-day preference when they disagree | Goal is exam performance | Proposed |
| 3 | 23 Dec 2026 | Accuracy and coverage are pass/fail; the 100-point score only compares versions | Self-scoring is generous | Replaced by 16 |
| 4 | 23 Dec 2026 | 4 modes instead of 10 | The 10 overlap | Replaced by 16 |
| 5 | 23 Dec 2026 | One set of notes per unit, then rewrite only failed topics | Six Unit 5 files this month | Active |
| 6 | 27 Dec 2026 | Test subject: Maths, Discrete Mathematics and Statistics (26MA3BSDMS), starting with Unit 4, hypothesis testing | Learner missed the CIE and has not started, so old study cannot affect results. "How every test works" comes first because all the Unit 4 tests reuse it | Active |
| 7 | 27 Dec 2026 | Do not make new Units 3-4 notes yet; use the 57-page study guide dated 23 Dec as the reference | It is already complete and well organised. Decision 5 applies | Replaced by 10 |
| 8 | 27 Dec 2026 | Experiment 1 in Unit 4: story-first (logic of a test), picture-first (which tail), worked-example-first (z for one mean) | One question after each, retest next day. Limit: the ideas build on each other, so difficulty is not equal | Stopped, see 10 |
| 9 | 27 Dec 2026 | Default order: theory, solved question bank, one recall page. Scope limited to the question bank | Learner's clear request; also suits beginners | Active, last step replaced by 11 |
| 10 | 27 Dec 2026 | Experiment 1 stopped after idea 1. Decision 7 replaced: Unit 4 notes were made in the new order, because the guide solves only some questions fully and follows a different question bank | Follows decision 9 | Active |
| 11 | 27 Dec 2026 | Recall page replaced by exam-style questions with solutions, plus points to remember. Emphasis on application, fair difficulty | Learner's request; the three DBMS papers give 35 of 40 marks to applied or solved questions | Active |
| 12 | 27 Dec 2026 | Solutions copy the teacher's handwritten format. Files arrive unlabelled and the engine sorts them | Learner's request; the teacher is the one who marks | Waiting for class notes |
| 13 | 27 Dec 2026 | Maths units get a formula list | Learner's request | Active |
| 14 | 27 Dec 2026 | One signature design with themes, replacing plain black-and-white as the only design | Learner's request | Replaced by 21 |
| 15 | 27 Dec 2026 | Design for print | Learner prints most notes | Active |
| 16 | 27 Dec 2026 | Two versions, not 4 modes: full notes and one-page revision. Pass/fail checks, no score out of 100. Replaces decisions 3 and 4 | One full format now covers learning, exam answers and practice | Active; one-page version not tested yet |
| 17 | 27 Dec 2026 | Engine core built: `SKILL.md`, `notes.py`. Tested on DBMS deadlocks (5 pages). Maths Unit 4 rebuilt with it, text unchanged | Prototype on a second subject type | Active; not yet run in a fresh chat |
| 18 | 28 Dec 2026 | Maths Unit 5, Combinatorics, made from the 26MA3BSDMS question bank alone (16 pages, all 28 questions, 5 exam questions, formula list) | Learner chose to start without class notes. Theory is standard textbook theory, labelled as added. Every answer confirmed by a second method in code | Done; redo the solution format when class notes arrive |
| 19 | 28 Dec 2026 | Maths Unit 4 moved to the Unit 5 format (24 pages): one-page formula list, points to remember with t and χ² tables, 5 exam questions (35 marks) in place of the recall page | Learner asked for it. All 41 solved questions unchanged except a × sign in the four Poisson formulas. New answers confirmed with SciPy's own tests | Done; still the 23MA3BSSDM sheet, not the teacher's format |
| 20 | 28 Dec 2026 | Maths Unit 5 theory and all solutions rewritten (16 pages became 25, because steps were added). Answers unchanged. New rules in METHOD ("Explain, do not just state"), a first-time reader pass and an "Understandable" check in SKILL, think boxes in `notes.py` | Learner feedback F1 to F4. The old checks tested coverage and correctness only, so unclear notes passed | Active; Maths Unit 4 and DBMS deadlocks still have the old style |
| 21 | 28 Dec 2026 | The learner's 20 conventions added as `CONVENTIONS.md`; they win over METHOD. `notes.py` now makes the index with real page numbers and repeats each practice question above its solution. Black-and-white is the design | Learner's request (F5) | Active for new units. Unit 4 was rebuilt under it (22). Maths Unit 5 and DBMS deadlocks were made before it and are not updated |
| 22 | 28 Dec 2026 | Maths Unit 4 rebuilt from the sheet under all 20 conventions (24 pages became 35): index, syllabus box, theory from small examples, method flowchart, Common Mistakes, full question wording, think box, five numbered steps and a picture for every test. II.2G added from the 23 Dec guide, because II.2 cannot be solved. Shared helpers moved into `notes.py`; a question now always stays on the same page as its think box | Learner chose Unit 4 over updating Unit 5. All decisions the same as before. Answers solved again from the sheet with SciPy, every printed equation recalculated, every number in the questions compared with the sheet | Active; the first unit made under `CONVENTIONS.md`. Waiting for the learner to read it |
| 23 | 29 Dec 2026 | DBMS Unit 2, Relational Algebra, made from `Unit2-Relational-Algebra.pptx` (109 slides): 53 pages, 28 slide questions and subparts, 6 added practice questions, 9 starred. Query-writing flowchart, clue-word table, redraw list and a 3-day recall plan added for memory | Asked for in `DBMS-Notes-Engine-Prompt.md`. All 20 conventions. Every printed result computed in Python, and the printed SQL run in SQLite | Active. Waiting for the learner to read it |
| 24 | 29 Dec 2026 | DBMS Unit 3, Normal Forms, made from `Unit3-NormalForms.pptx` (216 slides): 64 pages, 44 slide questions and subparts, 6 added practice questions, 10 starred. One small college table is used from page 3 up to 3NF; three decision diagrams | Same request. Closures, keys, normal forms, lossless and preservation tests computed in `solve.py` | Active. Waiting for the learner to read it |
| 25 | 29 Dec 2026 | New shared files: `dbms.py` (tables, relational algebra, FD tools, diagrams, with a self-check) and `inventory.py` (one row per slide, stops if a slide is neither used nor explained) | Both DBMS units need them, and later DBMS units will too | Active |
| 26 | 29 Dec 2026 | LibreOffice is not installed. Decks were rendered with macOS Quick Look, plus an own Chrome rendering of the 20 Unit 2 slides that Quick Look dropped | Fallback allowed by the prompt. Slide text and notes were read straight from the pptx, so only pictures depend on it | Fallback, slides may look slightly different from PowerPoint |
| 27 | 29 Dec 2026 | Instructions updated from the two DBMS units: slide-deck rules and memory rules in METHOD, a "Memorable" check in SKILL, and `audit.py`, which does the mechanical half of the final audit | Learner's request. The checks were made with throwaway scripts before, so the next unit could not have repeated them | Active. The memory rules still need recall scores |
| 28 | 29 Dec 2026 | Rules 21 to 27 added to `CONVENTIONS.md`: stack every fraction, claim only what the data support, show where every value comes from, teach how to read every table, make the student choose the method, show conventions that give different answers before the calculation, call a shortcut a shortcut. The 12 pt rule (19) is now measured, not assumed | An outside review of Maths Unit 4 and the learner's fraction rule (F7, F8) | Active |
| 29 | 29 Dec 2026 | `build()` stops if any line is wider than the page. `audit.py` measures the printed text size and lists fractions written with a slash | Maths Unit 4 was reported as meeting all 20 rules, but two wide lines made Chrome shrink every page to about 9.7 pt. The audit had never measured it | Active. DBMS Units 2 and 3 and Maths Unit 5 already print at 12 pt |
| 30 | 29 Dec 2026 | Maths Unit 4 rebuilt under rules 1 to 27 (35 pages became 61: 12 pt text, stacked fractions, table-reading lessons, mixed practice, recall questions, revision sheet). Corrected: chi-square of VII.10 is 30.40, not 30.29 (e was rounded too early; same decision); "a sample mean never equals the true mean" was false; answers no longer say that something is proved when H0 is accepted; 3.841 added to the table | F7, F8. Full working only on the first question of each method, to limit the length | Active. Waiting for the learner to read it |
| 31 | 29 Dec 2026 | Kept against the review: the sheet's F rule (5% table) stays the exam answer of VI.1, with the 2.5% result beside it; the sheet's s and root of n - 1 stay for a given S.D. | Convention 11, the teacher's method comes first. Only VI.1 changes its decision with the other rule | Until the teacher answers |
| 32 | 29 Dec 2026 | `check.py` added: one command that rebuilds every unit in a temporary copy, recomputes the answers and audits the PDFs. The equation checker is now a file of the engine (`equations.py`) and part of `audit.py` | Every change was tested by hand with throwaway scripts. Tested by planting 10 mistakes; all were caught. That also showed three gaps, now closed: `maths-unit4/solve.py` reported success on a mismatch, the wide-line check missed plain text, and the old equation script skipped 28 comparisons in Maths Unit 4 (all correct) | Active. Not run on GitHub: Linux fonts would move the page breaks. Slide coverage still needs the deck and `inventory.py` |

## Learner feedback

| # | Date | Your words | General rule | Changed |
|---|---|---|---|---|
| F1 | 28 Dec 2026 | "theory is not so clear like, here if u suddenly talk about -3 then how are we supposed to understand all this?" (Unit 5, binomial) | Nothing appears before it is introduced. Example first, then the rule it teaches | METHOD, SKILL step 9, all Unit 5 theory |
| F2 | 28 Dec 2026 | "the questions are very good and test our knowledge but you have not conveyed it properly" (II.2 and II.7) | Every solution first says what the question tests and how to see the method, then gives the exam answer. Every number says where it came from | METHOD, `think()` in `notes.py`, all Unit 5 solutions |
| F3 | 28 Dec 2026 | "you have just made this pdf just for the sake of making it is it?" | Passing the checks is not the goal. The reader understanding it is | New "Understandable" check in SKILL |
| F4 | 28 Dec 2026 | "record all my inputs, generalize them and update both the pdf and the engine" | Feedback always goes three places: LOG in your words, METHOD as a rule, and the unit itself | New section "When the learner gives feedback" in SKILL |
| F5 | 28 Dec 2026 | "these are few conventions, add them to the instructions of the engine" (20 rules) | Rules for every PDF live in one file, and the final audit is compulsory | `CONVENTIONS.md`, SKILL steps 5, 10 and 11, METHOD order, `exam()` and `build()` in `notes.py` |
| F6 | 28 Dec 2026 | "i want the notes to be flawless ... read these notes and find things which you don't understand, then correct and improvise the notes, think of what might be added to make the notes more understandable for new students. It should be very structured and in a way that I can remember everything" (DBMS Units 2 and 3) | The first-time reader pass is done on the finished PDF, page by page, and what it finds is fixed. Every unit ends with things to redraw from memory and a recall plan | METHOD, "Make it stay in memory", and the "Memorable" check in SKILL. Both DBMS units: words defined before use (SQL, domain, NULL, foreign key, natural join), missing row in the 1NF example, two unanswered "why" questions added (U3-S160, U3-S164) |
| F7 | 29 Dec 2026 | "generalize all these fixes and changes and update the engine instructions and rules. After that, with that updated engine, make changes in the Unit 4" (about the attached review of Unit 4) | A review is checked first: recalculate what it disputes, then turn each valid point into a rule for every unit, and say which points were not taken and why | CONVENTIONS 19 and 22 to 27, METHOD, SKILL, `notes.py`, `audit.py`, Maths Unit 4 |
| F8 | 29 Dec 2026 | "in math if you want to represent a fraction, numerator and denominator should not be using "/", instead it should be above and below" | Every fraction is stacked, also inside a sentence or a table. Units such as calories/ton and dates keep the slash | CONVENTIONS 21, `fr()` in `notes.py`, the slash check in `build()` and `audit.py`, Maths Unit 4. Still to do: Maths Unit 5 (25 places) and DBMS Unit 2 (5 places) |

## Source errors found

| Source | Problem | Correct |
|---|---|---|
| DBMS CIE-2 scheme, 11 Dec 2024, Q2b: R(A,B,C,D,E), A->BC, CD->E, B->D, E->A | Lists AC, AB, AD, BE as candidate keys. They contain A or E, so they are only superkeys. CD is not listed | A, E, BC, CD (checked by computing every closure) |
| Unit 4 sheet (23MA3BSSDM), Section II Q2 | Mean and S.D. of the old pesticide are missing, so it cannot be solved | Ask the teacher |
| Unit 4 sheet, all left-tailed tests | Prints accept if z > z_alpha and t > t_alpha | z > -z_alpha and t > -t_alpha |
| DBMS Unit 4.pptx, slide 246 | Says wound-wait may starve a younger transaction. Slide 242 restarts it with the same timestamp, so it eventually becomes the oldest and is never aborted | Reasoned from slide 242, not checked in the textbook. Ask the teacher |
| DBMS Unit 2 deck, slide 11, 16 to 18 | Calls the operator "phi" and says projection takes a predicate | It is pi. It takes attributes. Only sigma takes a predicate |
| DBMS Unit 2 deck, slide 12 | Sigma "stands for selection predicate" | Sigma is the operator, the subscript is the predicate |
| DBMS Unit 2 deck, slide 28 | "After 3 pm" written as Time >= 15 | Time > 15 |
| DBMS Unit 2 deck, slide 31 | Rename list has 3 names for 4 attributes; SQL without commas | Project first, then rename |
| DBMS Unit 2 deck, slide 66 to 68 | Final projection missing; Avinash has no number | Add the projection; first row is 554 Avinash |
| DBMS Unit 2 deck, slide 71, 72, notes of 74 to 76 | Division keeps the common attributes | It keeps the attributes of A that are not in B |
| DBMS Unit 2 deck, slide 79, 80 | Division on c_name fails if two customers share a name | Divide on cid, look up the name last |
| DBMS Unit 2 deck, slide 89 | Rename list misses EMP-ID | Four names for four columns |
| DBMS Unit 2 deck, slide 97, 98 | "Exceeded 10000" also lists a trip of exactly 10000; temp2 undefined | Only trip 12; the amount comes from temp1 |
| DBMS Unit 2 deck, slide 103 | Producer query misses titles that are not in Movies | Right only if every title is in Movies; other version given |
| DBMS Unit 3 deck, slide 5 | Five normal forms | Six names; BCNF is not numbered |
| DBMS Unit 3 deck, slide 44 | B -> C "YES" with the wrong tuple pairs | May hold; compare tuples 1, 5 and 4, 6 |
| DBMS Unit 3 deck, slide 50, 51 | roll_no -> {name, age} called multivalued | An ordinary FD; the MVD of 4NF is different |
| DBMS Unit 3 deck, slide 61, 69 | Superkey is a set of keys; candidate keys are single columns | A set of attributes; a candidate key may have several |
| DBMS Unit 3 deck, slide 78 | Essential attributes determine the rest | True only if their closure is R |
| DBMS Unit 3 deck, slide 90 | Only ABD given as key | ABD, ACD and ADE |
| DBMS Unit 3 deck, slide 106 | DNUMBER -> DLOCATIONS is an FD | Several locations for one number, so it is multivalued |
| DBMS Unit 3 deck, slide 131 | Part of the primary key may be NULL; AB is the key | No part may be NULL; AB is a key only if AB -> D is added |
| DBMS Unit 3 deck, slide 141 notes, 146, 214 | 3NF forbids only "non-prime by non-prime" | Formal test: X superkey or A prime (R(M,N,O,P) shows the gap) |
| DBMS Unit 3 deck, slide 147 | No partial dependency | A -> DE and B -> F are partial |
| DBMS Unit 3 deck, slide 179 | BC is a candidate key | BC+ = {B, C}. Keys are AB and BD |
| DBMS Unit 3 deck, slide 181, 210 | Every determinant is a candidate key | Of a non-trivial FD, a superkey (slide 175 is right) |
| DBMS Unit 3 deck, slide 184 | Only StudNo underlined | Key is {StudNo, Advisor} |
| DBMS Unit 3 deck, slide 186, 210 | 4NF allows no MVD at all | No non-trivial MVD whose left side is not a superkey |
| DBMS Unit 3 deck, slide 199 | 5NF = Projected Normal Form | Project-Join Normal Form |
| DBMS Unit 3 deck, slide 200, 204 | Rule does not fit the rows; the table is called 5NF | Rule needs a third condition; R1, R2, R3 are in 5NF, ACP is not if the rule holds |
| DBMS Units 2 and 3 decks | Small slips (spelling, headings, names) | Listed in the "Small slips" table of each PDF |

## Open questions

- Maths Unit 5: does the teacher write nCr, C(n, r) or stacked brackets, and use the d(n) recurrence or the full series? II.6 was read as "no letter has all its copies together".
- The DBMS syllabus on file is dated 15 Nov 2023. Your Unit 5 notes include distributed, cloud, in-memory and IoT databases, which it does not list. Need the current syllabus.
- Maths: date of the next exam, and which units it covers.
- Maths Unit 4: which question bank is current? The sheet on file is 23MA3BSSDM; the 23 Dec guide follows a newer one (26MA3BSDMS) with 8 questions the sheet does not have. The guide prints only one of them in full (II.2, now II.2G in the notes). For the other 7 it has only answers, so the new sheet is needed.
- F-test with a two-sided H1: 5% table (as the sheet says) or 2.5%? It changes the answer to VI.1.
- DBMS Units 2 and 3: no syllabus, question bank, marking scheme or class notes were supplied. Marks on the practice questions are suggestions, and the answer format is ours. ER modelling is not in the Unit 2 deck; minimal cover and 3NF synthesis are not in the Unit 3 deck. Are they examined?
- DBMS Unit 3, slide 153 (scan): the arrow into Emp_name is faint. Read as Emp_no -> Emp_name.
- DBMS Unit 3, slide 131: the notes assume AB -> D, because the two given FDs do not reach D.
- DBMS corrections above were proved from the slides' own data or by computation, not checked in the textbook. Ask the teacher which wording to use in the exam.

## Test scores

| Date | Topic | Score | Delay since study | Notes used |
|---|---|---|---|---|
| 23 Dec 2026 | Baseline Q1: wait-die vs wound-wait | 0/2 outcomes. Context right (deadlock prevention, timestamps, one transaction aborted). Rule wrong: said wait-die aborts the younger, wound-wait aborts the older. No confidence given | Unknown | Unknown; the 22 Dec gap notes cover it |
| 27 Dec 2026 | Q1 reverse case (younger asks, older holds), after a short correction | 2/2, confidence 3-4 of 5 | Explained 23 Dec; explanation still visible in the chat, so this shows understanding, not recall | Chat only: one rule + "older does the first word, younger does the second" trick |
| 27 Dec 2026 | Baseline Q2: restoring division, A negative after subtracting M | 1/2, confidence 4 of 5. Knew A = A + M; left out q0 = 0. The question did not say there were two steps. Learner says they knew it and just did not mention it | Unknown | Unknown; the 21 Dec CIE 3 notes cover it |
| 27 Dec 2026 | Baseline Q3: candidate key from functional dependencies | Not attempted: topic not studied yet. Replaced with a MongoDB query question | - | - |
| 27 Dec 2026 | Baseline Q3 (replacement): MongoDB find with filter + projection, asked for one query | Filter, name-only and hiding _id all known. Written as two separate queries instead of one, and `_id=0` instead of `_id:0`. Said "not so sure" | "Few days" since revising (own words) | Unknown |
| 27 Dec 2026 | Exp 1, idea 1 (story-first): logic of a test, diesel engines, z = -3.56, critical 2.58 | 1/3. Hypotheses right. Compared -3.56 < 2.58 with the sign, so accepted instead of rejecting; the conclusion followed from that | Same day, explanation visible | Chat story. Likely cause: "ignore the sign" was one phrase with no reason given |
| 27 Dec 2026 | Exp 1, idea 1 retry after adding a number line and the reason for ignoring the sign: z = -1.64 and -2.10, critical 1.96 | 2/2. Restated the rule in own words as a range, -1.96 to 1.96 | Same day, explanation visible | Chat number line |
