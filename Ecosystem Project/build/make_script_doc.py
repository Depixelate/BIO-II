"""Build Video Script.docx from script_final.py.  usage: python make_script_doc.py <out.docx>"""
import sys, os
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_final import SCRIPT, SKIP_IF_LONG, WPM

d = docx.Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Inches(0.9))
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(14)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 1.2
GRAY = RGBColor(0x6B, 0x6B, 0x6B)

def para(text="", size=14, bold=False, color=None, after=6, before=0):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    return p

def add(p, text, size=14, bold=False, color=None):
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
    if color is not None: r.font.color.rgb = color
    return r

p = para(after=4); add(p, "Video Script: Saving the River of Grass", 20, True)
total = sum(s for _, s, _ in SCRIPT)
words = sum(len(x.replace("[click]", "").split()) for _, _, ps in SCRIPT for x in ps)
p = para(after=2)
add(p, f"About {words:,} words: roughly {total / 60:.1f} minutes at {WPM} words a minute (the limit is 5 to 10). "
       "\"[click]\" means go to the next slide.", 12, color=GRAY)
p = para(after=2)
add(p, "Read it out loud two or three times before recording so it sounds like you talking. Changing words is fine. "
       "Sound interested: energy matters more than speed. Glance at the camera when a new slide comes up, and pause "
       "for a breath at each [click].", 12, color=GRAY)
skip = sum(len(t.split()) for _, t in SKIP_IF_LONG)
p = para(after=2) if SKIP_IF_LONG else None
if p: add(p, f"Running long? If a practice run, with its pauses, goes past about 9 and a half minutes, these sentences are the safest to drop "
       f"(about {skip} words, {round(skip * 60 / WPM)} seconds); the slides still show each point:", 12, color=GRAY)
for n, t in SKIP_IF_LONG:
    p = para(after=0)
    p.paragraph_format.left_indent = Inches(0.25)
    add(p, f"Slide {n}: ", 11, True, GRAY); add(p, t, 11, color=GRAY)
para(after=8)

for n, (title, secs, paras) in enumerate(SCRIPT, 1):
    p = para(after=3, before=10)
    add(p, f"Slide {n}: {title}", 15, True)
    add(p, f"   about {secs} seconds", 11, color=GRAY)
    p.paragraph_format.keep_with_next = True
    for t in paras:
        p = para(after=6)
        parts = t.split("[click]")
        for i, part in enumerate(parts):
            if part:
                add(p, part)
            if i < len(parts) - 1:
                add(p, "[click]", 12, True, GRAY)
d.core_properties.author = ""; d.core_properties.title = "Video Script"
d.save(sys.argv[1]); print("saved", sys.argv[1], words, "words", total, "s")
