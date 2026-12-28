# Notes Engine: 3-day roadmap and architecture

Version 0.1 · 23 Dec 2026 · Three 2-hour sessions

> **This is the original plan, kept as history. The engine is now in `SKILL.md`, and `README.md` explains how to use it.**
>
> **Changed on 27 Dec 2026.** Experiments 1 to 3 are dropped: the learner prefers theory, then solved question bank answers, then recall, and wants speed. Session 1 now ends with a finished sample unit (Maths Unit 4) in that order. Sessions 2 and 3 stay, but build on this format and test only the end-of-unit recall.

## The idea in one paragraph

The engine turns a source (PPT, PDF, textbook chapter, handwritten scan) into notes, checks them against that source, and then tests you on them. The test results change the next set of notes. Notes that look good but leave you unable to answer a question tomorrow count as a failure.

## Architecture

```
source files + syllabus + past papers
        |
 1 INVENTORY   list every topic, figure, formula and example, with slide/page number
 2 FILTER      mark each one: in syllabus / out / unclear (ask)
 3 PLAN        classify each topic (theory, procedure, numerical, code, diagram) -> pick its layout
 4 WRITE       one topic at a time, using PROFILE + METHOD + DESIGN
 5 CHECK       a separate pass: coverage, facts against source, every number recomputed by code
 6 RENDER      print-ready PDF in one fixed design
 7 TEST        recall questions today, next day, day 7 -> results go to LOG -> weak topics get rewritten
```

**Recommendation: a folder of Markdown files, run as a Claude Code skill.** The same files can be uploaded to a Claude or ChatGPT Project as a backup.

| Option | Quality and consistency | Cost | Verdict |
|---|---|---|---|
| Claude Code skill + Markdown files | Reads PPT/PDF directly, runs code to check answers, makes the PDF | Your existing plan | **Main engine** |
| Claude or ChatGPT Project with the same files | Good text, but checks are weaker and the PDF design is harder to keep fixed | Existing plan | **Backup, and for phone use** |
| Custom GPT | Same as a Project, and locks the rules inside one product | May need a paid plan | Skip |
| Own app or API pipeline | No better notes; you would maintain code and pay per use | Pay per use | Skip. Reconsider only if classmates want to use it |

The Markdown files are the product. The tool that runs them can change.

## What the engine will consist of (your 12 deliverables in 7 files)

| File | Covers your deliverable |
|---|---|
| `PROFILE.md` | 1 Learning profile |
| `ENGINE.md` | 2 Master prompt, 7 Source checks and syllabus coverage, 11 Usage guide |
| `METHOD.md` | 3 Content methodology, 5 Subject-specific rules |
| `DESIGN.md` + one stylesheet | 4 Visual design guide |
| `MODES.md` | 6 Note templates |
| `RUBRIC.md` | 8 Quality rubric |
| `LOG.md` | 9 Feedback and improvement; every decision, test score and change |

10 is the folder itself. 12 is the first real unit it produces.

## Session 1: Understand you (Day 1)

**Objective:** replace guesses about how you learn with test results.

| Time | Activity |
|---|---|
| 0-15 | First questions + cold recall check on topics you already have notes for (baseline score) |
| 15-30 | Second batch of questions, based on those answers |
| 30-65 | **Experiment 1, explanation style.** Three similar-difficulty concepts: one story-first, one diagram-first, one worked-example-first. Closed-book quiz after each |
| 65-90 | **Experiment 2, look versus structure.** Same content in black-and-white, in LD-notes colour, and in a hybrid. Timed: how fast do you find an answer, and what do you redraw correctly? |
| 90-105 | **Experiment 3, depth.** One-page and three-page versions of two similar topics, then an exam-style question on each |
| 105-120 | Decisions |

- **Needed from you:** current syllabus, exam dates, one unit you really have to study, honest closed-book answers.
- **Decide:** base page design, default depth, prototype unit, the second subject for testing.
- **Delivered:** PROFILE v1, chosen page design, baseline scores.
- **Success:** at least 3 profile entries backed by a score rather than an opinion.

## Session 2: Build the engine (Day 2)

**Objective:** a working engine that produces one real topic you can answer exam questions from.

| Time | Activity |
|---|---|
| 0-15 | Closed-book retest of Session 1 topics, 24 hours later. This score, not your same-day preference, picks the winning style |
| 15-35 | Review the drafts of ENGINE, METHOD, MODES and RUBRIC; you decide, I edit |
| 35-75 | Engine generates the first full topic from your real slides. You study it, then take a quiz |
| 75-105 | **Experiment 4, exam transfer.** You write one 10-mark answer by hand from memory; I mark it against your college's scheme format |
| 105-120 | Fix whatever caused lost marks |

- **Needed from you:** source files for the prototype unit, 1-2 past papers with schemes, a photo of your handwritten answer.
- **Decide:** modes (I recommend 4, see below), subject rules, pass mark for the rubric.
- **Delivered:** ENGINE, METHOD, MODES, RUBRIC v0.9; first finished topic.
- **Success:** 100% of in-syllabus items covered, zero wrong numbers, and 7/10 or better on the written answer.

## Session 3: Test, break, ship (Day 3)

**Objective:** prove it works on a different kind of subject and that you can run it without me guiding.

| Time | Activity |
|---|---|
| 0-20 | Closed-book retest of Day 1 topics (48 h) and Day 2 topic (24 h) |
| 20-60 | **Experiment 5, different subject.** Same engine, no rule changes, on a numerical or hardware topic |
| 60-80 | **Experiment 6, blind A/B.** Engine notes against the best notes you already own, names hidden, scored by quiz |
| 80-105 | You run the engine alone in a fresh chat; I only watch for where it is unclear |
| 105-120 | Fix, freeze v1.0, set the day-7 recall check |

- **Needed from you:** source for the second subject.
- **Decide:** what goes into v1.0 and what waits.
- **Delivered:** all 7 files at v1.0, two tested sample topics, usage guide.
- **Success:** you generate a topic alone in a new chat, and engine notes match or beat your best existing notes on the quiz.

## How your 8 phases map

| Phase | Where | What it adds |
|---|---|---|
| 1 Learner | Session 1 | Decides style and depth |
| 2 Methodology | Started (`METHOD.md`), tested in 1 and 2 | Keeps only techniques with evidence |
| 3 Content engine | Session 2 | What to explain, how deeply, in what order |
| 4 Subject rules | Session 2, stress-tested in 3 | Stops one template being forced on every subject |
| 5 Visual design | Session 1, Experiment 2 | One fixed design |
| 6 Modes | Session 2 | Same content, different purpose |
| 7 Quality control | Session 2 | Blocks wrong or incomplete notes |
| 8 Testing | All three | Every session starts with a retest |

## Where I disagree with the brief

1. **10 modes is too many.** They overlap, and each one needs testing. I recommend 4: **Learn** (first-time, conceptual, visual), **Exam** (master notes, topper notes, model answers), **Practice** (numericals, self-testing), **Revise** (last-minute, one-page).
2. **A 100-point self-score is weak on its own.** An AI marking its own work tends to be generous. So accuracy and coverage become pass/fail gates checked by code and a separate pass. The 100-point score is only for comparing versions.
3. **More note versions will not fix recall.** See PROFILE, finding 1. The engine makes one set per unit, then rewrites only the topics you fail.

## Added, because the brief missed it

- **Past-paper map:** topic x marks x year, so depth follows marks.
- **Answer writing:** practising the written answer, not only reading.
- **Source-error flags:** slides and marking schemes contain mistakes (one found already, see LOG).
- **Gap notes:** when you already have decent notes, produce only what is missing.
- **Stop rule:** when a topic passes recall twice, stop making notes on it.

## Honest limits

- Six hours is enough for a working engine and first evidence. It is **not** enough to prove long-term retention; the first real sign is the day-7 test.
- Every experiment has one participant and few questions. Results guide choices; they are not proof.
- Errors can be made rare, not impossible. Faint handwriting and diagrams inside slide images are the riskiest inputs.
- Past papers show patterns. They cannot promise which questions will come.
- Whole units hit plan usage limits, so the engine works topic by topic.
- I work while a session is running, not in the background between sessions.
