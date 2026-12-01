# Writing the video script

How `script_final.py` is written (Nov 30, 2026). Keep updating these rules when a better way turns up.

## For the ear
Listeners can't reread, so the script follows broadcast and public-speaking guidance (KU journalism "Writing for the ear"; NPR Training, "Would you say it that way?").
- One idea per sentence, in subject-verb-object order. If a sentence can't be said in one breath, split it.
- No parentheses or dashes. Lists of more than about four items become separate sentences or groups (e.g. the partner agencies).
- Describe the idea in plain words, then name it: "They hit a population no matter how crowded it is" next to "density-independent".
- Plan some repetition: the roadmap on slide 1, a one-line signpost at each section divider, callbacks ("Remember this flow, because people changed it", "the bacteria from earlier"), and the three-goal recap at the end.

## Talk to one person, with energy
- Use "I" and "you", and give opinions ("I think so", "to me it's worth 30 years"). This is Mayer's personalization principle: conversational wording beat formal wording in 11 of 11 tests, median d ≈ 1.1 (*Multimedia Learning*, ch. "Personalization, voice and image principles").
- Guo, Kim & Rubin (2014, 6.9 million edX video sessions): enthusiastic speakers who talk fairly fast kept viewers watching longer, and engagement fell off after about 6 minutes. So keep it tight, with no padding. Energy matters more than speed.

## Tell it as a story
- Dahlstrom (2014, *PNAS*): stories are easier for non-experts to follow, and more engaging, than lists of facts.
- Olson's ABT ("And, But, Therefore") is the spine: the river AND the life it feeds, BUT people drained it and let invaders in, THEREFORE the three-goal plan. Each damage slide gives a cause, then its effect.
- The opening is one line of thought (my request, Nov 30). Every sentence follows from the one before: the misconception ("looks like a swamp, but it's really a river"), then what's happening to that river, then what the talk covers. Don't add a teaser fact that doesn't follow, like the old raccoon line.
- Raise the common misconception first. Muller's research behind Veritasium found that videos that only present the correct explanation taught less than videos that address what viewers wrongly believe.
- Hook within the first 15 seconds or so, and skip throat-clearing like "In this video we'll dive into". The hook has to match what the talk delivers (practitioner guidance on explainer videos).
- Close by returning to the opening image: the River of Grass flowing south again.

## Make people curious
- Ask a real question before the answer ("How do you find a camouflaged snake in a huge swamp?"). This is Loewenstein's information-gap theory, and Willingham's advice to spend time on the question.

## Numbers
- Give a big number a familiar comparison where one is true and checked (Barrio, Goldstein & Hofman 2016, "perspective sentences"): 99% fewer raccoons seen becomes "for every hundred raccoons people used to see, they now see about one", 1 km becomes "about ten football fields", and 1.5 million acres is "bigger than Rhode Island". Round everything else.

## Slides and script as a pair (AGENTS.md)
- Explain every term each slide shows, in the order the slide shows it. Keep the course terms (keystone, K-strategist, density-independent, biomagnification, sustainable development as the textbook defines it, biological control, flagship species) and say the rubric's words (abiotic, invasive species, protists, fungi).
- Don't add a claim the slide or a checked source doesn't support. Don't add absolute words.

## Length
- Clarity comes before the 5 to 10 minute limit (my choice, Nov 30). Keep every explanation a first-time listener needs, and cut only words that don't help understanding (Mayer's coherence principle: extra material hurts learning).
- The current script is about 2,080 words, roughly 13 minutes at 155 wpm. Seconds per slide come from the word count at 155 wpm (`WPM` in `script_final.py`). `say -r 155` actually speaks faster than 155 wpm, so don't time with it.
- `SKIP_IF_LONG` lists the sentences marked [SKIP: ...] in the Apple Note (my request, Nov 30). Dropping all of them brings the script to about 10 minutes, and every slide still makes sense without them.

## Humanizer (`~/.claude/skills/humanizer`)
- Avoid not-X-but-Y (except "looks like a swamp, but it's really a river", which corrects a real belief), one-line closers, forced triads (the three goals are real), stock AI words, and decorative bold.

## Delivering and rebuilding
- Give the final script as an Apple Note, so it can be read on an iPhone (my choice, Nov 30). Don't update the PowerPoint for script changes unless asked.
- If the deck was edited in PowerPoint after the last build, use `update_deck_notes.py <deck> <out>`, which rewrites only the notes, instead of a full template rebuild.
- Rebuild `Video Script.docx` (`make_script_doc.py`) and `Video Cheat Sheet.docx` (`make_cheatsheet.py`, whose "say this" rows are written by hand) only when asked.
