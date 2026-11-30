"""Build the Everglades conservation project deck (python-pptx).
usage: python build_deck.py <img_dir> <out.pptx>
"""
import sys, copy
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

IMG, OUT = sys.argv[1], sys.argv[2]

# ---------- palette (Everglades: sawgrass green dominant, water teal, sunset amber) ----------
DARK = "1C3A2B"      # deep marsh green (dark slides, titles)
GREEN = "2E6B4C"     # sawgrass green (ecosystem section)
TEAL = "1F7A86"      # water teal (plan section)
RED = "B0472A"       # burnt orange-red (damage section)
AMBER = "E2A23A"     # sunset accent
TINT_G = "EAF2EC"    # pale green card
TINT_T = "E6F2F3"    # pale teal card
TINT_R = "F8ECE7"    # pale red card
TEXT = "1E2A24"
MUTED = "5B6A62"
WHITE = "FFFFFF"
HEAD = "Cambria"
BODY = "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
LAY_TITLE_ONLY = prs.slide_layouts[5]
SLIDE_NO = [0]


def rgb(h):
    return RGBColor.from_string(h)


def set_alpha(shape, alpha_pct):
    """alpha_pct = opacity 0-100 on a solid fill."""
    sf = shape.fill._xPr.find(qn("a:solidFill"))
    clr = sf[0]
    a = etree.SubElement(clr, qn("a:alpha"))
    a.set("val", str(int(alpha_pct * 1000)))


def box(slide, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.shadow.inherit = False
    st = s._element.find(qn("p:style"))
    if st is not None:
        s._element.remove(st)
    if fill:
        s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    else:
        s.fill.background()
    if line:
        s.line.color.rgb = rgb(line); s.line.width = Pt(1.25)
    else:
        s.line.fill.background()
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    if name:
        s.name = name
    s.text_frame.text = ""
    return s


def _style_run(r, size, color, bold=False, italic=False, font=BODY):
    r.font.size = Pt(size); r.font.color.rgb = rgb(color); r.font.bold = bold
    r.font.italic = italic; r.font.name = font


def write(tf, paras, size=16, color=TEXT, font=BODY, align=PP_ALIGN.LEFT, space_after=4, line_spacing=None):
    """paras: list of paragraphs; each paragraph is a str or a list of (text, {opts}) runs.
    A paragraph given as dict {'runs': [...], 'bullet': True, 'size':..} is also accepted."""
    tf.clear()
    first = True
    for para in paras:
        opts = {}
        if isinstance(para, dict):
            opts = para; runs = para["runs"]
        elif isinstance(para, str):
            runs = [(para, {})]
        elif isinstance(para, tuple):
            runs = [para]
        else:
            runs = para
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = opts.get("align", align)
        p.space_after = Pt(opts.get("space_after", space_after))
        if line_spacing:
            p.line_spacing = line_spacing
        if opts.get("bullet"):
            pPr = p._p.get_or_add_pPr()
            ind = Emu(Inches(0.22))
            pPr.set("marL", str(ind)); pPr.set("indent", str(-ind))
            bu = etree.SubElement(pPr, qn("a:buFont")); bu.set("typeface", "Arial")
            bc = etree.SubElement(pPr, qn("a:buChar")); bc.set("char", "•")
        for text, ro in runs:
            r = p.add_run(); r.text = text
            _style_run(r, ro.get("size", opts.get("size", size)), ro.get("color", opts.get("color", color)),
                       ro.get("bold", False), ro.get("italic", False), ro.get("font", font))
    return tf


def text(slide, x, y, w, h, paras, size=16, color=TEXT, font=BODY, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, margin=0.0, space_after=4, name=None, line_spacing=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    write(tf, paras, size, color, font, align, space_after, line_spacing)
    if name:
        tb.name = name
    return tb


def shape_text(s, paras, size=16, color=TEXT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE,
               margin=0.12, font=BODY, space_after=2):
    tf = s.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.05)
    tf.vertical_anchor = anchor
    write(tf, paras, size, color, font, align, space_after)


def picture(slide, path, x, y, w, h, name=None, alt=""):
    im = Image.open(path); iw, ih = im.size
    pic = slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    box_r, img_r = w / h, iw / ih
    if img_r > box_r:
        c = (1 - box_r / img_r) / 2; pic.crop_left = c; pic.crop_right = c
    else:
        c = (1 - img_r / box_r) / 2; pic.crop_top = c; pic.crop_bottom = c
    if name:
        pic.name = name
    if alt:
        pic._element.nvPicPr.cNvPr.set("descr", alt)
    return pic


def credit(slide, x, y, w, s, align=PP_ALIGN.LEFT, color=MUTED):
    text(slide, x, y, w, 0.28, [s], size=10, color=color, align=align, name="Photo credit")


def notes(slide, s):
    slide.notes_slide.notes_text_frame.text = s


def new_slide(title, chip, chip_color, tag=None, dark=False):
    sl = prs.slides.add_slide(LAY_TITLE_ONLY)
    SLIDE_NO[0] += 1
    if dark:
        bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb(DARK)
    t = sl.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.72), Inches(12.13), Inches(0.85)
    tf = t.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0); tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    write(tf, [title], size=34, color=WHITE if dark else DARK, font=HEAD)
    tf.paragraphs[0].runs[0].font.bold = True
    # section chip
    cw = 0.2 + 0.095 * len(chip)
    c = box(sl, 0.6, 0.32, cw, 0.34, fill=chip_color, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5,
            name="Section label")
    shape_text(c, [chip], size=11, color=DARK if chip_color == AMBER else WHITE, align=PP_ALIGN.CENTER,
               margin=0.05)
    c.text_frame.paragraphs[0].runs[0].font.bold = True
    if tag:
        tw = 0.3 + 0.085 * len(tag)
        g = box(sl, 12.73 - tw, 0.32, tw, 0.34, line=AMBER if dark else chip_color,
                shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5, name="Textbook link")
        shape_text(g, [tag], size=11, color=AMBER if dark else chip_color, align=PP_ALIGN.CENTER, margin=0.05)
        g.text_frame.paragraphs[0].runs[0].font.bold = True
    # slide number
    text(sl, 12.23, 7.08, 0.5, 0.28, [str(SLIDE_NO[0])], size=10, color=AMBER if dark else MUTED,
         align=PP_ALIGN.RIGHT, name="Slide number")
    return sl


def circle_num(slide, x, y, d, label, fill, size=16, color=WHITE):
    c = box(slide, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL)
    shape_text(c, [label], size=size, color=color, align=PP_ALIGN.CENTER, margin=0)
    c.text_frame.paragraphs[0].runs[0].font.bold = True
    return c


def arrow(slide, x, y, w, h, kind, fill):
    shp = {"down": MSO_SHAPE.DOWN_ARROW, "up": MSO_SHAPE.UP_ARROW, "right": MSO_SHAPE.RIGHT_ARROW,
           "left": MSO_SHAPE.LEFT_ARROW}[kind]
    return box(slide, x, y, w, h, fill=fill, shape=shp)


B = lambda s: (s, {"bold": True})
N = lambda s: (s, {})

# =====================================================================================
# 1. Title
sl = prs.slides.add_slide(LAY_TITLE_ONLY); SLIDE_NO[0] += 1
picture(sl, f"{IMG}/sawgrass.jpg", 0, 0, 13.333, 7.5, name="Sawgrass prairie photo",
        alt="Sawgrass prairie with a small water channel under a blue sky, Everglades National Park")
ov = box(sl, 0, 0, 13.333, 7.5, fill=DARK, name="Dark overlay"); set_alpha(ov, 62)
text(sl, 0.9, 1.55, 10.5, 0.45, ["ECOSYSTEM CONSERVATION PROJECT"], size=16, color=AMBER, name="Kicker")
sl.shapes[-1].text_frame.paragraphs[0].runs[0].font.bold = True
tt = sl.shapes.title
tt.left, tt.top, tt.width, tt.height = Inches(0.9), Inches(2.05), Inches(11.5), Inches(1.4)
tt.text_frame.word_wrap = True
tt.text_frame.margin_left = tt.text_frame.margin_right = Inches(0)
write(tt.text_frame, ["Saving the River of Grass"], size=60, color=WHITE, font=HEAD)
tt.text_frame.paragraphs[0].runs[0].font.bold = True
_sp = tt._element; _tree = _sp.getparent(); _tree.remove(_sp); _tree.append(_sp)
text(sl, 0.9, 3.55, 11.0, 0.9, ["The Florida Everglades: what it is, what's hurting it, and my plan to restore it"],
     size=24, color=WHITE, name="Subtitle")
text(sl, 0.9, 5.3, 11.0, 0.9, [[B("[Your Name]")], "BSC2011C General Biology II  ·  Fall 2026"],
     size=18, color=WHITE, name="Presenter")
credit(sl, 7.0, 7.08, 5.73, "Photo: National Park Service (public domain)", align=PP_ALIGN.RIGHT, color="D5DED8")
notes(sl, """TITLE (about 10 seconds)
- Say hi and your name.
- "My ecosystem is the Florida Everglades, the 'River of Grass' at the southern tip of Florida."
- Preview: what it's made of, what's damaging it (invasive species, climate change, people), and my plan to restore it.""")

# =====================================================================================
# 2. At a glance
sl = new_slide("The Everglades at a glance", "1 · THE ECOSYSTEM", GREEN, "Ch 46.3 Wetlands")
steps = [("Kissimmee River", "central Florida", "4FA3AD"), ("Lake Okeechobee", "overflows south", TEAL),
         ("River of Grass", "sawgrass marsh, sheet flow", GREEN), ("Florida Bay", "mangroves + estuary", "175E68")]
y = 1.8
for i, (h1, h2, col) in enumerate(steps):
    b = box(sl, 0.6, y, 3.6, 0.85, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    shape_text(b, [[B(h1)], [(h2, {"size": 13})]], size=17, color=WHITE, align=PP_ALIGN.CENTER, space_after=0)
    y += 0.85
    if i < 3:
        arrow(sl, 2.2, y + 0.04, 0.4, 0.32, "down", AMBER); y += 0.4
text(sl, 0.6, 6.45, 3.6, 0.45, [("Water moves south as a slow, shallow sheet", {"italic": True})], size=13,
     color=MUTED, align=PP_ALIGN.CENTER)
picture(sl, f"{IMG}/mangrove_rog.jpg", 4.6, 1.8, 8.13, 2.75, name="River of grass photo",
        alt="Sunrise over flooded sawgrass marsh with small mangrove islands")
credit(sl, 4.6, 4.57, 8.13, "Photo: National Park Service (public domain)", align=PP_ALIGN.RIGHT)
cards = [("1.5 million", "acres in Everglades National Park, the largest subtropical wilderness in the U.S."),
         ("2 seasons", "Wet: May to November\nDry: December to April"),
         ("Wetland", "Sawgrass marsh, then cypress swamps, then mangroves where fresh water meets the sea")]
cw = (8.13 - 0.6) / 3
for i, (big, small) in enumerate(cards):
    x = 4.6 + i * (cw + 0.3)
    c = box(sl, x, 4.95, cw, 1.95, fill=TINT_G, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    paras = [[(big, {"size": 28, "bold": True, "color": GREEN, "font": HEAD})]]
    paras += [[N(line)] for line in small.split("\n")]
    shape_text(c, paras, size=14, anchor=MSO_ANCHOR.TOP, margin=0.15, space_after=2)
notes(sl, """AT A GLANCE (about 30 seconds)
- Water starts up in central Florida: Kissimmee River, then Lake Okeechobee. When the lake overflows, it spreads south as a slow sheet of water, miles wide and only inches deep, all the way to Florida Bay. That's the "River of Grass."
- Everglades National Park alone is about 1.5 million acres, the largest subtropical wilderness in the U.S.
- Subtropical climate: only 2 seasons, wet (May to Nov) and dry (Dec to Apr).
- It's a wetland: sawgrass marsh, cypress swamps, then mangroves where fresh water meets salt water (textbook Ch 46.3).""")

# =====================================================================================
# 3. Abiotic
sl = new_slide("Abiotic factors: the non-living parts", "1 · THE ECOSYSTEM", GREEN, "Ch 44.4 · 45.3 · 46.3")
ab = [("Water", "Shallow sheet flow. How long a spot stays flooded decides what grows"),
      ("Seasons", "Wet May to Nov, dry Dec to Apr; the cycle drives everything"),
      ("Warmth & sun", "Warm all year, so plants and algae grow fast"),
      ("Rock & soil", "Limestone bedrock under peat and limey marl soils"),
      ("Low phosphorus", "Natural water has very little P, and natives are adapted to it"),
      ("Salinity", "Fresh inland, brackish at the coast, salty in Florida Bay"),
      ("Low oxygen", "Flooded soil slows decay, so dead sawgrass builds up as peat"),
      ("Disturbances", "Fire, hurricanes and drought (density-independent factors)")]
cw, ch = (12.13 - 0.9) / 4, (6.95 - 1.8 - 0.3) / 2
for i, (h1, body) in enumerate(ab):
    x = 0.6 + (i % 4) * (cw + 0.3); y = 1.8 + (i // 4) * (ch + 0.3)
    box(sl, x, y, cw, ch, fill=TINT_G, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    circle_num(sl, x + 0.2, y + 0.22, 0.55, str(i + 1), GREEN if i % 2 == 0 else TEAL)
    text(sl, x + 0.9, y + 0.22, cw - 1.05, 0.55, [[B(h1)]], size=18, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, x + 0.2, y + 0.95, cw - 0.4, ch - 1.1, [body], size=15, color=TEXT)
notes(sl, """ABIOTIC FACTORS (about 30 seconds)
- The big one is WATER: how deep it is and how long each spot stays flooded (the "hydroperiod") decides what can live there.
- Wet/dry seasons; warm and sunny all year, so things grow fast.
- Limestone underneath, covered by peat (made from dead sawgrass) and marl (limey mud).
- Water is naturally VERY low in phosphorus, and the native plants are adapted to that (remember this for the farming slide).
- Salinity goes from fresh to salty toward the coast. Flooded soil has little oxygen, so dead plants pile up as peat.
- Fire, hurricanes and droughts are natural disturbances: "density-independent factors" from Ch 44.""")

# =====================================================================================
# 4. Flora & fauna
sl = new_slide("Biotic factors: plants and animals", "1 · THE ECOSYSTEM", GREEN, "Ch 44.5 · 47.4")
pw = (12.13 - 0.6) / 3
photos = [("gator", "American alligator", "Keystone species: \"gator holes\" hold water in the dry season",
           "American alligator close-up with mouth slightly open"),
          ("panther", "Florida panther", "Endangered K-strategist: huge range, few young; only ~120-230 left",
           "Florida panther walking on a forest trail, camera-trap photo"),
          ("storks", "Wading birds", "Wood storks, spoonbills, egrets and ibis nest in big colonies",
           "Flock of wood storks flying under storm clouds")]
for i, (img, h1, h2, alt) in enumerate(photos):
    x = 0.6 + i * (pw + 0.3)
    picture(sl, f"{IMG}/{img}.jpg", x, 1.8, pw, 2.45, name=h1 + " photo", alt=alt)
    text(sl, x, 4.32, pw, 0.85, [[B(h1)], [N(h2)]], size=14, color=TEXT, space_after=1)
fw = (12.13 - 0.3) / 2
for i, (h1, body, tint) in enumerate([
        ("Flora (producers)", "Sawgrass · bald & pond cypress · red, black & white mangroves · hardwood "
                              "hammocks (tree islands) · fire-adapted pine rocklands · seagrass", TINT_G),
        ("More fauna", "Snail kite (eats apple snails) · American crocodile · manatee · deer, bobcat, raccoon "
                       "· turtles, frogs · fish, crayfish, insects", TINT_T)]):
    x = 0.6 + i * (fw + 0.3)
    c = box(sl, x, 5.25, fw, 1.6, fill=tint, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    shape_text(c, [[(h1, {"bold": True, "size": 17, "color": DARK})], [N(body)]], size=15,
               anchor=MSO_ANCHOR.TOP, margin=0.18, space_after=3)
credit(sl, 0.6, 7.08, 9.0, "Photos: National Park Service; U.S. Fish & Wildlife Service (public domain)")
notes(sl, """PLANTS AND ANIMALS (about 35 seconds)
- Plants: sawgrass (actually a sedge) is the main one; plus cypress swamps, three kinds of mangroves, tree islands called hardwood hammocks, pine rocklands that need fire, and seagrass in Florida Bay.
- ALLIGATOR = keystone species (the textbook even uses alligators in swamps as its example, Ch 47.4). In the dry season they dig "gator holes" that hold water, so fish, turtles and birds survive.
- FLORIDA PANTHER = endangered, and the textbook's example of a K-strategist (Ch 44.5): huge range, few young, so it can't bounce back fast. Only about 120-230 left (adults and young adults, 2017 estimate).
- Also wading birds, the snail kite (eats almost only apple snails), crocodiles, manatees, lots of fish and insects.""")

# =====================================================================================
# 5. Microbes, protists, fungi + food web
sl = new_slide("Biotic factors: microbes, protists and fungi", "1 · THE ECOSYSTEM", GREEN, "Ch 45.3")
picture(sl, f"{IMG}/periphyton.jpg", 0.6, 1.8, 3.0, 3.3, name="Periphyton photo",
        alt="Golden-brown periphyton mats floating among sawgrass stems in shallow water")
text(sl, 0.6, 5.18, 3.0, 1.5, [[B("Periphyton")],
                               [N("Spongy mats of cyanobacteria and algae. A base of the food web")]],
     size=14, space_after=2)
credit(sl, 0.6, 7.08, 6.0, "Photo: National Park Service (public domain)")
rows = [("B", "Bacteria", "Cyanobacteria make food and fix nitrogen; decomposers recycle nutrients; "
                          "sulfate reducers turn mercury into methylmercury", GREEN),
        ("A", "Archaea", "Methanogens in oxygen-poor peat release methane (part of the carbon cycle)", TEAL),
        ("P", "Protists", "Diatoms and green algae in periphyton; phytoplankton in Florida Bay; "
                          "protozoans eat bacteria", GREEN),
        ("F", "Fungi", "Decomposers of leaves and wood; lichens on bark and mangrove roots; "
                       "mycorrhizae on roots", TEAL)]
rh = (6.9 - 1.8 - 0.45) / 4
for i, (letter, h1, body, col) in enumerate(rows):
    y = 1.8 + i * (rh + 0.15)
    box(sl, 3.9, y, 5.0, rh, fill=TINT_G if col == GREEN else TINT_T, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        radius=0.1)
    circle_num(sl, 4.02, y + (rh - 0.55) / 2, 0.55, letter, col, size=18)
    text(sl, 4.72, y + 0.08, 4.08, rh - 0.16, [[(h1 + ": ", {"bold": True, "color": DARK}), N(body)]],
         size=14, anchor=MSO_ANCHOR.MIDDLE)
# food web
text(sl, 9.2, 1.8, 3.53, 0.4, [[B("Who eats whom")]], size=16, color=DARK, align=PP_ALIGN.CENTER)
levels = [("Top predators", "alligator, panther", DARK), ("Secondary consumers", "wading birds, snail kite, big fish", TEAL),
          ("Primary consumers", "apple snails, insects, small fish", "4FA3AD"),
          ("Producers", "sawgrass, periphyton", GREEN)]
y = 2.25
for i, (h1, h2, col) in enumerate(levels):
    b = box(sl, 9.2, y, 3.53, 0.78, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
    shape_text(b, [[B(h1)], [(h2, {"size": 12})]], size=14, color=WHITE, align=PP_ALIGN.CENTER, space_after=0)
    y += 0.78
    if i < 3:
        arrow(sl, 10.8, y + 0.03, 0.33, 0.26, "up", AMBER); y += 0.32
d = box(sl, 9.2, y + 0.15, 3.53, 0.62, line=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
shape_text(d, [[B("Decomposers: "), N("bacteria, fungi recycle it all")]], size=12, color=DARK,
           align=PP_ALIGN.CENTER)
notes(sl, """MICROBES, PROTISTS, FUNGI (about 35 seconds)
- PERIPHYTON (photo): spongy mats of cyanobacteria + algae like diatoms. With sawgrass, it makes most of the food energy, so it's a base of the food web.
- BACTERIA: cyanobacteria make food and fix nitrogen; decomposers recycle nutrients; sulfate-reducing bacteria in the mud turn mercury into toxic methylmercury (comes back on the humans slide).
- ARCHAEA: methanogens live in the oxygen-poor peat and give off methane, so they're part of the carbon cycle.
- PROTISTS: diatoms and green algae; phytoplankton in Florida Bay; protozoans that eat bacteria.
- FUNGI: decomposers, lichens (fungus + alga partnership) on bark and mangrove roots, mycorrhizae that help roots get nutrients.
- Food web: energy goes up the trophic levels (Ch 45.3) from producers to top predators like alligators and panthers.""")

# =====================================================================================
# 6. Invasive species
sl = new_slide("Damage 1: invasive species", "2 · ECOSYSTEM DAMAGE", RED, "Ch 44.3 · 45.1 · 47.3")
picture(sl, f"{IMG}/python.jpg", 0.6, 1.8, 5.2, 3.75, name="Burmese python photo",
        alt="Burmese python coiled on a tree branch")
text(sl, 0.6, 5.62, 5.2, 0.8, [[B("Burmese python: "), N("from Southeast Asia; most likely released or escaped pets")]],
     size=14)
credit(sl, 0.6, 7.08, 6.0, "Photo: National Park Service (public domain)")
text(sl, 6.2, 1.75, 6.53, 0.95, [[B("Few predators + ~50 eggs per clutch + eats almost anything = fast "
                                    "population growth")]], size=19, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
stats = [("99%", "fewer raccoons"), ("99%", "fewer opossums"), ("88%", "fewer bobcats")]
sw = (6.53 - 0.6) / 3
for i, (big, lab) in enumerate(stats):
    x = 6.2 + i * (sw + 0.3)
    c = box(sl, x, 2.85, sw, 1.55, fill=TINT_R, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    shape_text(c, [[(big, {"size": 44, "bold": True, "color": RED, "font": HEAD})], [N(lab)]], size=15,
               align=PP_ALIGN.CENTER, space_after=0)
text(sl, 6.2, 4.45, 6.53, 0.35, [("Road-survey sightings since 1997 (Dorcas et al., 2012)", {"italic": True})],
     size=12, color=MUTED)
c = box(sl, 6.2, 4.95, 6.53, 0.9, fill=TINT_R, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
shape_text(c, [[B("Ripple effect: "), N("pythons compete with panthers and alligators for the same prey")]],
           size=15, margin=0.18)
c = box(sl, 6.2, 6.0, 6.53, 0.9, fill=TINT_R, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
shape_text(c, [[B("Invasive plants: "), N("melaleuca, Brazilian pepper, Old World climbing fern crowd out natives")]],
           size=15, margin=0.18)
notes(sl, """INVASIVE SPECIES (about 35 seconds)
- Burmese python, from Southeast Asia. Most likely released or escaped pets (Hurricane Andrew in 1992 may have let more escape, but that's debated).
- Why it exploded: few predators here, about 50 eggs per clutch, eats almost anything. So the population grew fast, like the exponential growth curve in Ch 44, and now there are tens of thousands.
- What changed: since 1997, road surveys found about 99% fewer raccoons and opossums and 88% fewer bobcats.
- Ripple effect through the food web: pythons now compete with panthers and alligators for prey (competition, Ch 45).
- Invasive plants too: melaleuca, Brazilian pepper, Old World climbing fern take over native habitat. Nonnative species are involved in about half of U.S. endangered-species cases (Ch 47.3).""")

# =====================================================================================
# 7. Climate and temperature
sl = new_slide("Damage 2: changing conditions and temperature", "2 · ECOSYSTEM DAMAGE", RED, "Ch 45.4")
picture(sl, f"{IMG}/encroach.jpg", 0.6, 1.8, 4.6, 4.1, name="Encroaching mangrove photo",
        alt="A young red mangrove growing in the middle of a freshwater sawgrass prairie")
text(sl, 0.6, 5.98, 4.6, 0.8, [[B("A mangrove in the sawgrass: "), N("salt-loving trees are moving inland")]],
     size=14)
credit(sl, 0.6, 7.08, 6.0, "Photo: National Park Service (public domain)")
chain = [("Sea-level rise", "About 8 in since the 1880s; 1-4 ft more expected by 2100"),
         ("Salt pushes inland", "At least ~1 km in 50 years; salt kills sawgrass roots and the peat collapses"),
         ("Drinking water at risk", "Salt can reach the Biscayne Aquifer, which millions of people drink from"),
         ("Hotter water, bigger storms", "Algae blooms; 2015 seagrass die-off in Florida Bay; stronger hurricanes, "
                                         "drier peat that can burn")]
rh = (6.9 - 1.8 - 0.75) / 4
for i, (h1, body) in enumerate(chain):
    y = 1.8 + i * (rh + 0.25)
    b = box(sl, 5.55, y, 2.45, rh, fill=RED, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    shape_text(b, [[B(h1)]], size=15, color=WHITE, align=PP_ALIGN.CENTER)
    arrow(sl, 8.08, y + rh / 2 - 0.16, 0.42, 0.32, "right", AMBER)
    t = box(sl, 8.58, y, 4.15, rh, fill=TINT_R, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    shape_text(t, [body], size=14, margin=0.15)
notes(sl, """CLIMATE AND TEMPERATURE (about 35 seconds)
- The Everglades is very flat and only a few feet above sea level, so a small rise in the sea matters a lot.
- Sea level: up about 8 inches since the 1880s, maybe 1-4 more feet by 2100 (Ch 45.4).
- Salt water pushes inland: the boundary has moved at least ~1 km in 50 years. Salt kills sawgrass roots, the peat collapses and the land sinks, and mangroves (photo) move into the marsh.
- Salt can get into the Biscayne Aquifer: drinking water for millions.
- Warmer water feeds algae blooms (2015: heat plus drought led to a big seagrass die-off in Florida Bay). Warmer oceans mean stronger hurricanes, and droughts let the peat itself burn.""")

# =====================================================================================
# 8. Humans and manufacturing
sl = new_slide("Damage 3: humans and manufacturing", "2 · ECOSYSTEM DAMAGE", RED, "Ch 45.3 · 46.3 · 47.3")
for j, lab in enumerate(["Then", "Now"]):
    x0 = 0.6 + j * 3.15
    box(sl, x0, 1.8, 2.95, 5.1, fill=TINT_T if j == 0 else TINT_R, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    text(sl, x0, 1.9, 2.95, 0.4, [[B(lab)]], size=18, color=DARK, align=PP_ALIGN.CENTER)
    lake = box(sl, x0 + 0.62, 2.4, 1.7, 0.7, fill=TEAL, shape=MSO_SHAPE.OVAL)
    shape_text(lake, [[B("Lake O")]], size=13, color=WHITE, align=PP_ALIGN.CENTER, margin=0)
    bay = box(sl, x0 + 0.3, 6.1, 2.35, 0.6, fill="175E68", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
    shape_text(bay, [[B("Florida Bay")]], size=13, color=WHITE, align=PP_ALIGN.CENTER, margin=0)
    if j == 0:
        text(sl, x0 + 0.1, 3.12, 2.75, 0.35, [("wide, slow sheet flow south", {"italic": True})], size=11,
             color=MUTED, align=PP_ALIGN.CENTER)
        arrow(sl, x0 + 0.55, 3.55, 1.85, 2.45, "down", "4FA3AD")
    else:
        arrow(sl, x0 + 0.08, 2.55, 0.55, 0.4, "left", "4FA3AD")
        arrow(sl, x0 + 2.32, 2.55, 0.55, 0.4, "right", "4FA3AD")
        text(sl, x0 + 0.1, 3.12, 2.75, 0.35, [("canals dump water to the coasts", {"italic": True})], size=11,
             color=MUTED, align=PP_ALIGN.CENTER)
        f = box(sl, x0 + 0.25, 3.6, 1.15, 0.75, fill="9C8B6E", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        shape_text(f, [[B("Farms")]], size=12, color=WHITE, align=PP_ALIGN.CENTER, margin=0)
        cty = box(sl, x0 + 1.55, 3.6, 1.15, 0.75, fill="6B6F73", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
        shape_text(cty, [[B("Cities")]], size=12, color=WHITE, align=PP_ALIGN.CENTER, margin=0)
        arrow(sl, x0 + 1.3, 4.55, 0.35, 1.45, "down", "4FA3AD")
        text(sl, x0 + 0.1, 4.95, 1.15, 0.7, [("a trickle", {"italic": True})], size=11, color=MUTED,
             align=PP_ALIGN.CENTER)
imp = [("Drainage: ", "1,400+ miles of canals and levees; over half the original Everglades destroyed. "
                      "Habitat loss is the #1 cause of extinction"),
       ("Farms: ", "fertilizer phosphorus lets cattails replace sawgrass (phosphorus cycle)"),
       ("Manufacturing and power plants: ", "mercury in the air becomes methylmercury and biomagnifies "
                                            "into fish, birds and panthers"),
       ("Cities and roads: ", "sprawl paves habitat; roads split it up, and cars kill panthers")]
rh = (6.9 - 1.8 - 0.45) / 4
for i, (h1, body) in enumerate(imp):
    y = 1.8 + i * (rh + 0.15)
    box(sl, 6.95, y, 5.78, rh, fill=TINT_R, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
    circle_num(sl, 7.08, y + (rh - 0.5) / 2, 0.5, str(i + 1), RED, size=15)
    text(sl, 7.72, y + 0.06, 4.88, rh - 0.12, [[(h1, {"bold": True, "color": DARK}), N(body)]], size=14,
         anchor=MSO_ANCHOR.MIDDLE)
notes(sl, """HUMANS AND MANUFACTURING (about 40 seconds)
- Left side: THEN, water flowed south as a wide sheet. NOW, canals send much of it to the coasts, and farms and cities sit where marsh used to be.
- Drainage started in the early 1900s. Today there are 1,400+ miles of canals and levees, and over half of the original Everglades is gone. Habitat loss is the #1 cause of extinction (Ch 47.3).
- Farms south of Lake Okeechobee add fertilizer phosphorus. The natives are adapted to LOW phosphorus, so cattails take over (phosphorus cycle, Ch 45.3).
- Manufacturing: waste incinerators and power plants put mercury in the air. It falls into the marsh, bacteria turn it into methylmercury, and it biomagnifies up the food chain into fish, birds and panthers (Ch 46.3). Cutting emissions lowered mercury, so rules work.
- Cities and roads: sprawl, split-up habitat, and cars kill panthers every year.""")

# =====================================================================================
# 9. Plan overview (dark)
sl = new_slide("My plan: three goals", "3 · CONSERVATION PLAN", AMBER, "Ch 47.4 Habitat restoration", dark=True)
goals = [("1", "Get the water right", "Right amount, clean, at the right time and place. This fixes habitat, salt "
                                       "water and drinking water."),
         ("2", "Stop the invaders", "Remove pythons and invasive plants, and stop new ones from being released."),
         ("3", "Reconnect habitat", "Protect land corridors and crossings for panthers, and use fire to keep habitat "
                                    "healthy.")]
gw = (12.13 - 0.6) / 3
for i, (n, h1, body) in enumerate(goals):
    x = 0.6 + i * (gw + 0.3)
    c = box(sl, x, 1.9, gw, 3.35, fill="2B5240", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    shape_text(c, [[(n, {"size": 48, "bold": True, "color": AMBER, "font": HEAD})],
                   [(h1, {"size": 22, "bold": True, "color": WHITE})],
                   [(body, {"color": "DCE6DF"})]], size=16, anchor=MSO_ANCHOR.TOP, margin=0.3, space_after=6)
text(sl, 0.6, 5.55, 12.13, 0.45, [[B("Guided by the textbook's 3 restoration principles:")]], size=17, color=WHITE)
pr = ["Start as fast as possible", "Copy natural processes", "Aim for sustainable development"]
for i, p_ in enumerate(pr):
    x = 0.6 + i * (gw + 0.3)
    c = box(sl, x, 6.1, gw, 0.7, line=AMBER, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    shape_text(c, [[B(p_)]], size=16, color=AMBER, align=PP_ALIGN.CENTER)
notes(sl, """MY PLAN OVERVIEW (about 25 seconds)
- Three goals:
  1) Get the water right: right amount, clean, right time and place, because water is the root of almost every problem.
  2) Stop the invaders.
  3) Reconnect and protect habitat, especially for the panther.
- I based it on the textbook's 3 principles of habitat restoration (Ch 47.4): start as fast as possible, copy natural processes, and aim for sustainable development (the ecosystem takes care of itself while still helping people).""")

# =====================================================================================
# 10. Action 1: water
sl = new_slide("Action 1: get the water right", "3 · CONSERVATION PLAN", TEAL, "Ch 46.3 · 47.4")
picture(sl, f"{IMG}/bridge.jpg", 0.6, 1.8, 5.0, 3.6, name="Tamiami Trail bridge photo",
        alt="Construction of a bridge along the Tamiami Trail road beside a canal")
text(sl, 0.6, 5.48, 5.0, 0.75, [[B("Tamiami Trail bridge: "), N("lifting the road so water can flow south")]],
     size=14)
credit(sl, 0.6, 7.08, 6.0, "Photo: National Park Service, 2011 (public domain)")
acts = [("Store", "Finish the EAA Reservoir south of Lake Okeechobee (target 2029), so lake water stops being "
                  "dumped to the coasts"),
        ("Clean", "Expand Stormwater Treatment Areas: man-made marshes whose plants pull out phosphorus "
                  "(about 80% lower)"),
        ("Flow", "Raise more road on bridges and fill old canals so sheet flow returns")]
rh = 1.2
for i, (h1, body) in enumerate(acts):
    y = 1.8 + i * (rh + 0.22)
    box(sl, 5.95, y, 6.78, rh, fill=TINT_T, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.1)
    circle_num(sl, 6.1, y + (rh - 0.62) / 2, 0.62, str(i + 1), TEAL, size=18)
    text(sl, 6.9, y + 0.06, 5.7, rh - 0.12, [[(h1 + ": ", {"bold": True, "color": DARK, "size": 17}), N(body)]],
         size=15, anchor=MSO_ANCHOR.MIDDLE)
c = box(sl, 5.95, 6.08, 6.78, 0.82, fill=TEAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
shape_text(c, [[B("Why: "), N("more fresh water pushes back salt water and protects drinking water")]], size=16,
           color=WHITE, margin=0.2)
notes(sl, """ACTION 1: WATER (about 35 seconds)
- I'd push to finish 3 things that are already underway in the official restoration plan (CERP):
- STORE: the EAA Reservoir south of Lake Okeechobee (target 2029), so lake water stops getting dumped to the coasts.
- CLEAN: Stormwater Treatment Areas, man-made marshes where plants pull phosphorus out of the water. They've already lowered it about 80%. That's using a wetland to clean water (bioremediation; wetlands purify water, Ch 46.3).
- FLOW: raise more of the Tamiami Trail road onto bridges (photo) and fill old canals so water spreads south again.
- WHY: more fresh water pushes back the salt water and protects drinking water. It copies the natural process (principle 2).""")

# =====================================================================================
# 11. Action 2: invasives and habitat
sl = new_slide("Action 2: stop invaders, reconnect habitat", "3 · CONSERVATION PLAN", TEAL, "Ch 44 · 47.4")
acts = [("Remove pythons", "Paid hunters, detector dogs, radio-tagged \"scout\" snakes, eDNA tests. 23,000+ removed since 2000",
         "Fewer breeding females, lower birth rate"),
        ("Pet amnesty", "Owners turn in exotic pets with no penalty instead of releasing them",
         "Prevention is cheaper than control"),
        ("Biocontrol insects", "Weevils and psyllids that eat melaleuca cut its seed production by up to 90%",
         "Biological pest control (Ch 47.4)"),
        ("Controlled burns", "Planned fires in pinelands and marshes",
         "Copies natural lightning fires (Ch 47.4)"),
        ("Crossings + corridor", "Wildlife underpasses with fencing; protect land that links habitats",
         "Panthers need a huge range (Ch 44.5)"),
        ("Education", "Panther as flagship species; less lawn fertilizer; report sightings with the IveGot1 app",
         "Public support keeps the funding coming")]
cw, ch = (12.13 - 0.6) / 3, (6.95 - 1.8 - 0.3) / 2
for i, (h1, body, why) in enumerate(acts):
    x = 0.6 + (i % 3) * (cw + 0.3); y = 1.8 + (i // 3) * (ch + 0.3)
    box(sl, x, y, cw, ch, fill=TINT_T, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    circle_num(sl, x + 0.2, y + 0.2, 0.52, str(i + 1), TEAL, size=16)
    text(sl, x + 0.85, y + 0.2, cw - 1.0, 0.52, [[B(h1)]], size=18, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    text(sl, x + 0.2, y + 0.85, cw - 0.4, ch - 1.0,
         [[N(body)], [("Why: ", {"bold": True, "color": TEAL}), (why, {"color": TEAL})]], size=14, space_after=6)
notes(sl, """ACTION 2: INVADERS AND HABITAT (about 40 seconds)
- Pythons: keep paying hunters year-round, plus detector dogs, radio-tagged "scout" snakes that lead trackers to breeding females, and eDNA tests (snake DNA in the water shows where they are). 23,000+ removed since 2000. Removing breeding females lowers the birth rate, which slows population growth (Ch 44).
- Exotic Pet Amnesty: people turn in pets instead of dumping them. Prevention is cheaper.
- Biocontrol: insects that eat melaleuca have cut its seed production by up to 90%. The textbook lists biological pest control as a restoration tool.
- Controlled burns copy natural fires.
- Wildlife crossings plus a protected corridor for panthers (landscape preservation, Ch 47.4).
- Education: the panther as a flagship species, since people care about it (flagship vs. keystone, Ch 47.4).""")

# =====================================================================================
# 12. Partners
sl = new_slide("Who I'd work with, and why", "3 · CONSERVATION PLAN", TEAL)
ag = [("U.S. Army Corps of Engineers", "Builds the restoration projects; it built the original canals"),
      ("S. Florida Water Mgmt. District", "Controls water levels, runs the treatment marshes, pays python hunters"),
      ("National Park Service", "Manages Everglades National Park, its fire program and science"),
      ("Florida Fish & Wildlife (FWC)", "Python programs, pet amnesty, panther crossings"),
      ("U.S. Fish & Wildlife Service", "Protects endangered species; runs wildlife refuges"),
      ("USGS & USDA", "Research and monitoring; tests biocontrol insects"),
      ("Seminole & Miccosukee Tribes", "Live in the Everglades; generations of knowledge"),
      ("Nonprofits & universities", "Everglades Foundation, Audubon, UF, FIU: science, volunteers, funding")]
cw, ch = (12.13 - 0.9) / 4, (6.95 - 1.8 - 0.3) / 2
for i, (h1, body) in enumerate(ag):
    x = 0.6 + (i % 4) * (cw + 0.3); y = 1.8 + (i // 4) * (ch + 0.3)
    box(sl, x, y, cw, ch, fill=TINT_T if (i // 4 + i) % 2 == 0 else TINT_G, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
        radius=0.07)
    text(sl, x + 0.2, y + 0.2, cw - 0.4, 0.85, [[B(h1)]], size=17, color=DARK, anchor=MSO_ANCHOR.TOP)
    text(sl, x + 0.2, y + 1.08, cw - 0.4, ch - 1.2, [body], size=14)
notes(sl, """PARTNERS (about 30 seconds): say WHO and WHY
- Army Corps of Engineers: built the canals in the first place, and now builds the restoration projects.
- South Florida Water Management District: controls the water day to day, runs the treatment marshes, pays python hunters.
- National Park Service: manages the park, its fire program and science.
- FWC: the state wildlife agency (pythons, pet amnesty, panther crossings).
- U.S. Fish & Wildlife Service: protects endangered species like the panther and snail kite.
- USGS & USDA: the science and the biocontrol insects.
- Seminole & Miccosukee Tribes: they live in the Everglades and have generations of knowledge; they're key stakeholders.
- Nonprofits & universities: research, volunteers and funding.""")

# =====================================================================================
# 13. Sustainability, challenges, community
sl = new_slide("Will it last? Challenges and community impact", "3 · CONSERVATION PLAN", TEAL, "Ch 47.4")
cols = [("Why it's sustainable", GREEN, TINT_G,
         ["It restores natural processes, so the wetland does the work",
          "Treatment marshes: phosphorus ~80% lower",
          "Biocontrol: melaleuca seeds down up to 90%",
          "Crossings cut panther road deaths"]),
        ("Challenges & pushback", RED, TINT_R,
         ["Cost: about $8 billion (2000), now about $23 billion",
          "Takes decades; funding gets delayed",
          "Farm groups: land and phosphorus limits",
          "Homeowners worry about flooding",
          "Pythons are hard to find; seas keep rising"]),
        ("Community & economy", TEAL, TINT_T,
         ["Protects drinking water for millions",
          "Fewer algae blooms on the coasts",
          "Jobs: construction, python hunters, tourism (~1 million park visitors a year)",
          "Costs: taxes and some farmland"])]
cw = (12.13 - 0.6) / 3
for i, (h1, col, tint, items) in enumerate(cols):
    x = 0.6 + i * (cw + 0.3)
    box(sl, x, 1.8, cw, 5.1, fill=tint, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    hd = box(sl, x + 0.2, 1.98, cw - 0.4, 0.62, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
    shape_text(hd, [[B(h1)]], size=17, color=WHITE, align=PP_ALIGN.CENTER)
    text(sl, x + 0.25, 2.85, cw - 0.5, 3.95, [{"runs": [N(it)], "bullet": True} for it in items], size=17,
         space_after=12)
notes(sl, """WILL IT LAST? (about 40 seconds)
- Sustainable? Mostly yes: it restores natural processes, so once water flows the natural way, the wetland cleans water and builds soil by itself (sustainable development, Ch 47.4). The tools already work: phosphorus down ~80%, melaleuca seeds down up to 90%, fewer panther road deaths where crossings were built.
- Challenges/pushback: cost grew from about $8 billion to about $23 billion; projects take decades; farm and sugar groups may push back on giving up land and stricter phosphorus limits; homeowners worry about flooding; pythons are hard to find; sea level keeps rising.
- Community and economy: protects drinking water for millions; fewer algae blooms on the coasts (good for health, fishing, home values); jobs in construction, python removal and tourism. The costs are taxes and some farmland.""")

# =====================================================================================
# 14. Timeline
sl = new_slide("Timeline: a 30+ year commitment", "3 · CONSERVATION PLAN", TEAL)
phases = [("Year 0-1", "4FA3AD", ["Education campaign", "More python removal and pet amnesty",
                                  "Burn schedule, partners, funding"]),
          ("Years 1-5", TEAL, ["Finish the EAA Reservoir (2029)", "More crossings; release biocontrol insects",
                               "eDNA monitoring; first corridor land"]),
          ("Years 5-15", "1F6B5A", ["Fill old canals; raise more Tamiami Trail", "Grow the wildlife corridor",
                                    "Track salt, peat and bird nesting"]),
          ("Years 15-30+", GREEN, ["Finish the remaining CERP projects", "Peat and tree islands rebuild slowly",
                                   "Keep controlling invasives"])]
pw = (12.13 - 0.3 * 3) / 4
for i, (h1, col, items) in enumerate(phases):
    x = 0.6 + i * (pw + 0.3)
    ch_ = box(sl, x, 1.85, pw + (0.22 if i < 3 else 0), 0.85, fill=col, shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
    shape_text(ch_, [[B(h1)]], size=19, color=WHITE, align=PP_ALIGN.CENTER, margin=0.12)
    box(sl, x, 2.9, pw, 3.0, fill=TINT_T if i % 2 == 0 else TINT_G, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.07)
    text(sl, x + 0.2, 3.1, pw - 0.4, 2.7, [{"runs": [N(it)], "bullet": True} for it in items], size=17,
         space_after=12)
c = box(sl, 0.6, 6.1, 12.13, 0.8, fill=DARK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.15)
shape_text(c, [[(u"Ecosystems recover much more slowly than they're damaged, but the River of Grass gives millions "
                 u"of people water, flood protection and jobs.", {"color": WHITE})]], size=17,
           align=PP_ALIGN.CENTER, margin=0.25)
notes(sl, """TIMELINE + WRAP-UP (about 35 seconds)
- Year 0-1: education, more python removal and pet amnesty, a burn schedule, line up partners and funding.
- Years 1-5: finish the EAA Reservoir (2029), more crossings, release biocontrol insects, set up monitoring, protect the first corridor land.
- Years 5-15: fill old canals, raise more of the Tamiami Trail, grow the corridor, track salt, peat and bird nesting.
- Years 15-30+: finish the remaining restoration projects; peat and tree islands rebuild slowly; invasive control never fully stops.
- Close: "Ecosystems recover much more slowly than they get damaged, but the Everglades gives millions of people water, flood protection and jobs, so it's worth it. Thank you!\"""")

# =====================================================================================
# 15. References
sl = new_slide("References", "SOURCES", GREEN)
refs = [
    [N("Dorcas, M. E., Willson, J. D., Reed, R. N., Snow, R. W., Rochford, M. R., Miller, M. A., Meshaka, W. E., Jr., "
       "Andreadis, P. T., Mazzotti, F. J., Romagosa, C. M., & Hart, K. M. (2012). Severe mammal declines coincide with "
       "proliferation of invasive Burmese pythons in Everglades National Park. "),
     ("Proceedings of the National Academy of Sciences, 109", {"italic": True}),
     N("(7), 2418-2422. https://doi.org/10.1073/pnas.1115226109")],
    [N("Florida Fish and Wildlife Conservation Commission. (n.d.). "), ("Wildlife crossings", {"italic": True}),
     N(". https://myfwc.com/wildlifehabitats/wildlife/panther/wildlife-crossings/")],
    [N("Florida Museum of Natural History. (2025). "), ("Threats to the Everglades", {"italic": True}),
     N(". South Florida Aquatic Environments. https://www.floridamuseum.ufl.edu/southflorida/regions/everglades/threats")],
    [N("Mader, S. S., & Windelspecht, M. (2024). "), ("Biology", {"italic": True}),
     N(" (2024 release, Chapters 44-47). McGraw Hill.")],
    [N("National Park Service. (n.d.). "), ("Everglades National Park", {"italic": True}),
     N(". U.S. Department of the Interior. https://www.nps.gov/ever/")],
    [N("South Florida Ecosystem Restoration Task Force. (n.d.). "),
     ("Comprehensive Everglades Restoration Plan", {"italic": True}),
     N(". https://www.evergladesrestoration.gov/comprehensive-everglades-restoration-plan")],
    [N("South Florida Water Management District. (n.d.). "), ("Water quality improvement", {"italic": True}),
     N(". https://www.sfwmd.gov/our-work/wq-stas")],
    [N("U.S. Geological Survey. (n.d.). "), ("How have invasive pythons impacted Florida ecosystems?", {"italic": True}),
     N(" https://www.usgs.gov/faqs/how-have-invasive-pythons-impacted-florida-ecosystems")],
]
tb = text(sl, 0.6, 1.8, 12.13, 4.75, [{"runs": r} for r in refs], size=13, space_after=7)
for p in tb.text_frame.paragraphs:
    pPr = p._p.get_or_add_pPr(); ind = Emu(Inches(0.45))
    pPr.set("marL", str(ind)); pPr.set("indent", str(-ind))
text(sl, 0.6, 6.6, 12.13, 0.35, [("Photos: National Park Service and U.S. Fish & Wildlife Service, public domain, "
                                  "via Wikimedia Commons.", {"italic": True})], size=12, color=MUTED)
notes(sl, """REFERENCES (about 5 seconds)
- "These are my sources." No need to read them out.""")

prs.core_properties.title = "Saving the River of Grass: Florida Everglades Conservation Plan"
prs.core_properties.author = ""
prs.core_properties.subject = "BSC2011C ecosystem project (Ch 44-47)"
prs.save(OUT)
print("saved", OUT, len(prs.slides), "slides")
