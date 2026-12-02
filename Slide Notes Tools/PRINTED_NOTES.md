# Printed exam notes: how to build them for any chapter

The exams allow printed notes but no pictures (professor, video call, Oct 2026). For each chapter we print two Word files that teach the material and make lookups fast. `AGENTS.md` has the short version; this file has the details. Ch 23 is the worked example.

## Files and tools
- `build_print_docx.py` builds the Word files; `build_print_notes.py` supplies the shared content functions and the legacy PDF builder.
- `print_notes_data.py` holds everything that isn't slide text, keyed by `(chapter, slide)`, except the glossary and term index, which are in `index_data.py`, and the quick guides, in `quick_guides.py`. Those three files hold Unit 2; each later unit has its own three files (`unit3_data.py`, `unit3_index.py`, `unit3_guides.py`; `unit5_...` for Unit 5), which they merge in. `select_unit()` sets `UNIT`, `CHAPTERS` and `FONT_SIZE`; the build picks the unit with `--unit N` (default: the latest unit).
- `guide_figures.py` cuts the quick guides' diagrams out of LibreOffice's rendering of a copy of each deck (the box around the slide's pictures, so labels drawn on top come along) or out of a textbook page.
- `fonts/HandwritingFinal.otf`: the user's handwriting font, used for everything in the whole-unit Printed Notes and Index files (`UNIT_FILE_FONT`). Install it on the Mac (double-click it, then Install) before building or printing; on Linux the script installs it for LibreOffice itself.
- Setup:
  - `python3 -m venv /tmp/printnotes-venv && /tmp/printnotes-venv/bin/pip install python-pptx pymupdf python-docx defusedxml`;
  - LibreOffice at `/Applications/LibreOffice.app` (install with `brew install --cask libreoffice`).
- Run: `cd "Slide Notes Tools" && PYTHONDONTWRITEBYTECODE=1 /tmp/printnotes-venv/bin/python build_print_docx.py --only NN`. It must end with `checks passed`; any problem is printed and the script exits with an error. The body font size is `FONT_SIZE` in `print_notes_data.py` (Unit 2: 11.5 pt); `--fit` finds the largest that fits the budget instead, and `--font PT` tries another size. For the final files run it without `--only`, which also writes the whole-unit files and both quick-guide files. Add `--unit 3` (etc.) for another unit; Unit 2 is `--unit 2`. `--guides` rebuilds only the two quick-guide files (the printable one takes its page codes from the unit's existing main notes).
- Headless LibreOffice must run with `SAL_USE_VCLPLUGIN=osx` (the script does this). Otherwise it can't see the Mac's fonts and silently substitutes its own.
- Off the Mac (a Linux cloud session): `apt-get install fonts-liberation-sans-narrow` and use `soffice` from the PATH (the script does both automatically). Liberation Sans Narrow has Arial Narrow's letter widths, so page counts are close to the Mac's, but another program (or LibreOffice version) can break a page a line or two later: that's why the budget keeps a page to spare, and why Word needs select all + F9 to update the stored page numbers.
- Slide text for review: `build_print_notes.py --only NN --dump file.txt` (the chapter must be in `CHAPTERS`).

## What goes in the two files
Every chapter's title is `Ch. NN: <chapter name>` (from `CHAPTER_NAMES`), for example `Ch. 24: Flowering Plants: Structure and Organization`; the index file's adds ` (index)`. The title is also each page's header label. No other title or repeated chapter heading.

**`Printed Exam Notes/Ch NN Printed Notes.docx` (main):**
1. **Title.** Only the unit's first chapter (`CHAPTERS[0]`, Ch 23 for Unit 2) then has the "how to use these notes in the exam" box (`HOW_TO` in `build_print_docx.py`): find the key term or clue → that chapter's Index file (contents, term index, glossary, clue index) → the slide → the look-alike table → rule out absolute words. It is printed once per unit, not in any other chapter.
2. **Every content slide in deck order,** headed by its code: chapter.section.slide (23.2.17 = chapter 23, section 2, slide 17). The index files print the same slide as chapter.page.slide (below). All text, in the slide's wording.
3. **Lookup tables:** comparison tables, look-alikes, sequences, n/2n/3n, uses (`TABLES`, `SEQUENCES`, `PLOIDY`, `USES`). Every row cites slides.

No quick guide and no contents in the main files.

**`Printed Exam Notes/Ch NN Index.docx`:**
1. **Contents** of the chapter, first thing after the title: the main notes' sections, slide groups (with their codes) and lookup tables, each with its page in the main notes, then this file's parts (clue index, glossary, term index) with their pages here.

**Slide codes in the index files are chapter.page.slide** (the user's choice, Oct 29): the page is the main-notes page with that slide's heading, so 23.2.17 on page 5 prints as 23.5.17. That covers the contents, clue index, glossary, term index and codes typed inside definitions. A run of slides on one page is 23.5.17–18; across pages, 23.5.17–23.6.18. The data files keep chapter and slide numbers (and typed codes as chapter.section.slide); `Builder.page_codes` converts every code in an index file as it's written.
2. **Clue index** (`CLUES` in `print_notes_data.py`): a scenario's clue → answer + slide.
3. **Glossary: key terms** (`GLOSSARY` in `index_data.py`): the terms needed to understand the chapter and to answer its exam questions. That means the key terms (look-alikes as "A / B" pairs), plus the few words the slides use without explaining that are needed to follow them. Not a list of everything the slides don't define. Each entry: `Term: short plain definition` + the slide code where it's defined or explained. A definition only the textbook gives ends with "(textbook)". Sources: the study guide's key-term tables (§9), the quick guides' wording, past exam questions.
4. **Term index** (`TERM_INDEX` in `index_data.py`), alphabetical. Each term lists its **main place**, then **2–3 other places**, each with a **very short keyword** (1–4 words, usually 1–2) saying what the term is about there, e.g. `Rhizoids 23.2.17 (def.), 23.2.22 (mosses), 23.4.52 (fern prothallus)`.
   - The main place comes first: where the term is defined or explained, marked `(def.)`; if no slide defines it, its main use with a keyword.
   - The other places are the ones that matter for the exam, spread out. None is within 2 slides of a place already listed, because you see those anyway while you're there: for rhizoids, 23.1.15 and 23.2.18 are left out. Prefer the farthest, unless a nearer one is more important.
   - List a 3rd extra place only if it is still worth asking about. Fewer places when the term has no such places.
   - Organisms get a short note saying what they are, e.g. `Marchantia (liverwort)`.
   - Cover every chapter alike: its key terms, every glossary term that appears on a slide (the build fails otherwise), and every named organism or example on the slides (cocklebur, celery, Jatropha...), so a question that names one can be looked up.
   - The builder writes the cross-references: each other term in an entry's name gets a `see` line (`Petiole see Blade, petiole`; text in parentheses doesn't count, so name an entry "Pollination, self-pollination, cross-pollination", not "Pollination (self, cross)"). A glossary term that is on no slide gets `see Glossary`.

**Whole-unit files** (written by every full build, i.e. without `--only`): `Unit N Printed Notes.docx` and `Unit N Index.docx`, all chapters in one file each, for printing in one go. Each chapter starts on a new right-hand page (an odd-page section break), so after double-sided printing the chapters come apart.

**One continuous page numbering per unit** (the user's choice, Oct 29). The main notes run from page 1 (the first page of the first chapter) to N (the last page of the last chapter); the index files have their own 1 to M the same way. The chapter files only serve the unit files: each is an exact slice of its unit file, with the same font, page breaks and page numbers (`Ch 24 Printed Notes.docx` starts at page 13 if that's where Ch 24 starts in `Unit 2 Printed Notes.docx`). So the build lays out the unit files first, then gives each chapter file its first page number (`first_page`). Every chapter's first section is a right-hand-page section and its first page has no running header, in every file. LibreOffice lays out such pages alike, so the slices match (a document's first page otherwise starts 4 pt lower), and Word and LibreOffice agree on them. Also the quick guides, which are only in these two files (Unit 3 on; Unit 2 has just the first, without diagrams): `Unit N Quick Guides.docx`, every chapter's guide at 11 pt for reading, one column with the diagrams (each with a caption and its source, `slide 28.1.12` or `textbook p. 510`); and `Unit N Quick Guides (print).docx`, the same text without pictures, in the unit files' font and size, two columns, every slide code as chapter.page.slide in the unit's main notes, section headings with their main-notes pages, and a "Diagram: ... See 28.2.12." line where the reading copy has a slide diagram. Superseded outputs go in `Printed Exam Notes/Old/`.

**Quick guides** (`QUICK_GUIDE` in `quick_guides.py`), written for someone who has never seen the material, so they aren't lost on an exam question. Their length follows from a deep review of the chapter, not a target: explain every high-priority concept (definitions, processes, comparisons, "which structure or group" facts) and how the pieces connect; one line per item for organism-by-organism lists; leave numbers, extra examples, uses and textbook-only extras to the tables. Same depth for every chapter. Plain text, no border box. From Unit 3 on they are fuller (the user's request, Nov 4): enough context and "why" for a reader who hasn't seen the chapter, and the diagrams the concepts need, as items `{"fig": (chapter, slide), "caption": ...}` or `{"book": page, "clip": (x0, y0, x1, y1), "caption": ...}` (a textbook figure, crop box in PDF points) right after the text they illustrate; each caption says what to see. `guide_figures.py` renders each at 200 dpi and stores a photo as a JPEG when that is less than half the PNG's size (line art stays PNG); with PNG photos Unit 5's 79 diagrams made a 130 MB file, which GitHub refuses (over 100 MB), and JPEG brought it to about 21 MB. Writing rules:
- short sentences in plain words; explain every term where it first appears (a few words in parentheses is enough);
- say what each organism is: living or extinct, and which group (Cooksonia: extinct early vascular plant, not a lycophyte);
- no repetition (the intro doesn't repeat the first section; a later chapter doesn't re-explain an earlier one);
- never make a slide's claim stronger, and no absolute words ("only", "all", "always", "every") unless the slide uses them;
- when a slide is wrong, give the correct version in a few words (the full note is on the slide).

Parts:
- big picture;
- one part per section in order: key ideas in plain words with examples and slide codes, how the pieces connect, look-alike traps;
- a "look up, don't memorize" list.

### Writing the quick guides (Unit 3 on: make them as easy to learn from as possible)
The user asked (Nov 4) for guides "as pedagogical and easily understandable as possible", based on research into how to write material that's easy to learn from. These rules come from that research. Apply them to every chapter alike.
- **Big idea first.** The chapter intro says what the chapter is about and gives a map (usually the family tree). Each section opens with a `{"big": ...}` item: one or two sentences on what the section shows and why it matters.
  - Why: introductory material that links new ideas to what the reader knows ("advance organizers", Ausubel), and headings and previews that signal the structure (Lorch's text-signaling research), help readers remember the topics.
- **Concept first, term second.** Describe the thing in plain words, then name it in bold: "A body with a definite right and left half has **bilateral symmetry**". Bold (`**term**`) marks each key term only where it is defined.
  - Why: biology students given a concepts-first, jargon-second reading explained the ideas better (McDonnell, Barker & Wieman 2016, *Biochemistry and Molecular Biology Education* 44:12–19). Bold terms are a signaling cue.
- **Word roots.** Give a term's Greek or Latin parts when they make it memorable, preferably the textbook's own glosses: protostome = "first mouth", echinoderm = "spiny skin", arthropod = "jointed foot".
- **Concrete examples.** Pair every abstract idea with an organism or a case: radial symmetry with a jellyfish, mosaic evolution with the australopiths.
  - Why: linking abstract and concrete is a recommendation of the IES practice guide *Organizing Instruction and Study to Improve Student Learning* (Pashler et al. 2007), and concrete examples are one of the Learning Scientists' six strategies.
- **The why and how.** Say what a feature is for, or why it happened: why arthropods molt, why the amniotic egg matters.
  - Why: elaboration with "why" questions has moderate support (Dunlosky et al. 2013). The guide gives the answer, because novices can produce wrong explanations of their own.
- **Analogies, sparingly, with their limit stated.** Use one only where it fits, and say where it breaks: a hydrostatic skeleton is like a water balloon, but septa divide it.
  - Why: Glynn's Teaching-With-Analogies model warns that analogies stretched too far create misconceptions.
- **Look-alikes side by side.** Each section's "Traps" puts the easily confused terms next to each other with the one difference.
  - Why: comparing cases helps learners tell concepts apart (Alfieri, Nokes-Malach & Schunn 2013 meta-analysis).
- **Misconceptions refuted.** Where a common wrong idea exists, state it, say it is wrong, and give the correct version: "Myth: humans evolved from chimpanzees. Fact: ...".
  - Why: refutation texts beat plain explanations in meta-analyses (e.g. g = 0.41, *Educational Psychology Review* 2021). Use them only for real misconceptions or for slide errors, never invented ones.
- **Plain language.** Short sentences, active voice, everyday words, one idea per bullet, with long bullets split (federal plain-language guidelines; Mayer's segmenting principle).
- **Diagrams next to the text they explain**, with captions that tell the reader what to look at ("follow the water", "count the cutting planes"). Cut decorative pictures and wording that only repeats the picture.
  - Why: Mayer's contiguity, signaling and coherence principles, and the split-attention and redundancy effects in cognitive load theory (Sweller).
- **Check yourself.** End each section with a `{"check": [(question, answer), ...]}` item: 2–4 short questions, with answers and slide codes. These print in the reading copy only, so the exam copy stays lean.
  - Why: practice testing with feedback is one of the two most effective study techniques (Dunlosky et al. 2013).
- **Spell out the links (Dec 2 research).** Say how ideas connect, with "because", "so", "which means", and repeat the noun rather than "it" or "this". Write a causal claim as a full sentence, not a fragment that leaves the reader to guess the relation.
  - Why: readers who know little about a topic understand and recall a text better when its links are explicit (McNamara, Kintsch, Songer & Kintsch 1996, *Cognition and Instruction* 14:1–43; the effect reverses for experts, but the guides are for newcomers).
- **Processes as chains.** Write a process as an arrow chain or numbered steps, one link per step: "nutrient runoff → algal bloom → the algae die → decomposers use up the oxygen → fish die". Put the chain after the prose explanation, as a `Chain:` line.
  - Why: statements on a cause-and-effect chain are the ones readers recall (causal-chain research, e.g. Fletcher & Bloom 1988), and displays that make the causal steps visible improved recall of the steps and transfer.
- **Parts before the process.** Before a cycle or process, name and describe its parts: the forms of nitrogen before the nitrogen cycle, the lake's layers before overturn.
  - Why: Mayer's pre-training principle (names and characteristics of the key parts first): better transfer in 5 of 5 tests, median d = 0.85.
- **Worked examples for numbers and formulas.** Show one calculation step by step with the textbook's own numbers (r = (30 − 10) / 1,000 = 2%; what (K − N)/K does when N is small and when N = K; the 10% rule).
  - Why: studying worked examples helps novices more than working problems unaided (the worked-example effect; Sweller; Kalyuga 2007 on the expertise reversal).
- **Patterns across topics.** Where several items follow one rule, state it once as a `Pattern:` line (temperature sets the biome band, rainfall decides forest, grassland or desert). The lookup tables hold the full comparisons.
  - Why: Kiewra's matrix research found that what learners gain most from organized comparisons is the relations across topics (his "global relations").
- **Talk to the reader, a little.** Use "you" in tips and in some self-test questions ("You find ... Which ...?"). Don't overdo it.
  - Why: conversational style improved retention (d = 0.30) and transfer (d = 0.54) in a meta-analysis of 3,312 students, most for beginners and short materials (Ginns, Martin & Marsh 2013, *Educational Psychology Review* 25:445–472).
- **Explain the answers.** Each "Check yourself" answer gives the term plus the reason in a few words ("Type III: most die very young").
  - Why: feedback that explains beat feedback that only gives the correct answer (0.49 vs 0.32; Van der Kleij, Feskens & Eggen 2015, *Review of Educational Research* 85:475–511).
- **Refutations say why the wrong idea is wrong**, not only that it is: refutation texts had a consistent advantage over plain explanations (Schroeder & Kucera 2021, g = 0.41; Danielson et al. 2024, *Educational Psychologist* 60:23–47).
- **Same word for the same thing.** Don't switch between synonyms for one concept (birthrate, birth rate, natality); avoid hidden verbs ("the production of" → "makes") and noun strings (plain-language guidelines).
- **Signals help newcomers most.** Bold terms, `Big idea` lines, chains and patterns are signals; their benefit is largest for readers with little prior knowledge (Richter, Scheiter & Eitel 2016, r = .17; Alpizar, Adesope & Wong 2020, d = .38).
- Research note: the primary pages for these sources couldn't be opened from the cloud session (its network policy blocks the publishers' sites), so the Dec 2 additions rest on search summaries of them.
- **Accuracy still comes first.** Every added root, "why", analogy or myth must trace to the slides or the textbook, cited like any other fact (textbook page where it isn't on a slide). Don't add absolute words, and don't make a slide's claim stronger.

## Rules
- **Page budget:** at most 10 double-sided sheets per chapter (`SHEETS_PER_CHAPTER`), counting the main and index files as printed separately: each rounds up to whole sheets (15 + 5 pages = 8 + 3 = 11 sheets). `--fit` also keeps a page to spare in the main file.
- **Font:** one body size for all chapter and unit files (`FONT_SIZE`; Unit 2: 11.5 pt and Unit 5: 11 pt, the user's choices; Unit 3: 13 pt, the `--fit` result), in whole or half points, since Word stores sizes in half points. Headings and the page header are fixed steps above or below it (`SIZE_STEP` in `build_print_docx.py`). The quick-guides reading copy is 11 pt (`GUIDES_FONT`); the printable copy uses `FONT_SIZE` and the unit font.
- **Typeface:** every chapter and unit file (main notes and index) uses `UNIT_FILE_FONT` (the user's Handwriting Final) for every bit of text; the chapter files must, to be slices of the unit files. Only the quick-guides copy uses `FONT_NAME` (Arial Narrow). The build checks the sheet budget per chapter in the unit files too. It has no bold or italic face, so Word and LibreOffice draw bold and italic by thickening and slanting it.
- **Missing characters:** every build lists, as warnings, any character a file prints that its font has no glyph for, with an example of where (it would print in some other font). With the handwriting font, ask the user for an updated font rather than changing the text.
- **Layout:**
  - two columns everywhere; wide tables are printed as one small table per group;
  - a column line; borders on all table cells; no other boxes (only the how-to box, once per unit);
  - no pictures (the guides' reading copy is the one exception), no shaded fills;
  - bold only for slide codes, titles and table headings.
- **Page numbers:** the index files' contents pages and slide codes are fixed numbers taken from LibreOffice's layout of the unit main notes. A check reads every one of them back from each index file and confirms, in the main notes' PDF, that the slide's heading (or the lookup table) is on that page; another confirms each chapter file is page for page its slice of the unit file. The index's own parts are PAGEREF fields to bookmarks: LibreOffice updates them itself; Word does on select all + F9. The stored values come from LibreOffice's PDF, which must keep inserted blank pages (`IsSkipEmptyPages` false); the layout check compares every printed page number with the real page.
- **One font setting:** the Normal style. Change `FONT_NAME`/`FONT_FILE` in `build_print_notes.py` for the typeface and `FONT_SIZE` for the size (see `Change the printed-notes font.md`).
- **Figures** (no pictures allowed):
  - print the deck's full text alternative;
  - if there's none, the short alt text plus the textbook caption when it adds something (`CAPTIONS`);
  - when neither explains a process diagram well enough, the textbook's description (`PROCESS`).
  - Text alternatives not hyperlinked to their slide: match them in `TEXT_ALT_MATCH` (a value of `None` unlinks a mislabeled one; 26.3.41's describes Mimosa and is printed with 26.2.35).
  - Typos inside a text alternative: `FIG_FIX` (e.g. "drape" → "drupe"); it works line by line on the text alternative, so a fix can't span two of its lines. Filler lines ("the data ... are as follows") can be fixed to nothing, with a `FIG_SKIP` entry saying why.
  - A description too garbled to fix: `FIG_TEXT` replaces it with the textbook figure's, printed as "Fig (textbook version)" (29.1.8, 29.5.34, 29.6.43); list it with the slide errors.
  - Printed as bullet points (`fig_points` in `build_print_notes.py`, the user's choice, Nov 4): one per sentence, panel label ("a)", "B.") or step number; `FIG_SPLIT` adds split points inside long sentences (e.g. each species on the 30.2.21 timeline). Check the printed points for run-ons and for splits in the wrong place.
  - Life-cycle figures built up over several slides (`CYCLES`/`FRAMES`): the full description once on the last frame, one line on each earlier frame, plus anything an earlier frame says that the last doesn't (`FRAME_EXTRA`).
- **Slide errors and open questions:** the textbook wins, including on points that might be worth asking the professor about (the user's decision). Exception: where the textbook contradicts itself, follow the slide (24.3.30, monocot roots). Print the correct version on the slide, marked "Textbook:" (`CORRECTIONS`; this includes garbled or wrong figure descriptions, e.g. 27.1.13), and list it in the study guide's slide-errors section. Scanned-table typos are restored from the textbook (`TYPO_FIX`).
- **Slide text the reader can't get whole:** text in equation boxes and in `mc:AlternateContent` text boxes is read automatically; text split around pictures of symbols (MathType objects such as "H+") is rebuilt in `SLIDE_TEXT`, keeping every original fragment. Photo credits and labels like "Figure 25B" are dropped (`JUNK` in build_print_notes.py).
- **Sources:** every fact traces to a slide (or its text alternative) or the textbook (`Official Textbook/`, PDF page = book page + 19). The textbook wins over a slide. Never use Ch 20–22. `Unit 2 Study Guide.md` §2/§8/§9/§11 is already-checked source material for the guides and tables; `Unit 3 Study Guide.md` and `Unit 5 Study Guide.md` hold those units' slide-errors lists.

## Workflow for a new chapter
1. Add the chapter to `CHAPTERS` (a new unit: new `unitN_data.py`, `unitN_index.py`, `unitN_guides.py`, merged in at the end of the Unit 2 files like Unit 3's; add the decks to `DECKS` in `build_slide_notes.py`) and dump its slides.
2. Fill the data: `QUICK_GUIDE`, `CAPTIONS`, `PROCESS`, `CORRECTIONS`, `TEXT_ALT_MATCH`, `TA_SKIP`, `CYCLES`/`FRAMES`, `FIG_SKIP`, `TYPO_FIX`, `FIG_FIX`, `SLIDE_TEXT`, `TABLES`, `SEQUENCES`, `PLOIDY`, `USES`, `CLUES` in `print_notes_data.py` (Ch 24–27 each have one block at the end; copy that layout), and `GLOSSARY` and `TERM_INDEX` in `index_data.py` (its docstring has the format and rules). For the term index, list every slide that mentions each term (the term's regex over the printed slide text), then pick the places by hand by the rules above. Glossary definitions: the textbook's glossary is at PDF pages 921–946.
3. Build, then verify (below), fix, rebuild.

## Verification (before telling the user it's done)
Do every step for every chapter at the same depth, working from the text actually printed in the packets (not an older dump).
- The script's checks pass (it exits with an error otherwise):
  - all slide text, figure text and corrections are present, and no quick-guide text is in the main files;
  - glossary and term index follow the rules: every place is a printed slide that mentions the term, main place first, at most 3 others, none within 2 slides of another, keywords of at most 4 words, `(def.)` only on the main place, no absolute words that the slide doesn't use, glossary slides mention their term (unless marked textbook);
  - every cited slide exists and mentions a key word of what it's cited for (a sanity check only: it can't judge meaning);
  - LibreOffice's layout: sheet budget met (chapter files and, per chapter, the whole-unit files); every index code and contents page right; each chapter file the exact slice of its unit file, printing the unit page numbers; page fields and headers correct; no pictures (except the guides' reading copy); every bit of text in the file's font; every slide code in the printable guides has a main-notes page;
  - no missing-character warnings.
- Slides vs textbook: compare every slide bullet with the textbook text (a fuzzy match flags the ones to read), and read every figure description for garbled or wrong statements; each disagreement gets a correction (or, if the textbook contradicts itself, follows the slide).
- Word-format validation passes: the docx skill's `validate.py`, at `~/.claude/skills/synced/*/docx/scripts/office/validate.py`. If it's missing, at least confirm LibreOffice converts the file.
- Convert to PDF with headless LibreOffice and look at every page.
- Read the printed term index entry by entry against the slide text: is the main place the definition, are the other places the important ones, is each keyword right and as short as it can be? Watch for regex false matches (e.g. "ground pines" under Pines, "nonflagellated" under Flagellated sperm, "prothallus" under Thallus).
- Check quick-guide statements and glossary definitions against the slides and textbook, and that the glossary has every key term of the chapter (study guide §9) and nothing minor.
- Read the printed figure descriptions as bullet points: each point short and easy to parse, no run-on point that should be split (`FIG_SPLIT`), no filler, no garbled wording left.
- Look at every diagram in the guides' reading copy: the crop holds the whole figure with its labels, it sits after the text it illustrates, and its caption matches what it shows. In the printable copy, spot-check that the page codes land on the right slides.
- Read the rendered quick guides start to finish as someone new to the chapter: every term explained where it first appears, every organism placed in its group, no repetition, no absolute words the slide doesn't use, nothing important missing (compare with the study guide's key terms and learning objectives).
- Equal quality across the unit's chapters (the user's standing request): compare the chapters side by side. Measure guide words per slide, diagrams, glossary terms, term-index entries and clues per slide, and check each guide against its slides for missing points. Bring a thinner chapter up to the others; the Unit 3 review (PLANS.md, Nov 4) found Ch 29 and Ch 30 behind Ch 28 and fixed them.
- Then one last deep review of everything, the latest changes especially, as if the user had asked for it; fix what it finds, rebuild and re-verify before reporting.
- `shasum` of the decks, `Speaker Notes/` and `Textbook Links/` is unchanged.
- **Tell the user the print steps:** LibreOffice (or Word), US Letter (the Mac's printer queue defaults to A4), 100%; odd pages, stack back in, even pages. Install the handwriting font first. The index files' page numbers and codes match LibreOffice's layout of the main notes; Word can break a page a line or two differently, so if printing the main notes from Word, check a few index codes against the pages (Word's select all + F9 updates only the index's own page fields). If they make a PDF from LibreOffice, "Export automatically inserted blank pages" must stay on, or the page numbers shift and chapters stop starting on right-hand pages.
- LibreOffice drops the running header on the first page after a right-hand-page break. That's why every chapter's first page (its title) has no header in every file, which Word then does the same way.
