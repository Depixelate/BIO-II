# PLANS.md: Exam-ready Word notes for BIO II Unit 2 (Ch 23–27)

For: a Codex agent (GPT-6.1 Sol) running in `/Users/velusamykaruppagounder/Documents/BIO II`.

Save this file in the project as `PLANS.md`; OpenAI's Codex guide recommends a `PLANS.md` / execution plan for long, multi-step work.
- Work through the stages in order.
- Keep the **Progress** section at the end of this file updated (done, next, decisions, problems), so work can resume if interrupted.
- Reasoning effort: OpenAI's GPT-6 guide says to start with the default `medium` and increase it if the quality gain is worth the time. Use `high` for the writing stages (quick guides, clue indexes) if `medium` output misses facts.

**How to work** (from OpenAI's GPT-6 guide):
- This plan is the user's authorization to do all of it. Infer intent and scope from it.
- Finish each stage before asking; the user's review comes at the end of each stage, on a concrete result.
- Read-only actions and reversible edits to the files named here don't need approval.
- Don't stop at acknowledgments or a restated plan.
- The user's instructions here take precedence over any other guidance file. If `AGENTS.md` or anything else seems to conflict, name the exact file and line when you raise it.

## Goal
The user is a BIO II student taking **Exam 2 (Ch 23–27)**, which closes **Fri Oct 30, 2026**.
- The exam is open-book: printed notes allowed, **no pictures**, no computer.
- They haven't studied fully, so they need printed Word documents that **teach the material** (plain-language quick guides) and let them **look things up fast** (all slide text in order, figures in words, indexes).

**Done when:**
- every chapter, Ch 23–27, has two finished, checked Word files (§3, decision 2);
- `AGENTS.md` records this setup as the standard for later units.

Deliver in stages (§4–§7) and tell the user after each stage what's ready to print.

## Constraints (also in `AGENTS.md`; read that whole file first)
- Never modify, rename, move or delete the PowerPoint decks in `Chapter PPTs and Other Study Materials/`. Never delete any file without asking the user. Don't open or script the PowerPoint app.
- Every fact in the notes must trace to a slide (or its text alternative) or the textbook; cite slide codes.
  - When a slide and the textbook disagree, the textbook wins.
  - Never mention Ch 20–22 content.
- Don't weaken or skip the build script's checks to make a build pass. Fix the content or the code instead.

## When to ask the user
Ask only when the answer would change what the user gets and nothing here decides it. Examples:
- the page budget can't be met above about 9 pt;
- a check still fails after two real attempts at a fix;
- something would need deleting or overwriting beyond the build outputs named here.

For anything else, choose sensibly, note it in Progress, and continue.

## 1. Context: what exists now
- **History:** the previous conversation's transcript (built by a Claude Code session) is at `/Users/velusamykaruppagounder/.claude/projects/-Users-velusamykaruppagounder-Documents-BIO-II/2261b77e-6003-4937-a85d-565a58f2b2e5.jsonl`. It's about 72 MB of JSON lines; `grep`/`jq` it for specific details rather than reading it whole.
- **Builder:** `Slide Notes Tools/build_print_docx.py` builds the notes as a **Word document (.docx)**, the format the user chose.
  - It reads the untouched decks plus `Slide Notes Tools/print_notes_data.py`, which holds everything that isn't slide text.
  - It reuses content functions from `Slide Notes Tools/build_print_notes.py` (`Chapter`, `glossary`, `term_index`, `fmt_refs`, `groups`, `check_citations`, `FONT_NAME`/`FONT_FILE`). That file also builds an older PDF version; leave the PDF part alone.
- **Run it:** `cd "Slide Notes Tools" && PYTHONDONTWRITEBYTECODE=1 /tmp/printnotes-venv/bin/python build_print_docx.py --only 23`.
  - Create the venv once: `python3 -m venv /tmp/printnotes-venv && /tmp/printnotes-venv/bin/pip install python-pptx pymupdf python-docx defusedxml`.
  - LibreOffice is installed at `/Applications/LibreOffice.app`. The script runs it headless with the environment variable `SAL_USE_VCLPLUGIN=osx`; without it, headless LibreOffice can't see the Mac's fonts and silently substitutes others.
  - A successful run ends with `checks passed`.
- **Done so far:** `Printed Exam Notes/Ch 23 Printed Notes.docx`. Arial Narrow 11.25 pt, 2 columns, 15 pages in LibreOffice. Contents:
  - page 1: five reminders for ruling out answers, then a contents map with page numbers;
  - all Ch 23 slides headed by their codes (23.2.17 = chapter 23, section 2, slide 17), with figures as words and "Textbook:" corrections;
  - lookup pages (comparison tables, sequences, n/2n/3n, uses, clue index, glossary, term index).
- **Page numbers** in the contents are **PAGEREF fields**:
  - each slide heading has a Word bookmark, and the contents line holds a field showing that bookmark's page number;
  - LibreOffice updates them automatically; Word does when you select all and press F9.

  Use the same mechanism for every new "see page X" pointer.
- **Only Ch 23 has data** in `print_notes_data.py`. Ch 24–27 have none yet.
- **Content sources:**
  - `Unit 2 Study Guide.md`, already checked: §2 "Unit 2 in plain English" and its "Six ideas"; §8 cross-chapter tables; §9 per-chapter "What this chapter is about", key terms, "Understand" bullets, look-up tables; §11 slide errors.
  - `Exam Pattern Analysis.md`: how the professor writes questions.
  - The textbook PDF in `Official Textbook/` (PDF page = book page + 19).
- **Slide text for review:** `build_print_notes.py --only CH --dump file.txt`. The chapter must be listed in `print_notes_data.CHAPTERS`.

## 2. The user's decisions (all confirmed; follow exactly)
1. **Word documents only.** Keep building with `build_print_docx.py`.
2. **Each chapter separately, like Ch 23, as two files per chapter:**
   - `Printed Exam Notes/Ch NN Printed Notes.docx`: the main file, with the quick guide, all slides and the chapter's lookup tables;
   - `Printed Exam Notes/Ch NN Index.docx`: that chapter's **clue index, glossary and term index**, and nothing else.

   The three indexes appear only in the index file. Split Ch 23's existing file the same way.
3. **Page budget: at most 10 double-sided sheets per chapter, counting that chapter's main and index files as printed separately (each rounded up to whole sheets).** (Updated Oct 28: counting pages together hid that 15 + 5 pages is 11 sheets.)
   - Use **one body font size for all chapter and unit files**: Unit 2 is 11.5 pt (the user's choice, Oct 28: everything half a point smaller); `--fit` finds the largest size, in half points, that fits with a page to spare.
   - `SHEETS_PER_CHAPTER = 10` and `FONT_SIZE = 11.5` in `print_notes_data.py`.
4. **One quick guide at the front of each main file,** as long as the chapter needs (no fixed length; see `AGENTS.md`):
   - big picture first;
   - **one part per section, in order**;
   - **no separate section intros** in the slide pages. Each section heading gets only a one-line pointer: "Quick guide for this section: page N" (a PAGEREF field to a bookmark on that guide part).
5. **Two columns everywhere.** The user found mixed layouts confusing (some pages with one table across both columns, others with two tables side by side).
   - The two wide Ch 23 tables ("Plant groups", "Life cycles compared" in `print_notes_data.TABLES`, marked `"wide": True`) become one small table or block per group or life cycle inside a column.
6. **A thin vertical line between the two columns, and borders on all table cells.** Black is fine.
   - Use Word's column separator (`w:sep="1"` on each section's `w:cols`).
   - Use thin (about 0.5 pt) table borders (`w:tblBorders`, including inside borders).
   - No shaded fills (toner).
7. **Page 1 of each main file:**
   - a short "how to use these notes in the exam" box: find the key term or clue in the question → look it up in this chapter's Index file (clue index or term index) → go to the slide → check the look-alike table → rule out answers with absolute words ("only", "all", "always", "must", "every"; always wrong on Unit 1);
   - then the contents: quick guide parts, sections, lookup pages, and "Indexes: see Ch NN Index".
8. **Page 1 of each index file:** its own contents (clue index, glossary, term index, with page numbers).
9. **This is the standard for later units too** (Units 3–5), so record it in `AGENTS.md` (§3).

## 3. Step 0: update `AGENTS.md` (do first, quickly)
Rewrite its section "Printed exam notes" so a future agent can repeat this for any unit. It must say:
- **Format:** Word only (`build_print_docx.py`). The PDF builder is legacy.
- **Files:** two files per chapter, main and index (decision 2); the contents of each.
- **Budget:** 10 double-sided sheets per chapter, main plus index; one font size for all files; the largest that fits (`--fit`).
- **Quick guide** rules (decision 4, §4), and that guide statements cite slides.
- **Layout:** decisions 5–8.
- **Figures, corrections, lookup tables and indexes:** keep the existing rules already in that section.
- **The verification checklist** in §8.
- **The per-chapter workflow** in §5, as "how to do a new chapter", with Ch 23 as the worked example.

Keep the rest of `AGENTS.md` unchanged. OpenAI's Codex guide: "A short, accurate `AGENTS.md` is more useful than a long file full of vague rules"; when it grows large, keep it concise and reference task-specific markdown files.
- Put the full how-to (the per-chapter workflow, the data fields and the verification checklist) in a new `Slide Notes Tools/PRINTED_NOTES.md`.
- Make the `AGENTS.md` section a short summary of the decisions plus "follow `Slide Notes Tools/PRINTED_NOTES.md`".

## 4. Stage 1: quick guides for all five chapters (deliver first)
- **Write one quick guide per chapter** for someone who has **never seen the material**, as one continuous story:
  1. the big picture for the whole chapter in 3–4 sentences;
  2. one part per section, in order, headed like the section ("24.3 Roots, slides 26–34"). Each part gives:
     - the key ideas in plain words, each with a concrete example and its slide codes;
     - how the pieces connect (what does what, in what order, n vs 2n where it matters);
     - the look-alike pairs behind the believable wrong answers;
  3. a closing "look these up, don't memorize" list.
- **Sources:** the chapter's slides (dump them), study guide §2, §8 and §9 for that chapter, and the textbook to explain.
- **Data:** a new `QUICK_GUIDE` in `print_notes_data.py`, e.g. `{ch: {"intro": [paragraphs], "sections": {section_number: [paragraphs or (subheading, [bullets])]}, "look_up": [items]}}`.
- **Rendering** (`build_print_docx.py`), right after the chapter heading:
  - its own paragraph styles, inheriting the font from Normal so one font change still covers everything;
  - no border box (the user's decision, Oct 28: in two columns it drew a box around each column); the guide is set apart by its own headings and position;
  - a bookmark on each section part for the pointers.
- **Section numbers** (confirm against `Deck.section` in `Slide Notes Tools/build_slide_notes.py`):
  - Ch 23: 23.1 = slides 3–15, 23.2 = 16–30, 23.3 = 31–35, 23.4 = 36–53, 23.5 = 54–91.
  - Ch 24: 24.1 = 3–17, 24.2 = 18–25, 24.3 = 26–34, 24.4 = 35–49, 24.5 = 50–55.
  - Ch 25: 25.1 = 3–18, 25.2 = 19–27, 25.3 = 28–48.
  - Ch 26: 26.1 = 3–23, 26.2 = 24–35, 26.3 = 36–46.
  - Ch 27: 27.1 = 3–19, 27.2 = 20–26, 27.3 = 27–35, 27.4 = 36–41.
- **Done when:**
  - all five guides are written and checked against the slides and textbook;
  - Ch 23's main file is rebuilt with its guide;
  - `Printed Exam Notes/Unit 2 Quick Guides.docx` (all five guides together) exists as a temporary reading copy while Ch 24–27 are built. Tell the user it's temporary; the final guides live in each main file.

## 5. Stage 2: Ch 24–27 main and index files (in exam order 24 → 25 → 26 → 27; deliver each when done)
For each chapter:
- **Add it to `print_notes_data.CHAPTERS`** and fill the same fields Ch 23 uses: `CAPTIONS`, `PROCESS`, `CORRECTIONS`, `TEXT_ALT_MATCH`, `TA_SKIP`, `CYCLES`/`FRAMES` (figures built up over several slides), `FIG_SKIP`, `TYPO_FIX`, `INDEX`, `GLOSSARY`, `CLUES`, `TABLES`, `SEQUENCES`, `PLOIDY`, `USES`.
- **Figures** (pictures aren't allowed): print the deck's full text alternative (hidden slides at the end of each deck).
  - Text alternatives not hyperlinked to their slide: match them by title in `TEXT_ALT_MATCH`.
  - Slides with only a short alt text (about 33: Ch 24: 8, Ch 25: 6, Ch 26: 13, Ch 27: 6) get the textbook caption where it adds something.
  - Use the textbook's own process description (`PROCESS`) for: root specializations (Ch 24 slide 33), leaf diversity (24/55), the auxin–cytokinin ratio (26/15), how ABA closes stomata (26/19), etiolation (26/43), insect pollinators (27/18).
  - Ch 24, 26 and 27 decks are 14th edition, so their figure numbers may differ from the 2024 Release textbook; match by content. Ch 25 matches.
- **Corrections** (study guide §11):
  - Ch 24 slides 42 (woody stems do have vascular tissue) and 27 (lignin isn't a protein);
  - Ch 25 slides 4 (N missing from the macronutrients) and 19 (confusing wording);
  - Ch 26 slide 29 (roots, not stems, have root caps) and the slide 56 text alternative (mislabeled);
  - Ch 27 slide 5 (a microspore *becomes* the male gametophyte).
- **Main file lookup tables:** comparison tables, sequences, n/2n/3n, uses, look-alikes, from study guide §8/§9. Rows cite slides as `(chapter, slide)` tuples; `check_citations` verifies them.
- **Index file:**
  - term index (`INDEX`: start from the study guide §9 key terms);
  - glossary (terms no slide explains);
  - clue index (`CLUES`: a scenario's clue → answer + slide, grouped by organisms, structures, processes).
  - Audit each index pattern's hits in context for false matches (e.g. "ground pines" under Pines, "nonflagellated" under Flagellated sperm).
- **Done when:** both files exist and pass §8.

## 6. Stage 3: final layout and build
- Apply decisions 5–8 to all ten files.
- Rebuild everything at the single largest font size where every chapter's main plus index pages are at most 20.
- **Done when:** all files pass §8 at that size.

## 7. Stage 4: wrap-up
- Make sure `AGENTS.md` matches what was actually built.
- Update `PROGRESS.md`.
- Ask the user whether to delete the leftovers: `Printed Exam Notes/Ch 23 Printed Notes (large print).pdf` and the temporary `Unit 2 Quick Guides.docx`. Don't delete without their OK.

## 8. Verification (before every delivery)
- The script's checks pass:
  - all slide text, figure text and corrections are in the main file;
  - every cited slide mentions what it's cited for;
  - LibreOffice's layout: budget met, contents page numbers and headers correct, no pictures, the chosen font.
- Word-format validation passes:
  - run `/tmp/printnotes-venv/bin/python /Users/velusamykaruppagounder/.claude/skills/synced/ab055352-cf2f-45fe-8803-a8ad83e0e208_dc4ee915-8171-4bdf-b702-eb59eff3b83a/docx/scripts/office/validate.py <file>.docx`; it must print "All validations PASSED";
  - if that path is missing, at least confirm LibreOffice converts the file without errors.
- Convert each file to PDF with headless LibreOffice (as the script does) and **look at every page**: gaps, cut-off tables, column line and table borders present, no boxes around the columns.
- Check every quick-guide statement and glossary definition against the slides and textbook. Report anything you couldn't verify rather than guessing.
- `shasum` of the decks, `Chapter PPTs and Other Study Materials/Speaker Notes/` and `Textbook Links/` is unchanged before and after.
- **Tell the user each time:**
  - what's done and each file's page count;
  - anything not verified;
  - print steps: LibreOffice or Word, paper size US Letter (this Mac's printer queue defaults to A4), scale 100%; print odd pages, put the stack back in, then print even pages.

## Progress
(Update as you work: date, what was done, what's next, decisions, problems.)
- 2026-10-28 (Claude Code): PLANS.md created. Step 0 done: AGENTS.md section rewritten (short summary), full how-to in `Slide Notes Tools/PRINTED_NOTES.md`. venv at /tmp/printnotes-venv. Note: `Printed Exam Notes/~$ 23 Printed Notes.docx` is a stale Word lock file from Oct 25 (Word isn't running); left in place.
- Stage 1: guide text lives in `Slide Notes Tools/quick_guides.py` (`QUICK_GUIDE`, imported by print_notes_data.py once rendering is added). Ch 23 guide WRITTEN.
- All five guides WRITTEN in quick_guides.py (Ch 23-27, about 800-1500 words each), from the slides and study guide; not yet machine-checked.
- Next: add a citation check for the guides + guide rendering (gray/thin box, bookmarks, section pointers) to build_print_docx.py, then build `Unit 2 Quick Guides.docx` (all five) and rebuild Ch 23 with its guide.
- 2026-10-28 (Claude Code, cloud session): user feedback: (1) the Ch 24–27 guides were thinner than Ch 23's; expand all to Ch 23's depth, 10 pages total is fine; (2) remove the box around each column (keep the column line). Done:
  - Ch 24–27 guides rewritten from the slides, text alternatives, study guide and textbook (1,600–2,160 words each; Ch 23 1,550). `Unit 2 Quick Guides.docx`: 10 pages at 11 pt, about 2 per chapter. Citation check passes.
  - Guide styles no longer have paragraph borders (in two columns they drew a box around each column). The page-1 how-to box keeps its border; its pBdr is now placed where the Word schema wants it (the validator had flagged it).
  - Builder runs on Linux too: `soffice` from PATH, and Liberation Sans Narrow (apt `fonts-liberation-sans-narrow`, same letter widths as Arial Narrow) for measuring and the font check. Mac behavior unchanged.
  - Slide-text reader (build_print_notes.py) now reads equation text (a14:m: e.g. "Ethylene (H2C=CH2)", "Pr", "Pfr", "H+") and text boxes inside mc:AlternateContent, which python-pptx skipped (26.1.10, 26.1.20, 26.3.37, 26.3.38 were empty), and whole multi-line titles (26.2.31, 26.2.33, 27.1.4, 27.4.40).
  - Ch 23 rebuilt as main + index: 12.25 pt, 15 + 5 = 20 pages, all checks pass (interim size; Stage 3 sets the final shared size).
  - Found for Stage 2: 25.2.21 and 25.3.41 have ion symbols as MathType OLE pictures: (H+), (K+), (NO3− and HPO4²−), H+, K+ (rebuild those slides' sentences in the data); 24.5.52's text alternative says CO2 leaves the leaf (it enters: correction); 24.4.42 lists only bark and pith (wood missing); textbook p. 437 says monocot roots have secondary growth but p. 440 says only conifers and woody eudicots do (slide 24.3.30 says they don't); hypocotyl: 27.2.22 "stem" vs 27.2.24 figure "root axis".
- Stage 2 done (same day): Ch 24, 25, 26, 27 data in print_notes_data.py (one block per chapter at the end of the file) and their main + index files. Per chapter: textbook captions and figure descriptions (24.3.33, 24.5.55, 26.1.15, 26.1.19, 26.3.43, 27.1.18 and others), corrections, comparison tables, look-alikes, sequences, n/2n/3n (Ch 27), uses, clue index, glossary (textbook definitions, mostly its glossary at PDF pp. 921–946), term index (audited for false hits).
  - Corrections added: 24.3.27 lignin; 24.4.42 woody stems (+ wood missing from the regions); 24.5.52 CO2 enters; 25.1.4 N missing; 25.2.19 wording; 25.3.30 tracheids have pits, not perforation plates; 25.3.34 wilted cell's potentials are all lower inside; 26.1.17 abscission is ethylene's; 26.2.29 roots; 26.3.41 mislabeled text alternative (moved to 26.2.35); 27.1.5 microspore becomes; 27.2.24 hypocotyl; 27.2.26 part A is a eudicot.
  - New data fields: SLIDE_TEXT (rebuilt slide text: 24.1.15 heading, 25.1.16 soil layers, 25.2.21 and 25.3.41 ions), FIG_FIX (typos in figure text: "rhizone", "drape", "Cose", "(2,4-D)Gibberellins"), TEXT_ALT_MATCH value None (unlink a mislabeled text alternative). Photo credits and "Figure 25B"-style labels are filtered as junk. Term-index entries now apply only to their own chapter.
- Stage 3 done: full build (`build_print_docx.py`, --fit) chose 12.25 pt for all ten files; Ch 23 20 pages (15 + 5), Ch 24 14 (11 + 3), Ch 25 12 (10 + 2), Ch 26 11 (9 + 2), Ch 27 12 (10 + 2). All checks pass; every page looked at.
- Stage 4: AGENTS.md and PRINTED_NOTES.md updated.
- 2026-10-28, user follow-up (all done):
  1. Whole-unit files for printing in one go: `Unit 2 Printed Notes.docx` (58 pages) and `Unit 2 Index.docx` (16 pages), each chapter on a new right-hand page. Bug found and fixed on the way: LibreOffice's PDF export dropped the inserted blank pages, so stored page numbers would have been short by one or more after Ch 23; now `IsSkipEmptyPages` is false and the layout check compares every printed page number with the real page.
  2. Open questions follow the textbook: 24.3.30 monocot roots do undergo secondary growth (p. 437; correction added); 27.2.24 hypocotyl contributes to the stem (p. 496). Study guide §11 now lists every slide error found while building the notes.
  3. Old PDFs moved to `Printed Exam Notes/Old/`; stale `~$ 23 Printed Notes.docx` deleted; `Unit 2 Quick Guides.docx` kept and rebuilt by every full build.
  5. Guides resized by content, not to a target: one rule for every chapter (explain every high-priority concept; one line per item in organism lists; numbers, extra examples, uses and textbook-only extras left to the tables). Ch 23 gained the high-priority points it lacked (23.1.11 tissues, 23.1.15 spores vs seeds disperse, 23.5.81 features, 23.5.86–87 cell counts); Ch 24–27 lost repeats, examples, uses and textbook extras. Words: Ch 23 1,660; 24 1,880; 25 1,660; 26 1,550; 27 1,750.
  - Full build: 12.25 pt; Ch 23 20 pages, 24 14, 25 12, 26 11, 27 12; all checks pass.
- 2026-10-28, review follow-up (user: "do all the recommended changes"):
  - Fonts: everything in the chapter and unit files half a point smaller (body 11.5 pt; headings 12–16 pt; page header 8.5/7.5 pt), set as `FONT_SIZE` in print_notes_data.py. The old "12.25 pt" was really 12 pt (Word stores half points); sizes are now whole or half points, and headings are fixed steps from the body size (`SIZE_STEP`). The Quick Guides copy is unchanged (11 pt).
  - Budget now counts sheets per file (15 + 5 pages was really 11 sheets). Result: Ch 23 9 sheets (14 + 4 pages), Ch 24 7 (10 + 3), Ch 25 6 (9 + 2), Ch 26 5 (8 + 2), Ch 27 6 (9 + 2); Unit 2 Printed Notes 51 pages, Index 14, Quick Guides 10. `--fit` (largest size with a page to spare) also gives 11.5 pt.
  - Monocot roots (24.3.30): follow the slide (no secondary growth); the textbook contradicts itself, so its correction was removed (user's decision).
  - New "Textbook:" corrections: 23.1.9 gravity, 23.3.32 Cooksonia (extinct rhyniophyte, not a lycophyte), 23.5.74 and 23.5.77 species counts, 23.5.78 Nanjinganthus, 24.3.26 root cap, 24.4.46 pith vs primary xylem, 25.1.3 CO2 is inorganic, 26.1.10 auxin's receptor is in the nucleus, 27.1.9 label counts, 27.1.12 tube cell doesn't divide, 27.1.13 garbled life-cycle description. All listed in the study guide's §11.
  - Guides rewritten for clarity (every term explained where it first appears; organisms placed in their groups, e.g. Cooksonia; no absolute words; no repeats) and gaps filled (tracheophytes, cortex stores food, vascular rays, alternate leaves, pressure and osmotic potential, cations, critical length, turgor-movement triggers, compound ovary). Removed: a stale sentence about 26.3.41, the hydroponics "only", fern uses, Archaefructus.
  - Builder: checks every correction is printed, exits with an error on any problem, and says plainly what its citation check does. Corrections now count as slide text for the citation check and term index.
  - AGENTS.md now holds all the user's printed-notes preferences from this thread; PRINTED_NOTES.md has the guide writing rules and the deeper verification steps.
- 2026-10-28, handwriting font: the files the user prints (Unit 2 Printed Notes.docx, Unit 2 Index.docx) now use the user's Handwriting Final font (`Slide Notes Tools/fonts/HandwritingFinal.otf`, `UNIT_FILE_FONT`) for all text, at the same sizes; the chapter files and the Quick Guides copy keep Arial Narrow. The first version of the font lacked the minus sign "−" (U+2212, in NO3− and HPO4²−); the user supplied an updated font that has it. Builds now warn about any character a file's font lacks, check that all text in each file is in its font, and check the sheet budget per chapter in the whole-unit files. Result: Unit 2 Printed Notes 48 pages, Index 14; per chapter in those files, Ch 23 9 sheets (14 + 4 pages), Ch 24 7 (10 + 4), Ch 25 5, Ch 26 5, Ch 27 5.
- 2026-10-28, final review: figure-description typos fixed (23.1.13 "(2)" → 2n, 23.4.41 "fernroot", 23.5.59 "needless leaves", 24.4.36 "budscale", 25.2.23 "breaking own ATP"); Ch 25's text alternatives now write ions as the slides do (K+, Ca2+, H+, NO3−, Zn, Cu) instead of "K plus", "C a 2 plus"; new correction 24.1.9 (periderm = cork + cork cambium); three guide sentences that were stronger than their slides reworded ("only the shady-side cells", "every cell", "every plant"); study guide: Cooksonia line, hypocotyl answer and key term, 24.1.9 row. Checked and left: LibreOffice drops the running header on each later chapter's first page in the whole-unit files (a right-hand-page-break quirk; Word shows it; that page has no slides). Print note added: keep "Export automatically inserted blank pages" on when making a PDF from LibreOffice.
- 2026-10-29, new layout (user's request, Oct 28):
  - Main files: just the slides and lookup tables. The quick guides and their pointer lines are gone (they're only in `Unit 2 Quick Guides.docx`), and so is the contents.
  - Titles are `Ch. NN: <chapter name>` (index: `... (index)`), with no repeated chapter heading.
  - The how-to box appears once, at the start of Ch 23 (the unit's first chapter).
  - Each chapter's index starts with the contents: pages in the matching main file, fixed numbers checked against that file's PDF.
  - Glossary rewritten as key terms for every chapter, and term index rewritten as main place (def.) + 2–3 far-apart places with short keywords. Both are now in `Slide Notes Tools/index_data.py`; the old `INDEX`/`GLOSSARY` blocks are gone from `print_notes_data.py`.
  - Slide codes stay chapter.section.slide (page-based codes were considered and dropped).
  - Checker gap fixed: the handwriting font's PDF doesn't flag bold, so the running-header check had silently skipped the unit files. Slide headings are now found by position.
  - Result: Ch 23 9 sheets (12 + 5 pages), Ch 24 6 (7 + 4), Ch 25 6 (7 + 3), Ch 26 5 (6 + 3), Ch 27 6 (7 + 3). Unit 2 Printed Notes 38 pages, Index 21; per chapter in those files 9, 6, 5, 5, 5 sheets.
  - Independent check: all 518 contents entries match the slide headings in fresh PDFs, and all 4,818 printed slide codes match the decks.
- 2026-10-29, final review of the new layout, evening chapters out:
  - Term index: Ch 24–27 now list every named organism or example, as Ch 23 already did: cocklebur, clover, Jatropha, celery, mangrove, grapes and others, each with what it illustrates. Every glossary term that appears on a slide now has its own entry.
  - Key topics that had no entry were added in all chapters (e.g. osmosis, receptors, flowers, leaves, stems, adaptations to land).
  - The builder now writes "see" lines for the other terms in an entry's name ("Petiole see Blade, petiole"), so each half of a look-alike pair can be found alphabetically.
  - A new check fails the build when a glossary term that appears on a slide only says "see Glossary".
  - Glossary additions: the group lists in Ch 23 (bryophyte, pteridophyte and gymnosperm groups); ground and vascular tissue (Ch 24); biological clock (Ch 26); ovary / ovule, pollen tube and polar nuclei (Ch 27).
  - The index's first-page header now names the contents.
  - Result: Ch 23 9 sheets (12 + 6), Ch 24 7 (7 + 5), Ch 25 6 (7 + 4), Ch 26 5 (6 + 3), Ch 27 6 (7 + 4). Unit 2 Index 24 pages; per chapter in the unit files 9, 7, 5, 5, 5 sheets.
  - Independent check: 518 contents entries and 5,182 printed slide codes, all correct.
- 2026-10-29, one page numbering and page-based index codes (user's choice):
  - Every slide code in the index files is now chapter.page.slide: the main-notes page with that slide's heading (23.2.17 on page 5 → 23.5.17). Ranges across pages print as 23.5.17–23.6.18. The main notes keep chapter.section.slide.
  - One continuous numbering per unit: main notes pages 1–38, index pages 1–24. The chapter files are exact slices of the unit files with the same numbers (e.g. Ch 24 Printed Notes = pages 13–19), so they now use the handwriting font too.
  - The build lays out the unit files first, then the chapter files, each with its starting page number. Every chapter's first page is a right-hand-page section with no running header, in every file. LibreOffice puts a document's first page 4 pt lower than a later chapter's first page, which moved a line, so this keeps the slices identical.
  - New checks: every index code and contents page against the main notes' PDF; each chapter file page by page against the unit file.
  - Independent check, from fresh PDFs: 3,314 index codes correct; each chapter file's pages and printed numbers match the unit file; chapter index text = its part of the unit index.
  - `--fit` now says 12.5 pt would fit; kept at the user's 11.5 pt.

- 2026-11-04, Unit 3 (Ch 28–30), the user's request: "generate Unit 3 notes", figure descriptions as bullet points, fuller quick guides with diagrams, and a printable guide:
  - Multi-unit build: each later unit has `unitN_data.py`, `unitN_index.py`, `unitN_guides.py`; `--unit N` picks the unit (default the latest). Unit 2's files are unchanged and weren't rebuilt.
  - Every slide compared with the textbook (pp. 504–574). 23 corrections ("Textbook:" notes), three garbled figure descriptions replaced by the textbook figure's (`FIG_TEXT`: 29.1.8, 29.5.34, 29.6.43), typo fixes; all listed in the new `Unit 3 Study Guide.md`.
  - Figure descriptions print as bullet points (`fig_points`; `FIG_SPLIT` for long timelines). Fixed a splitter bug (the "p." abbreviation also matched word endings like "group.").
  - Quick guides written fuller than Unit 2's, with 39 diagrams (38 from the slides, the animal family tree from textbook p. 510) in a one-column reading copy, and a printable copy without pictures whose slide codes point to main-notes pages.
  - `--fit` gives 13 pt. Result: Ch 28 9 sheets (12 + 6 pages), Ch 29 6 (8 + 4), Ch 30 7 (9 + 3). Unit 3 Printed Notes 29 pages, Index 13; guides reading copy 36 pages, printable 11 pages (6 sheets). Term index: organisms in an entry name get their own "see" lines (e.g. Clams see Bivalves: clams, oysters...).

- 2026-11-04, final review of Unit 3 (equal depth across chapters):
  - Measured each chapter (guide words per slide, diagrams, glossary, term index, clues); Ch 29 and Ch 30 were thinner. Now: guide words per slide 45 / 45 / 41; diagrams 22 / 17 / 12 (51 in all); glossary 53 / 41 / 36; term index 155 / 111 / 93 entries (plus "see" lines); clues 54 / 43 / 44.
  - Guides: added the missing slide points (cell walls and movement, Clonorchis, tapeworms and nutrient absorption, crayfish coelom and sexes, birds' instinct, the old family split of apes and humans, Ardi's equal-sized sexes); softened "bipedalism didn't start in grassland" to the slide's wording; the pupa cited to the textbook.
  - Glossaries: the words the slides use unexplained (buoyancy, orbit, septum, ungulates, ruminants, gestation, gait, dentition, foraging...), each with its own term-index entry; adaptive radiation and ruminants follow the textbook glossary.
  - Result: Ch 28 9 sheets (12 + 6), Ch 29 7 (8 + 5), Ch 30 7 (9 + 4); 13 pt still the `--fit` size. Guides reading copy 45 pages, printable 11. All checks pass; independent check of 2,008 index codes, the slices and 337 printable-guide codes: 0 problems.

- 2026-11-04, quick guides rewritten for learning (the user's request: "as pedagogical and easily understandable as possible", with research):
  - Research: plain-language guidelines; Mayer's multimedia principles (signaling, coherence, contiguity, segmenting, pre-training); cognitive load theory (split attention, redundancy); Dunlosky et al. 2013 (practice testing high, elaboration moderate); concepts first, jargon second (McDonnell, Barker & Wieman 2016); the IES guide on linking abstract and concrete; Glynn's Teaching-With-Analogies; refutation-text meta-analyses; Alfieri et al. 2013 on comparing cases; advance organizers. The rules are written up in PRINTED_NOTES.md, "Writing the quick guides". The primary pages couldn't be opened from this session (the network policy blocks those sites), so the rules rest on search summaries.
  - All three Unit 3 guides rewritten to them: a "Big idea" for every section (15); concept before term, with key terms in bold where defined; word roots from the textbook; the "why" for features; analogies with their limits; "Myth / Fact" refutations for real misconceptions; long sentences split; diagram captions that say what to look at; 2–4 "Check yourself" questions with answers per section (49 in all, reading copy only).
  - Builder: `{"big"}` and `{"check"}` items, `**bold**` terms; the printable copy now names the textbook figure where the reading copy shows it.
  - Result: guides reading copy 47 pages, printable 13 pages (7 sheets). Notes and index unchanged (Ch 28 9 sheets, Ch 29 7, Ch 30 7). All checks pass; independent check: 2,008 index codes, the slices, and 370 printable-guide codes, 0 problems.

- 2026-12-02, Unit 5 (Ch 44–47), the user's request: "Do the same thing that you did for Chapters 28-30 for Chapters 44-47" (the decks were pushed to main the same day):
  - New `unit5_data.py`, `unit5_index.py`, `unit5_guides.py`; the four decks added to `DECKS`. Every slide compared with the textbook (pp. 813–897): 22 "Textbook:" corrections, 5 garbled figure descriptions replaced by the textbook figure's (`FIG_TEXT`: 44.2.16, 45.3.57, 46.3.47, 47.1.15, 47.3.45), typo fixes; all in the new `Unit 5 Study Guide.md`, with three points to ask the professor (the tropics' 26.5° vs 23.5°, the trade winds' direction, the barnacle example).
  - Figure descriptions as bullet points; the final review also rewrote about 25 short alt texts ("Set of 2 panels shows ..." filler, a four-panel figure called three panels, "(c )") and typeset the formulas (N₂, NH₄⁺, NO₃⁻, H₂O).
  - Glossary / term index per chapter: 47 / 117, 56 / 142, 58 / 138, 46 / 106; clues 63 / 75 / 63 / 54; 11–12 lookup tables each. Fixed `listed()` in `build_print_notes.py` so a glossary term with a non-ASCII letter (Müllerian) matches its index entry.
  - Quick guides by the research-based rules, compared side by side and evened out: guide words per slide 70 / 61 / 71 / 65; self-test questions 22 / 22 / 22 / 21; diagrams 18 / 25 / 22 / 14 (79 in all; Ch 47 uses every one of its 14 picture slides). Added the missing Ch 47 slide points, analogies with their limits, misconception notes, and the heterotroph word root (textbook p. 317, Ch 18; the autotroph root is only in Ch 20, which isn't used).
  - `guide_figures.py` now stores photos as JPEG when that is under half the PNG size: the reading copy fell from 130 MB (over GitHub's 100 MB limit) to about 21 MB.
  - `--fit` gives 13 pt. Result: Ch 44, 45 and 46 9 sheets each, Ch 47 8 (budget 10). Unit 5 Printed Notes 46 pages, Index 23; guides reading copy 69 pages, printable 18 pages (9 sheets). All build checks pass (2,890 index codes); an independent check of 1,446 unit-index codes and 534 printable-guide codes against the main notes' printed page numbers found 0 problems. The four decks' checksums are unchanged.

- 2026-12-02, Unit 5 at 11 pt, guides revised from new research, final review (the user's request: "Make it 11 pt for index, main notes, and print copy of quick guide", plus guides "as pedagogical and easily understandable as possible" with deep research, and one last review):
  - `FONT_SIZE = 11` for Unit 5 (main notes, index, printable guides); recorded in AGENTS.md. Unit 2 (11.5 pt) and Unit 3 (13 pt) unchanged.
  - Research (search summaries; the publishers' pages are blocked from the cloud session): text cohesion for low-knowledge readers (McNamara et al. 1996), causal chains, Mayer's pre-training, worked examples, Kiewra's matrix research on relations across topics, conversational style (Ginns et al. 2013), elaborated feedback (Van der Kleij et al. 2015), refutation texts (Danielson et al. 2024), signaling for novices (Richter et al. 2016). Added to PRINTED_NOTES.md, "Writing the quick guides".
  - Applied to all four guides alike: processes as arrow chains (merged with the prose they summarize, not added beside it), "Pattern:" lines across topics, worked examples where the slides have numbers (r, (K − N)/K), the forms of nitrogen before the nitrogen cycle, a reason in about 45 self-test answers, 2–3 "you" scenario questions per chapter.
  - Final review fixes: hedges the slides use and the notes had dropped ("usually" own roots for epiphytes, "tends to" stay near K, "typically" shallow water for reefs, "may" turn out, "generally" for the biome order, "often" for landscape protection), contour and terrace farming "reduce" erosion (not "prevent"), one spelling of "birthrate".
  - Result at 11 pt: Ch 44 6 sheets (8 + 4 pages), Ch 45 7 (8 + 5), Ch 46 7 (9 + 4), Ch 47 6 (7 + 4). Unit 5 Printed Notes 33 pages, Index 18; guides reading copy 70 pages, printable 14 pages (7 sheets). Guide words per slide 76 / 67 / 74 / 68; self-tests 22 / 22 / 22 / 21. All build checks pass (2,890 index codes); independent check of 1,445 unit-index codes and 547 printable-guide codes: 0 problems. Deck checksums unchanged.

## Sources for how this plan is written (official OpenAI guidance only)
- OpenAI Codex best practices: a prompt with Goal / Context / Constraints / Done when; `AGENTS.md`; `PLANS.md`; verification. https://learn.chatgpt.com/guides/best-practices
- OpenAI, "Using GPT-6": autonomy and follow-through, when to ask, reasoning effort, testing. https://developers.openai.com/api/docs/guides/latest-model
