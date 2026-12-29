# Conventions for every set of notes

Version 1.1 · 29 Dec 2026 · Rules 1 to 20 and 21 set by the learner; 22 to 27 generalised from the review of Maths Unit 4 that the learner sent and approved. If METHOD or an older unit differs, this file wins.

## A. Structure and organisation

**01. Mandatory index page.** Every full set of notes begins with a properly organised index with accurate page numbers. `build()` in `notes.py` makes it from the headings; never type page numbers by hand.

| Sl. No. | Contents | Page No. |
|---|---|---|
| 1 | Introduction and theory | 2 |
| 2 | Important concepts | 5 |
| 3 | Formula sheet | 8 |
| 4 | Solved question bank | 9 |
| 5 | Exam-oriented questions | 19 |
| 6 | Practice solutions | 21 |

**02. No answer without a question.** Every answer has its complete question immediately above it, including all given conditions, diagrams and subquestions. If the question appears earlier in the document, repeat it before its solution.

**03. Maintain original question numbering.** Keep the numbering of the teacher's question bank, so questions are easy to cross-reference.

**04. Clearly define the syllabus.** At the beginning, state the subject, unit, topics covered and topics excluded.

**05. Maintain source references.** Give the PPT slide, textbook page or question paper wherever available.

## B. Content integrity and learning

**06. Maintain academic honesty.** Clearly distinguish teacher-provided questions, previous-year questions, question-bank questions and AI-generated practice questions. Never fabricate previous-year questions or their importance.

**07. Follow a consistent learning sequence.** Every unit follows this order:

1. Index
2. Theory and concepts
3. Points to remember
4. Formula sheet, wherever applicable
5. Solved question bank
6. Exam-oriented practice questions
7. Detailed practice solutions

**08. Explain the purpose before the definition.** First explain why the concept is needed and what problem it solves. Then give the formal, exam-ready definition.

**09. Teach how to identify the method.** The student should know when and why to use a method, along with how to solve with it. Example, hypothesis testing:

| Condition | Method |
|---|---|
| H₁: μ > μ₀ | Right-tailed test |
| H₁: μ < μ₀ | Left-tailed test |
| H₁: μ ≠ μ₀ | Two-tailed test |

**10. Never give an unexplained formula.** Every important formula includes the formula itself, the meaning of each variable, the conditions for using it, units wherever applicable, and when to use it.

## C. Answer-writing conventions

**11. Follow the teacher's methodology.** Use the notation, terminology, calculation procedure and answer format used in class. Clearly explain any correction to a mistake in the source.

**12. Never skip important intermediate steps.** Explain how one step leads to the next, especially substitutions, sign changes, simplifications and logical decisions.

**13. Write answers according to marks.** Length and depth are proportional to the marks. Use the teacher's marking scheme whenever available.

| Marks | Expected answer style |
|---|---|
| 2 | Definition and key point |
| 5 | Explanation with relevant steps or example |
| 10 | Detailed explanation, diagram and working where applicable |

**14. Clearly highlight the final answer.** Every numerical solution ends with a clearly identifiable final result and its interpretation. Example: **Z = −3.56**. Since −3.56 < −2.58, we reject the null hypothesis at the stated critical value.

**15. Use meaningful diagrams and visualisations.** Use a visual whenever a concept involves structure, movement, relationships or a sequence of operations. Label every diagram properly and place it beside its explanation.

## D. Understanding and retention

**16. Compare commonly confused concepts.** Explain them side by side using consistent criteria. Examples: restoring vs non-restoring division, wait-die vs wound-wait, cascadeless vs strict schedules, permutation vs combination, association vs generalisation.

**17. Include common mistakes.** Every difficult topic has a **Common Mistakes** section: where students lose marks, and how to avoid it.

**18. Verify every answer.** Verify all calculations, programs, truth tables, algorithms and SQL queries wherever technically possible. Explicitly identify missing information and ambiguous questions.

## E. Presentation and quality control

**19. Maintain professional page formatting.**

- Clean black-and-white design
- Readable 12-point body text, measured in the finished PDF. One line that is too wide makes the browser shrink the whole document, so no line may pass the margin
- Clear mathematical notation
- Consistent heading hierarchy
- Proper margins for binding
- Efficient use of page space
- No overlapping text or diagrams
- No unnecessarily empty pages
- No question stranded at the bottom of a page
- A solution that runs onto a new page repeats its question number and title at the top (`split=True` in `item()`)
- No unnecessary decorative elements

## F. Mathematics and evidence

**21. Stack every fraction.** The numerator stands above the line and the denominator below it. Never write a fraction with "/", in formulas, tables, text or hints, also when one fraction stands inside another. In code: `{a//b}` inside `m()` or `eq()`. A slash stays only between words, such as calories/ton, when the source prints it.

**22. Claim only what the data support.** A result that is not significant does not prove that nothing changed. Write "there is not enough evidence of a decrease", not "there is no decrease". Give the level, the decision in the teacher's words (accept or reject H₀), then one sentence in the language of the question. The same care applies outside statistics: rows in a table can disprove a rule, never prove it.

**23. Show where every value comes from.** Each important value is recognisable as given, calculated, assumed or looked up. The first example of each method starts with **Given** and **Find**. An assumed value (such as 5% when no level is printed) is called assumed at the place where it is used.

**24. Teach how to read every table.** If a solution takes a number from a printed table, the theory shows a real part of that table with the row, the column and the result marked, and says what the table's heading means.

**25. Make the student choose.** The think box gives the clue and asks the question. It never gives away the calculated value or the decision. Every unit with more than one method has a mixed set: no section names, no hints, and the answer is the method and the reason, before any calculation.

**26. When two conventions give different answers, say so before the calculation.** Show both results side by side. The teacher's or question bank's convention is the exam answer until the teacher confirms another. The other one is named, with its reason.

**27. Call a shortcut a shortcut.** A rule of thumb from the course (such as "30 or more values: z") is used, and its limits are stated once: when it is exact, when it is an approximation, and which case breaks it. An assumption of a method (such as equal variances) is written as an assumption, not as something the previous test proved.

## G. Final audit

**20. Conduct a compulsory final audit.** Before delivering any PDF, check every line below. Fix each "no". What cannot be fixed is told to the learner.

- [ ] Is the index accurate?
- [ ] Are all syllabus topics covered?
- [ ] Does every answer have its question?
- [ ] Are all subquestions answered?
- [ ] Are calculations verified?
- [ ] Are diagrams correctly labelled?
- [ ] Are final answers highlighted?
- [ ] Are page numbers correct?
- [ ] Has every page been visually inspected?
- [ ] Are missing or ambiguous items disclosed?
- [ ] Is the body text 12 pt in the finished PDF, and is every fraction stacked? (`audit.py`)
- [ ] Does every answer claim only what the data support?
- [ ] Is every value given, calculated, assumed or looked up, and is each table lookup taught?
- [ ] Does the mixed set make the student choose, and do the hints keep the result hidden?
- [ ] Was every close decision checked with unrounded values, and does every picture match its numbers?
