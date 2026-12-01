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
para([("Target: ", True), ("7 to 8 minutes (allowed 5 to 10). Explain it like you're talking to a friend and glance at the "
       "slides instead of reading them. Click straight past slides 2, 8, 13 and 21. The speaker notes have extra detail; "
       "this sheet is the outline, and every number you need is in the table.", False)], after=4)
para([("The story in 3 sentences", True)], size=12, after=1)
para([("1) The Everglades is a shallow, slow-moving \"River of Grass\" that once flowed from Lake Okeechobee to Florida "
       "Bay, and it's full of life, from microbes in the periphyton to panthers. 2) People drained it with canals and polluted "
       "it with phosphorus and mercury, pythons got loose, and now rising seas push salt water in. 3) My plan is to get the "
       "water right, stop the invaders and reconnect habitat over 30+ years, working with the agencies that run it.", False)],
     after=5)

rows = [
    ("1", "Title", "Hi, your name, the Everglades; what it is, what's hurting it, my plan", "0:10"),
    ("3", "River of grass", "Lake O spread south as a slow sheet; 1.5M acres; wet May to Nov, dry Dec to Apr; wetland types (46.3)", "0:30"),
    ("4", "Abiotic", "Water depth and flooding time; very little phosphorus; peat over limestone; fresh to salty; fire and hurricanes are density-independent (44.4)", "0:30"),
    ("5", "Plants, animals", "Sawgrass is a sedge; alligator is keystone (gator holes, 47.4); panther is a K-strategist, 120 to 230 left in 2017 (44.5)", "0:30"),
    ("6", "Microbes etc.", "Periphyton (cyanobacteria and diatoms) feeds everything; sulfate bacteria make methylmercury; methanogens in peat; fungi decompose", "0:30"),
    ("7", "Who eats whom", "Energy moves up the trophic levels and only about 10% passes on (45.3)", "0:20"),
    ("9", "Pythons", "Likely released pets; few predators, about 50 eggs, eats anything, so fast growth (44.3); invasive plants too", "0:30"),
    ("10", "Python numbers", "99% fewer raccoons and opossums, 88% fewer bobcats since 1997; they compete with panthers and gators", "0:20"),
    ("11", "Salt water", "Sea up 8 in, 1 to 4 ft more by 2100 (45.4); salt 1+ km inland, peat collapses, mangroves move in; aquifer; 2015 die-off", "0:35"),
    ("12", "Humans", "1,400+ miles of canals, over half gone (47.3); farm phosphorus brings cattails (45.3); factory mercury biomagnifies (46.3); roads", "0:40"),
    ("14", "Three goals", "Water, invaders, habitat; textbook principles: start fast, copy nature, sustainable development (47.4)", "0:25"),
    ("15", "Goal 1", "Store (EAA Reservoir, 2029), clean (treatment marshes, about 80% less phosphorus), flow (bridges, fill canals)", "0:35"),
    ("16", "Goals 2 and 3", "Hunters, dogs, scout snakes, eDNA (23,000+ removed); pet amnesty; insects cut melaleuca seeds 90%; burns; crossings", "0:40"),
    ("17", "Partners", "Say who and why for each one", "0:30"),
    ("18", "Will it last?", "The wetland does the work once water flows (47.4); pushback: $8B to $23B, farms, flooding; payoff: water, jobs, tourism", "0:35"),
    ("19", "Timeline", "Year 1, years 1 to 3, 2029, 5 to 10, 10 to 15, 15 to 30+; then \"Thank you\"", "0:30"),
    ("20", "References", "\"These are my sources\"", "0:05"),
]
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
para([("Total: about 8 minutes", True)], size=10.5, after=5, before=2).alignment = WD_ALIGN_PARAGRAPH.RIGHT

para([("Before you record", True)], size=12, after=1)
for item in ["Replace [Your Name] on slide 1, and check the real due date in Canvas.",
             "Practice twice with a timer, then record with the slideshow full-screen and the notes and this sheet closed.",
             "Upload both the PowerPoint (it cites 8 sources on slide 20) and the video."]:
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(0)
    r = p.add_run(item); r.font.size = Pt(11)
d.core_properties.author = ""
d.core_properties.title = "Video Cheat Sheet"
d.save(out); print("saved")
