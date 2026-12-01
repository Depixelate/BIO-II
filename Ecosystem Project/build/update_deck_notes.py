"""Rewrite only the speaker notes of an existing deck from script_final.py, keeping every on-screen edit.
usage: python update_deck_notes.py <in.pptx> <out.pptx>
Use this instead of a full rebuild when the deck has been edited in PowerPoint since the last build."""
import sys, os
from pptx import Presentation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_final import SCRIPT

prs = Presentation(sys.argv[1])
slides = list(prs.slides)
assert len(slides) == len(SCRIPT), (len(slides), len(SCRIPT))
for slide, (title, secs, paras) in zip(slides, SCRIPT):
    slide.notes_slide.notes_text_frame.text = f"About {secs} seconds.\n" + "\n".join(paras)
prs.save(sys.argv[2])
print("saved", sys.argv[2])
