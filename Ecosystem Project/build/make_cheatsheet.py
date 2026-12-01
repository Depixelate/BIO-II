import sys
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

out = sys.argv[1]
d = docx.Document()
sec = d.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Inches(0.75))
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(2)

def para(runs, size=11, after=2, before=0):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    for t, b in runs:
        r = p.add_run(t); r.bold = b; r.font.size = Pt(size)
    return p

h = para([("Video Cheat Sheet: Saving the River of Grass", True)], size=16, after=2)
para([("Aim for about 8 minutes (you're allowed 5 to 10). Explain it like you're talking to a friend and glance at the "
       "slides instead of reading them. Click straight past slides 2, 9 and 14. The full word-for-word script is in "
       "Video Script.docx; this page is the outline.", False)], after=4)
para([("The story in 3 sentences", True)], size=12, after=1)
para([("1) The Everglades is a shallow, slow \"River of Grass\" running from Lake Okeechobee to Florida Bay. 2) Canals, "
       "phosphorus, mercury, pythons and rising seas are damaging it. 3) My plan: get the water right, stop the invaders and "
       "reconnect habitat over 30 years.", False)], after=5)

rows = [
    ("1", "Title", "Hook: looks like a swamp, really a river; a pet snake nearly wiped out the raccoons; then the plan of the talk", "0:12"),
    ("3", "Where it is", "Lake Okeechobee is the source; the River of Grass is the slow sheet of water; it ends at Florida Bay", "0:30"),
    ("4", "Inside", "Sawgrass marsh, cypress, tree islands, mangroves (46.3); warm all year; park is 1.5M acres", "0:20"),
    ("5", "Abiotic", "Water depth and flooding time; peat over limestone; low phosphorus; fire and hurricanes are density-independent (44.4)", "0:30"),
    ("6", "Plants, animals", "Sawgrass is a sedge; alligator is keystone (gator holes, 47.4); panther is a K-strategist, 120 to 230 in 2017 (44.5)", "0:35"),
    ("7", "Microbes etc.", "Periphyton (cyanobacteria and diatoms) is the food base; bacteria make mercury more toxic; methanogens; fungi decompose", "0:25"),
    ("8", "Who eats whom", "Producers, primary and secondary consumers, top predators; only about 10% passes on (45.3)", "0:18"),
    ("10", "Pythons", "Likely released pets; few predators, about 50 eggs, eats anything, so fast growth (44.3); melaleuca too", "0:28"),
    ("11", "Python numbers", "99% fewer raccoons and opossums, 88% fewer bobcats since the late 1990s", "0:18"),
    ("12", "Salt water", "Sea up 8 in, 1 to 4 ft more by 2100 (45.4); salt 1+ km inland, peat collapses, mangroves move in; drinking water", "0:30"),
    ("13", "Humans", "1,400+ miles of canals, over half gone (47.3); fertilizer brings cattails (45.3); mercury biomagnifies (46.3)", "0:40"),
    ("15", "Three goals", "Water, invaders, habitat; start fast, copy nature, sustainable development (47.4)", "0:22"),
    ("16", "Goal 1", "Store (reservoir, 2029), clean (built marshes, about 80% less phosphorus), flow (bridges, fill canals)", "0:30"),
    ("17", "Goals 2 and 3", "Hunters, dogs, scout snakes, eDNA (23,000+); pet amnesty; insects (90%); burns; crossings; less fertilizer", "0:35"),
    ("18", "Partners", "Say who and why for each one", "0:25"),
    ("19", "Will it last?", "The wetland does the work once water flows; pushback: $8B to $23B, farms, flooding; payoff: water, jobs, tourism", "0:30"),
    ("20", "Timeline", "Year 1, burns and insects, 2029 reservoir, crossings by year 10, canals; recap the three goals; thanks", "0:28"),
    ("21", "References", "\"These are the sources I used\"", "0:04"),
]
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from script_final import SCRIPT
rows = [(n, sl, say, "0:%02d" % SCRIPT[int(n) - 1][1]) for n, sl, say, _ in rows]
TOTAL = sum(x[1] for x in SCRIPT)
t = d.add_table(rows=1, cols=4); t.style = "Table Grid"
widths = [Inches(0.35), Inches(1.25), Inches(4.85), Inches(0.55)]
hdr = ["#", "Slide", "Say this (in your own words)", "Time"]
for i, c in enumerate(t.rows[0].cells):
    c.width = widths[i]; c.text = ""
    r = c.paragraphs[0].add_run(hdr[i]); r.bold = True; r.font.size = Pt(10.5)
for row in rows:
    cells = t.add_row().cells
    for i, val in enumerate(row):
        cells[i].width = widths[i]; cells[i].text = ""
        r = cells[i].paragraphs[0].add_run(val); r.font.size = Pt(10.5); r.bold = (i == 1)
        cells[i].paragraphs[0].paragraph_format.space_after = Pt(0)
t.autofit = False
for i, col in enumerate(t.columns):
    col.width = widths[i]
para([("Total: about %d minutes" % round(TOTAL / 60), True)], size=10.5, after=5, before=2).alignment = WD_ALIGN_PARAGRAPH.RIGHT

para([("Before you record", True)], size=12, after=1)
for item in ["Replace [Your Name] on slide 1, and check the real due date in Canvas.",
             "Practice the script aloud a few times, record with the slideshow full-screen, then upload the PowerPoint and the video."]:
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(0)
    r = p.add_run(item); r.font.size = Pt(11)
d.core_properties.author = ""
d.core_properties.title = "Video Cheat Sheet"
d.save(out); print("saved")
