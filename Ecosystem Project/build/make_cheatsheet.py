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
para([("Target: ", True), ("7-8 minutes (allowed 5-10). Explain it like you're talking to a friend; glance at the slide, "
       "don't read it. The speaker notes have extra detail; hit the main idea of each slide.", False)],
     after=4)
para([("The story in 3 sentences", True)], size=12, after=1)
para([("1) The Everglades is a slow, shallow \"River of Grass\" that flowed from Lake Okeechobee to Florida Bay, "
       "full of life from periphyton microbes to panthers. 2) People drained it with canals, polluted it with phosphorus and "
       "mercury, let in pythons, and now rising seas push salt water in. 3) My plan: get the water right, stop the invaders "
       "and reconnect habitat over 30+ years, with agency partners.", False)],
     after=5)

rows = [
    ("1", "Title", "Hi, name, my ecosystem, preview: what it is, what's hurting it, my plan", "0:10"),
    ("2", "At a glance", "Kissimmee, then Lake O, then sheet flow to Florida Bay; 1.5M acres; wet/dry seasons; wetland (46.3)", "0:30"),
    ("3", "Abiotic", "Water and hydroperiod; very low phosphorus; peat over limestone; salt gradient; fire and hurricanes are density-independent (44.4)", "0:30"),
    ("4", "Plants & animals", "Sawgrass, cypress, mangroves; alligator = keystone (gator holes); panther = K-strategist (44.5)", "0:35"),
    ("5", "Microbes etc.", "Periphyton = base of the food web; methanogens in peat; bacteria make methylmercury; fungi decompose and form lichens; trophic levels (45.3)", "0:35"),
    ("6", "Invasive species", "Python: pets, few predators, ~50 eggs, fast growth (44.3); 99% / 99% / 88% mammal drops; competes with panthers and gators", "0:35"),
    ("7", "Climate & temp.", "Sea +8 in, 1-4 ft by 2100 (45.4); salt 1+ km inland, peat collapses, mangroves move in; aquifer; 2015 seagrass die-off; storms", "0:35"),
    ("8", "Humans", "1,400+ mi of canals, over half lost (habitat loss = #1, 47.3); farm P brings cattails; factory mercury biomagnifies; roads kill panthers", "0:40"),
    ("9", "My plan", "3 goals: water, invaders, habitat; 3 principles: start fast, copy nature, sustainable development (47.4)", "0:25"),
    ("10", "Action 1: water", "Store (EAA Reservoir, 2029), clean (STAs, ~80% less P), flow (bridges, fill canals). Why: pushes back salt", "0:35"),
    ("11", "Action 2", "Python hunters, dogs, scout snakes, eDNA (23,000+ removed); pet amnesty; biocontrol (seeds down 90%); burns; crossings; panther as flagship", "0:40"),
    ("12", "Partners", "Army Corps, water district, NPS, FWC, USFWS, USGS/USDA, tribes, nonprofits: say WHY for each", "0:30"),
    ("13", "Will it last?", "Sustainable because it restores natural processes; pushback: $8B to $23B, farms, flood worries, pythons, sea level; community: water, jobs, tourism", "0:40"),
    ("14", "Timeline", "0-1, 1-5, 5-15, 15-30+ years; closing line, then \"Thank you\"", "0:35"),
    ("15", "References", "\"These are my sources\"", "0:05"),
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
para([("Total: about 7:40", True)], size=10.5, after=5, before=2).alignment = WD_ALIGN_PARAGRAPH.RIGHT

para([("Numbers worth remembering (rounded is fine)", True)], size=12, after=1)
para([("1.5 million acres · 2 seasons (wet May-Nov, dry Dec-Apr) · ~120-230 panthers left · ~50 python eggs per clutch · "
       "99% fewer raccoons and opossums, 88% fewer bobcats · sea +8 in since the 1880s, 1-4 ft more by 2100 · 1,400+ miles of "
       "canals, over half the Everglades lost · STAs cut phosphorus ~80% · 23,000+ pythons removed since 2000 · "
       "cost $8B (2000) to $23B · 30+ years", False)], after=5)

para([("Before you record", True)], size=12, after=1)
for item in ["Replace [Your Name] on slide 1, and check the real due date in Canvas.",
             "Practice twice with a timer, then record with the slideshow full-screen and the notes and this sheet closed.",
             "Upload BOTH the PowerPoint (it cites 8 sources on slide 15) and the video."]:
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(0)
    r = p.add_run(item); r.font.size = Pt(11)
d.core_properties.author = ""
d.core_properties.title = "Video Cheat Sheet"
d.save(out); print("saved")
