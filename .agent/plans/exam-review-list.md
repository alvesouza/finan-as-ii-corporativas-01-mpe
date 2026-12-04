# Plan — Exam review list (30 exam-level / really hard questions, whole course) + explainer TTS

User request (2026-12-04): one large list built from the existing lists, exam-level and hard
questions across the entire course, each tagged with the list it comes from, at most 30
questions; an explainer TTS for them; then commit and push to origin.

## Deliverables
1. `Listas/lista-exam-review.md`: 30 blocks, grouped by course topic, Tier 2 (Exam) and
   Tier 3 (Really hard) only. Each block: heading, `**From list:**` line (origin list, its
   number there, its tier there, where the worked solution is, other lists holding the same
   exercise), then the original `**Source:**` line and the verbatim statement + context
   sub-block, copied byte-for-byte from the origin list (rules/exercise-lists.md 1–3).
2. `Listas/lista-exam-review.pdf` via `python -I tools/list_pdf.py` (pandoc + LuaLaTeX).
3. `Leituras/exam-review-explainer-narrated.txt`: explainer (not a reading of the statements):
   per question the set-up in brief, the idea being tested, the solution path with the key
   numbers from the existing worked solutions, and the trap. Speechify conventions: plain
   text, math in words, no hostile symbols; Step 6 check must pass.

## Selection (30) — origin list · its number
Topic 1 (accounting, FCF): PS1 Ex2 · class-topic1 #8
Topic 2A (valuation, state prices, MM): PS2 Ex1 · r2 #12 · class-topic2a #8
Topic 2B (taxes, distress, payout): PS2 Ex2 · PS2 Ex3 · r3 #12 · r3 #14
Topic 3 (asymmetric information): PS3 Ex1 · PS3 Ex2 · r7 #11 · class-topic3 #7 · class-topic3 #5 · r5 #13
Topic 4A (moral hazard, rationing, collateral): PS4 Ex1 · PS4 Ex2 · class-topic4a #4 · r4 #12
Topic 4B (asset substitution, overhang): PS5 Ex1 · PS5 Ex2 · class-topic4b #8 · r7 #17
Topic 5 (nonverifiable income, termination, sovereign debt): PS3 Ex3 · PS5 Q3 · class-topic5 #8
Other syllabus topics: r6 #6 (liquidity) · r8 #11 (governance/activism) · r9 #11 (M&A) · r10 #11 (macro)
Not drawn from: the six article lists (paper-reading questions, mostly original), and the
original (`**Origin:**`) exercises of the topic lists: only real exercises are used.

## Steps
1. Problem-set statements: transcribed from the PS PDF page images (pdftotext loses Greek).
   Source line: `**Source:** Problem Set <n> (course problem set, Listas/PS<n>.pdf), Exercise <k>, p. <p> (PDF <p>) · Answer in source: no (worked solutions in Listas/PS<n>-solutions.pdf)`.
2. Book blocks: a scratchpad script cuts `### <n>.` … next `---` from each origin list and
   re-heads it; nothing inside the block is edited.
3. Checker: extend `tools/check_lists.py` with a `Problem Set` key that reads the PS text
   (`Listas/markitdown/PS<n>.txt`, created for PS3–PS5 with pdftotext like PS1–PS2), so all
   30 blocks are verified. Gate: `30 exercises checked, 0 failures`.
4. PDF build; open it to check rendering.
5. Explainer: three subagents write ten questions each from the list blocks + the worked
   solution files; I write intro, topic bridges, pitfalls, self-test and the five-line close,
   assemble, and run the Step 6 symbol check.
6. Commit only the new/changed files of this task (not the untracked Ewens v3 deck files), push.
