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
para([("Aim for about %d minutes (you're allowed 5 to 10). " % round(sum(x[1] for x in __import__("script_final").SCRIPT) / 60) + "Explain it like you're talking to a friend and glance at the "
       "slides instead of reading them. Slides 2, 9 and 15 get one quick line each. The full word-for-word script is in "
       "Video Script.docx; this page is the outline.", False)], after=4)
para([("The story in 3 sentences", True)], size=12, after=1)
para([("1) The Everglades is a shallow, slow \"River of Grass\" running from Lake Okeechobee to Florida Bay. 2) Canals, "
       "phosphorus, mercury, pythons and rising seas are damaging it. 3) My plan: get the water right, stop the invaders and "
       "reconnect habitat over 30 years.", False)], after=5)

rows = [
    ("1", "Title", "Hook: looks like a swamp, really a river; a pet snake nearly wiped out its raccoons; roadmap", ""),
    ("3", "Slow, wide river", "Wetland; Lake Okeechobee spills over; a shallow sheet creeps south to Florida Bay; River of Grass", ""),
    ("4", "Inside", "Sawgrass marsh, cypress, tree islands, mangroves; subtropical, wet May to Nov; park 1.5M acres", ""),
    ("5", "Abiotic", "Non-living parts; water depth; limestone and peat; low phosphorus; brackish; density-independent", ""),
    ("6", "Plants, animals", "Sawgrass is a sedge; alligator keystone (gator holes); panther K-strategist, about 120 to 230", ""),
    ("7", "Microbes etc.", "Periphyton: cyanobacteria fix nitrogen, protists; mercury bacteria; archaea; protozoans; fungi", ""),
    ("8", "Food web", "Producers, primary and secondary consumers, top predators, decomposers; about 10% passes up", ""),
    ("10", "Pythons", "Invasive = brought in, spreads, harms; Southeast Asia; pets; few predators, 50 eggs; exponential", ""),
    ("11", "Python numbers", "Road counts vs. late 1990s: raccoons and opossums down 99% (about 1 seen per 100 before), bobcats 88%", ""),
    ("12", "Invasive plants", "Melaleuca (Australian tree, forests), Brazilian pepper, climbing fern (fire ladder); few defenses", ""),
    ("13", "Salt water", "Sea up 8 in, 1 to 4 ft more by 2100; salt kills roots, peat collapses; aquifer; heat: algae, storms, peat fires", ""),
    ("14", "Humans", "1,400+ miles of canals and levees, half gone; phosphorus brings cattails; mercury biomagnifies; roads", ""),
    ("16", "Three goals", "Water, invaders, habitat; start fast, copy nature, sustainable development", ""),
    ("17", "Goal 1", "Store (EAA Reservoir, 2029), clean (treatment marshes, 80%), flow (Tamiami Trail bridges)", ""),
    ("18", "Goal 2", "Ask: how do you find a hidden snake? Scout snakes; eDNA; 23,000+; pet amnesty; insects = biocontrol", ""),
    ("19", "Goal 3", "Cars kill panthers, so underpasses and linked land; controlled burns; panther as flagship", ""),
    ("20", "Partners", "Corps built the canals, so it builds the fix; water district; agencies; scientists; tribes; nonprofits", ""),
    ("21", "Will it last?", "Wetland does its own upkeep; pushback: $8B to $23B, farms, floods, endless python costs; benefits", ""),
    ("22", "Timeline", "30 years: start now, 2029 reservoir, crossings by year 10, then CERP; recap three goals; raccoons", ""),
    ("23", "References", "\"These are my sources\"", ""),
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
for item in ["Check the real due date in Canvas.",
             "Practice the script aloud a few times, record with the slideshow full-screen, then upload the PowerPoint and the video."]:
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(0)
    r = p.add_run(item); r.font.size = Pt(11)
d.core_properties.author = ""
d.core_properties.title = "Video Cheat Sheet"
d.save(out); print("saved")
