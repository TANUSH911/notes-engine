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
| 21 | 28 Dec 2026 | The learner's 20 conventions added as `CONVENTIONS.md`; they win over METHOD. `notes.py` now makes the index with real page numbers and repeats each practice question above its solution. Black-and-white is the design | Learner's request (F5) | Active for new units. The three finished PDFs were made before this and are not updated |

## Learner feedback

| # | Date | Your words | General rule | Changed |
|---|---|---|---|---|
| F1 | 28 Dec 2026 | "theory is not so clear like, here if u suddenly talk about -3 then how are we supposed to understand all this?" (Unit 5, binomial) | Nothing appears before it is introduced. Example first, then the rule it teaches | METHOD, SKILL step 9, all Unit 5 theory |
| F2 | 28 Dec 2026 | "the questions are very good and test our knowledge but you have not conveyed it properly" (II.2 and II.7) | Every solution first says what the question tests and how to see the method, then gives the exam answer. Every number says where it came from | METHOD, `think()` in `notes.py`, all Unit 5 solutions |
| F3 | 28 Dec 2026 | "you have just made this pdf just for the sake of making it is it?" | Passing the checks is not the goal. The reader understanding it is | New "Understandable" check in SKILL |
| F4 | 28 Dec 2026 | "record all my inputs, generalize them and update both the pdf and the engine" | Feedback always goes three places: LOG in your words, METHOD as a rule, and the unit itself | New section "When the learner gives feedback" in SKILL |
| F5 | 28 Dec 2026 | "these are few conventions, add them to the instructions of the engine" (20 rules) | Rules for every PDF live in one file, and the final audit is compulsory | `CONVENTIONS.md`, SKILL steps 5, 10 and 11, METHOD order, `exam()` and `build()` in `notes.py` |

## Source errors found

| Source | Problem | Correct |
|---|---|---|
| DBMS CIE-2 scheme, 11 Dec 2024, Q2b: R(A,B,C,D,E), A->BC, CD->E, B->D, E->A | Lists AC, AB, AD, BE as candidate keys. They contain A or E, so they are only superkeys. CD is not listed | A, E, BC, CD (checked by computing every closure) |
| Unit 4 sheet (23MA3BSSDM), Section II Q2 | Mean and S.D. of the old pesticide are missing, so it cannot be solved | Ask the teacher |
| Unit 4 sheet, all left-tailed tests | Prints accept if z > z_alpha and t > t_alpha | z > -z_alpha and t > -t_alpha |
| DBMS Unit 4.pptx, slide 246 | Says wound-wait may starve a younger transaction. Slide 242 restarts it with the same timestamp, so it eventually becomes the oldest and is never aborted | Reasoned from slide 242, not checked in the textbook. Ask the teacher |

## Open questions

- Maths Unit 5: does the teacher write nCr, C(n, r) or stacked brackets, and use the d(n) recurrence or the full series? II.6 was read as "no letter has all its copies together".
- The DBMS syllabus on file is dated 15 Nov 2023. Your Unit 5 notes include distributed, cloud, in-memory and IoT databases, which it does not list. Need the current syllabus.
- Maths: date of the next exam, and which units it covers.
- Maths Unit 4: which question bank is current? The sheet on file is 23MA3BSSDM; the 23 Dec guide follows a newer one (26MA3BSDMS) with 8 questions the sheet does not have.
- F-test with a two-sided H1: 5% table (as the sheet says) or 2.5%? It changes the answer to VI.1.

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
