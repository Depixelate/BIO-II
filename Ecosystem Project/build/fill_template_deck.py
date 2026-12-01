"""Phase 2: fill the template slides with the Everglades content and speaker notes.
usage: python fill_template_deck.py <struct.pptx> <img_dir> <out.pptx>
"""
import sys, os, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SRC, IMG, OUT = sys.argv[1:4]
prs = Presentation(SRC)
ALL = list(prs.slides)
assert len(ALL) == 23, len(ALL)
MAP = ALL[2]                      # "where it is" slide, built from the template's process slide
# the first-pass blocks below fill these 20 slides; the final pass fills the rest (11, 17, 18) and rewrites text
S = [ALL[i] for i in [0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22]]
DARK = RGBColor(0x1C, 0x3A, 0x2B)


def shape(slide, num):
    """Find a template shape by the number in its Google Shape name (unique per slide)."""
    for sh in slide.shapes:
        if f";{num};" in sh.name:
            return sh
    raise KeyError(num)


def fill(sh, items, styles=None, size=None, color=None):
    """Replace the text of a shape but keep the template's paragraph and run formatting.
    items: list of strings or (style_index, text). styles default: first item uses
    template paragraph 0, later items use paragraph 1 (or 0 if there is only one)."""
    txBody = sh.text_frame._txBody
    tpl = [copy.deepcopy(p) for p in txBody.findall(qn("a:p"))]
    for p in txBody.findall(qn("a:p")):
        txBody.remove(p)
    for i, it in enumerate(items):
        si, text = it if isinstance(it, tuple) else ((0 if i == 0 else 1), it)
        si = min(si, len(tpl) - 1)
        p = copy.deepcopy(tpl[si])
        runs = p.findall(qn("a:r"))
        rpr = copy.deepcopy(runs[0].find(qn("a:rPr"))) if runs else None
        for el in list(p):
            if el.tag in (qn("a:r"), qn("a:br"), qn("a:fld")):
                p.remove(el)
        r = p.makeelement(qn("a:r"), {})
        if rpr is not None:
            r.append(rpr)
        t = r.makeelement(qn("a:t"), {}); t.text = text; r.append(t)
        end = p.find(qn("a:endParaRPr"))
        if end is not None:
            end.addprevious(r)
        else:
            p.append(r)
        txBody.append(p)
    for p in sh.text_frame.paragraphs:
        for r in p.runs:
            if size: r.font.size = Pt(size)
            if color is not None: r.font.color.rgb = color


def headed(sh, head, body, size=None):
    fill(sh, [(0, head)] + [(1, b) for b in (body if isinstance(body, list) else [body])], size=size)


def swap_picture(slide, pic, path):
    _, rid = slide.part.get_or_add_image_part(path)
    pic._element.blipFill.find(qn("a:blip")).set(qn("r:embed"), rid)


def swap_background(slide, path):
    _, rid = slide.part.get_or_add_image_part(path)
    blip = slide._element.find(qn("p:cSld")).find(qn("p:bg")).find(".//" + qn("a:blip"))
    blip.set(qn("r:embed"), rid)


def textbox(slide, x, y, w, h, text, size, color, font="Calibri", bold=False, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0)
    paras = text if isinstance(text, list) else [text]
    for i, t in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = t
        r.font.size = Pt(size); r.font.name = font; r.font.bold = bold; r.font.color.rgb = color
    return tb


def resize_table(gf, rows, widths):
    """Rebuild a template table with the given rows (list of lists of str) and column widths (in)."""
    tbl = gf.table._tbl
    grid = tbl.find(qn("a:tblGrid"))
    cols = grid.findall(qn("a:gridCol"))
    for c in cols[len(widths):]:
        grid.remove(c)
    for c, w in zip(grid.findall(qn("a:gridCol")), widths):
        c.set("w", str(int(Inches(w))))
    trs = tbl.findall(qn("a:tr"))
    head_tpl, body_tpl = copy.deepcopy(trs[0]), copy.deepcopy(trs[1])
    for tr in trs:
        tbl.remove(tr)
    for ri, row in enumerate(rows):
        src = head_tpl if ri == 0 else body_tpl
        tr = copy.deepcopy(src)
        tcs = tr.findall(qn("a:tc"))
        # header: use the styled header cells (skip the blank corner); body: label cell then value cells
        pick = tcs[1:1 + len(row)] if ri == 0 else [tcs[0]] + tcs[1:len(row)]
        for tc in tcs:
            tr.remove(tc)
        for tc in pick:
            tr.append(tc)
        tbl.append(tr)
    gf.width = Inches(sum(widths))
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = gf.table.cell(ri, ci)
            tf = cell.text_frame
            p = tf.paragraphs[0]
            for extra in tf.paragraphs[1:]:
                extra._p.getparent().remove(extra._p)
            runs = p.runs
            if runs:
                runs[0].text = val
                for r in runs[1:]:
                    r._r.getparent().remove(r._r)
            else:
                p.add_run().text = val
    return gf


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- 1 title
s = S[0]
fill(shape(s, 49), ["Saving the River of Grass"])
textbox(s, 4.71, 3.95, 4.7, 1.0, ["An ecosystem conservation plan for the Florida Everglades",
                                  "Sukessh Velusamy, BSC2011C General Biology II, Fall 2026"], 13, RGBColor(0x3D, 0x6E, 0x7A))
notes(s, "About 10 seconds.\n"
         "Say hi and give your name. My ecosystem is the Florida Everglades, at the southern tip of Florida. "
         "I'll go over what it's made of, what's damaging it, and how I would restore it.")

# ---------------------------------------------------------------- 2 divider
s = S[1]
fill(shape(s, 70), ["1.", "The Everglades"], styles=None)
fill(shape(s, 71), ["What it's made of and what lives there"])
notes(s, "A second or two. Just move on.")

# ---------------------------------------------------------------- 3 at a glance (photo + text)
s = S[2]
fill(shape(s, 117), ["Inside the Everglades"], size=22, color=DARK)
for r in shape(s, 117).text_frame.paragraphs[0].runs: r.font.name = "Cambria"
fill(shape(s, 118), [
    "Much of it is sawgrass marsh, with cypress swamps, tree islands, and mangroves where the fresh water reaches the sea (Ch 46.3).",
    "The climate is subtropical: warm all year, with a wet season from May to November and a dry season from December to April.",
    "Everglades National Park protects about 1.5 million acres at the southern end, the largest subtropical wilderness in the U.S."], size=12)
for p_ in shape(s, 118).text_frame.paragraphs:
    for r in p_.runs: r.font.name = "Calibri"
pic = [sh for sh in s.shapes if sh.shape_type == 13][0]
swap_picture(s, pic, f"{IMG}/sq_mangrove.jpg")
pic._element.nvPicPr.cNvPr.set("descr", "Flooded sawgrass marsh at sunrise with small mangrove islands")
notes(s, "About 30 seconds.\n"
         "The Everglades starts in central Florida. The Kissimmee River drains into Lake Okeechobee, and when the "
         "lake overflowed in the wet season, the water spread south across the bottom of the state as a slow, "
         "shallow sheet. That's where the name River of Grass comes from.\n"
         "Everglades National Park is about 1.5 million acres, the largest subtropical wilderness in the U.S. "
         "There are really only two seasons: wet from May to November and dry from December to April.\n"
         "Most of it is sawgrass marsh. There are cypress swamps, and mangroves where the fresh water reaches the "
         "sea. Those are the wetland types from Chapter 46.")

# ---------------------------------------------------------------- 4 abiotic (six cells)
s = S[3]
fill(shape(s, 200), ["Abiotic factors"])
cells = [(201, "Water", "Shallow and slow. How long a spot stays flooded decides what grows there."),
         (202, "Climate", "Warm all year with strong sun. Most rain falls from May to November."),
         (203, "Rock and soil", "Limestone under peat and marl. Dead plants rot slowly in the low-oxygen mud and pile up as peat."),
         (205, "Nutrients", "Very little phosphorus, and the native plants are adapted to that."),
         (206, "Salinity", "Fresh water inland, brackish at the coast, salt water in Florida Bay."),
         (207, "Disturbances", "Fire, hurricanes and drought, which hit no matter how crowded a population is (Ch 44.4).")]
for num, h, b in cells:
    headed(shape(s, num), h, b, size=12)
notes(s, "About 30 seconds.\n"
         "These are the non-living parts. Water matters most: how deep it is and how long it stays decides whether "
         "you get sawgrass, a cypress swamp or a tree island. It's warm and sunny all year, so plants grow fast.\n"
         "Under everything is limestone, covered by peat, which is dead sawgrass that can't rot in the low-oxygen "
         "water, and marl, a limey mud. The water naturally has very little phosphorus. Remember that one, it comes "
         "back on the humans slide.\n"
         "Salinity goes from fresh to salty toward the coast. Fires, hurricanes and droughts are density-independent "
         "factors from Chapter 44, because they hit a population no matter how dense it is.")

# ---------------------------------------------------------------- 5 plants and animals (three columns)
s = S[4]
fill(shape(s, 108), ["Plants and animals"])
headed(shape(s, 109), "Plants", "Sawgrass (a sedge), bald and pond cypress, red, black and white mangroves, "
       "hardwood tree islands, pine rocklands, and seagrass in Florida Bay.", size=12)
headed(shape(s, 110), "Animals", "Wood storks, spoonbills and other wading birds, the snail kite, American "
       "crocodiles, manatees, deer, bobcats, raccoons, fish, crayfish and insects.", size=12)
headed(shape(s, 111), "Two from the textbook", ["The alligator is a keystone species. Its gator holes hold water "
       "through the dry season (Ch 47.4).", "The Florida panther is a K-strategist with a huge range and few young. "
       "In 2017, only about 120 to 230 adults and young adults were counted (Ch 44.5)."], size=12)
notes(s, "About 30 seconds.\n"
         "For plants, sawgrass is the main one, and it's actually a sedge. There are cypress swamps, three kinds of "
         "mangroves on the coast, tree islands, pine forests that need fire, and seagrass out in Florida Bay.\n"
         "For animals there are lots of wading birds, the snail kite, which eats almost nothing but apple snails, "
         "crocodiles, manatees, and the usual mammals, fish and insects.\n"
         "Two animals tie straight into the textbook. The alligator is a keystone species: in the dry season it digs "
         "gator holes that hold water, and fish, turtles and birds survive in them. The Florida panther is the "
         "book's example of a K-strategist. It needs a huge range and has few young, so it can't recover quickly, "
         "and a 2017 estimate counted only about 120 to 230 adults and young adults.")

# ---------------------------------------------------------------- 6 microbes (two columns)
s = S[5]
fill(shape(s, 101), ["Microbes, protists and fungi"])
headed(shape(s, 100), "Bacteria and archaea", [
    "Cyanobacteria in the periphyton mats make food and fix nitrogen.",
    "Decomposer bacteria break down dead plants and animals.",
    "Sulfate-reducing bacteria in the mud turn mercury into methylmercury.",
    "Archaea called methanogens live in the oxygen-poor peat and give off methane."], size=12)
headed(shape(s, 102), "Protists and fungi", [
    "Diatoms and green algae share the periphyton with the cyanobacteria. Together with sawgrass, it's the base "
    "of the food web.",
    "Protozoans eat bacteria.",
    "Fungi break down leaves and wood, grow as lichens on bark and mangrove roots, and help roots take up "
    "nutrients."], size=12)
notes(s, "About 30 seconds.\n"
         "The rubric asks about the small organisms too, and here they do a lot of the work. Periphyton is the "
         "brownish spongy mat you see in the water. It's cyanobacteria plus algae like diatoms, and together with "
         "sawgrass it makes most of the food at the bottom of the food web.\n"
         "Other bacteria decompose dead material, and one group, the sulfate reducers, turns mercury into "
         "methylmercury, which comes back on the humans slide. Archaea called methanogens live in the peat where "
         "there's no oxygen and give off methane, so they're part of the carbon cycle.\n"
         "Fungi decompose leaves and wood, pair up with algae as lichens, and mycorrhizae on roots help plants get "
         "nutrients.")

# ---------------------------------------------------------------- 7 food web (table)
s = S[6]
fill(shape(s, 150), ["Who eats whom"])
gf = [sh for sh in s.shapes if sh.has_table][0]
gf.left, gf.top = Inches(4.3), Inches(1.45)
resize_table(gf, [["Level", "Everglades examples"],
                  ["Producers", "Sawgrass, periphyton, mangroves"],
                  ["Primary consumers", "Apple snails, insects, small fish"],
                  ["Secondary consumers", "Wading birds, snail kites, larger fish"],
                  ["Top predators", "Alligators, Florida panthers"],
                  ["Decomposers", "Bacteria and fungi, at every level"]], [1.75, 3.3])
for row in gf.table.rows:
    row.height = Inches(0.42)
    for c in row.cells:
        for p_ in c.text_frame.paragraphs:
            for r in p_.runs: r.font.size = Pt(11)
notes(s, "About 20 seconds.\n"
         "Put together, energy moves up these levels from the producers to the top predators. That's the trophic "
         "levels idea from Chapter 45. Only about 10 percent of the energy makes it from one level to the next, so "
         "there are far fewer alligators and panthers than snails and fish. The decomposers work on every level.")

# ---------------------------------------------------------------- 8 divider
s = S[7]
ttl = [sh for sh in s.shapes if sh.has_text_frame and "Extra" in sh.text_frame.text][0]
fill(ttl, ["2.", "The damage"])
sub = [sh for sh in s.shapes if sh.has_text_frame and "Business" in sh.text_frame.text][0]
fill(sub, ["Invasive species, a changing climate, and people"])
notes(s, "A second or two.")

# ---------------------------------------------------------------- 9 pythons (photo + text)
s = S[8]
fill(shape(s, 117), ["Burmese pythons"], size=22, color=DARK)
for r in shape(s, 117).text_frame.paragraphs[0].runs: r.font.name = "Cambria"
fill(shape(s, 118), [
    "These snakes from Southeast Asia were most likely released or escaped pets. Tens of thousands now live in "
    "South Florida.",
    "They have few predators here, lay about 50 eggs at a time and eat almost anything, so their numbers grew "
    "fast, much like the exponential growth model (Ch 44.3).",
    "Invasive plants such as melaleuca and Brazilian pepper crowd out native plants too."], size=12)
for p_ in shape(s, 118).text_frame.paragraphs:
    for r in p_.runs: r.font.name = "Calibri"
pic = [sh for sh in s.shapes if sh.shape_type == 13][0]
swap_picture(s, pic, f"{IMG}/sq_python.jpg")
pic._element.nvPicPr.cNvPr.set("descr", "Burmese python coiled on a tree branch")
notes(s, "About 30 seconds.\n"
         "The biggest invasive species is the Burmese python. They most likely came from released or escaped pets. "
         "Some people think Hurricane Andrew in 1992 let more out of breeding facilities, but that's debated.\n"
         "Here they have few predators, a female lays around 50 eggs at a time, and they'll eat almost anything, so "
         "the population took off, a lot like the exponential growth curve in Chapter 44. There are tens of "
         "thousands now.\n"
         "Plants invade too. Melaleuca, Brazilian pepper and Old World climbing fern take over native habitat.")

# ---------------------------------------------------------------- 10 python numbers
s = S[9]
fill(shape(s, 178), ["99%"]); fill(shape(s, 179), ["fewer raccoons"])
fill(shape(s, 182), ["99%"]); fill(shape(s, 183), ["fewer opossums"])
fill(shape(s, 180), ["88%"]); fill(shape(s, 181), ["fewer bobcats"])
textbox(s, 4.5, 4.98, 5.0, 0.4, "Road surveys in Everglades National Park since 1997 (Dorcas et al., 2012)", 9,
        RGBColor(0x5B, 0x6A, 0x62))
textbox(s, 4.5, 0.12, 5.0, 0.4, "What the pythons did to the park's mammals", 14, RGBColor(0x3D, 0x6E, 0x7A),
        font="Cambria")
notes(s, "About 20 seconds.\n"
         "This is what the pythons did. Road surveys in the park since 1997 found about 99 percent fewer raccoons "
         "and opossums and 88 percent fewer bobcats.\n"
         "That ripples through the food web, and the pythons now compete with panthers and alligators for the same "
         "prey. Chapter 47 says nonnative species are involved in about half of U.S. endangered-species cases.")

# ---------------------------------------------------------------- 11 climate (full-bleed photo)
s = S[10]
swap_background(s, f"{IMG}/wide_encroach.jpg")
from pptx.enum.shapes import MSO_SHAPE
panel = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.35), Inches(0.3), Inches(4.9), Inches(2.45))
panel.adjustments[0] = 0.06
panel.fill.solid(); panel.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF); panel.line.fill.background()
panel.shadow.inherit = False
_sf = panel.fill._xPr.find(qn("a:solidFill"))[0]
_a = _sf.makeelement(qn("a:alpha"), {"val": "82000"}); _sf.append(_a)
tb = shape(s, 125)
tb._element.addnext(panel._element); panel._element.addnext(tb._element)
tb.left, tb.top, tb.width, tb.height = Inches(0.6), Inches(0.5), Inches(4.4), Inches(2.75)
fill(tb, [(0, "Salt water is moving in"),
          (1, "Seas have risen about 8 inches since the 1880s and may rise 1 to 4 more feet by 2100 (Ch 45.4)."),
          (1, "Salt kills sawgrass roots and the peat collapses. Mangroves like this one move into the marsh."),
          (1, "Salt can reach the Biscayne Aquifer, and warmer water brings algae blooms and stronger storms.")],
     color=DARK)
for i, p in enumerate(tb.text_frame.paragraphs):
    for r in p.runs:
        r.font.size = Pt(24 if i == 0 else 13); r.font.name = "Cambria" if i == 0 else "Calibri"
    p.space_after = Pt(6)
notes(s, "About 35 seconds.\n"
         "Changing conditions and temperature hit the Everglades hard because it's so flat and low. Sea level has "
         "gone up about 8 inches since the 1880s, and the textbook says it could rise another 1 to 4 feet by 2100.\n"
         "As the sea comes up, salt water pushes inland. The boundary has moved at least a kilometer in the last 50 "
         "years. Salt kills the sawgrass roots, the peat collapses, and mangroves like the one in this photo move "
         "into what used to be freshwater marsh.\n"
         "Salt can also get into the Biscayne Aquifer, which is drinking water for millions of people. Warmer water "
         "feeds algae blooms. In 2015, heat and drought caused a big seagrass die-off in Florida Bay. Warmer oceans "
         "also mean stronger hurricanes.")

# ---------------------------------------------------------------- 12 humans (list)
s = S[11]
fill(shape(s, 82), ["Humans and manufacturing"])
fill(shape(s, 83), [
    "Canals and levees drained the Everglades for farms and cities. There are over 1,400 miles of them, and more "
    "than half of the original Everglades is gone. Habitat loss is the top cause of extinction (Ch 47.3).",
    "Fertilizer from farms south of Lake Okeechobee adds phosphorus, so cattails crowd out sawgrass (Ch 45.3).",
    "Waste incinerators and power plants put mercury in the air. In the marsh it becomes methylmercury and builds "
    "up in fish, birds and panthers (Ch 46.3).",
    "Roads split up habitat, and cars kill panthers every year."], size=13)
notes(s, "About 40 seconds.\n"
         "People did most of the damage. Starting in the early 1900s, canals drained the Everglades for farms and "
         "cities. Today there are more than 1,400 miles of canals and levees, and over half of the original "
         "Everglades is gone. Habitat loss is the number one cause of extinction in Chapter 47.\n"
         "Farms south of Lake Okeechobee use fertilizer, which means phosphorus. Since the native plants are used to "
         "very little of it, cattails take over. That's the phosphorus cycle from Chapter 45.\n"
         "Manufacturing comes in through mercury. Waste incinerators and power plants released it into the air, it "
         "settled in the marsh, bacteria turned it into methylmercury, and it built up through the food chain into "
         "fish, birds and even panthers. That's biomagnification. When emissions were cut, mercury levels dropped.\n"
         "Roads also split up habitat, and cars kill panthers every year.")

# ---------------------------------------------------------------- 13 divider
s = S[12]
fill(shape(s, 70), ["3.", "My plan"])
fill(shape(s, 71), ["How I would restore it"])
notes(s, "A second or two.")

# ---------------------------------------------------------------- 14 goals (process)
s = S[13]
fill(shape(s, 189), ["Three goals"])
fill(shape(s, 191), ["Get the water right"], size=18, color=RGBColor(0x3D, 0x6E, 0x7A))
fill(shape(s, 192), ["Stop the invaders"], size=18, color=RGBColor(0x3D, 0x6E, 0x7A))
fill(shape(s, 193), ["Reconnect habitat"], size=18, color=RGBColor(0x3D, 0x6E, 0x7A))
textbox(s, 4.5, 1.17, 5.0, 0.45, "Based on the textbook's restoration principles: start fast, copy natural processes, "
        "and aim for sustainable development (Ch 47.4).", 10, RGBColor(0x5B, 0x6A, 0x62))
notes(s, "About 25 seconds.\n"
         "My plan has three goals. First, get the water right, meaning the right amount of clean water in the right "
         "places at the right time, because water is behind almost every problem I just described. Second, stop the "
         "invaders. Third, reconnect and protect habitat, mostly for the panther.\n"
         "I based it on the textbook's principles of habitat restoration in Chapter 47: start as soon as possible, "
         "copy natural processes, and aim for sustainable development, so the ecosystem keeps itself going and "
         "still helps people.")

# ---------------------------------------------------------------- 15 water actions (three columns)
s = S[14]
fill(shape(s, 108), ["Goal 1: get the water right"])
headed(shape(s, 109), "Store", "Finish the EAA Reservoir south of Lake Okeechobee, due in 2029, so less lake water "
       "gets dumped on the coasts.", size=12)
headed(shape(s, 110), "Clean", "Expand the Stormwater Treatment Areas. These are built marshes whose plants pull "
       "phosphorus out of the water, and they've lowered it by about 80%.", size=12)
headed(shape(s, 111), "Flow", "Lift more of the Tamiami Trail onto bridges and fill old canals so water spreads "
       "south again. More fresh water also pushes back the salt.", size=12)
notes(s, "About 35 seconds.\n"
         "For the water, I'd push to finish projects that are already part of the official restoration plan, called "
         "CERP. The EAA Reservoir south of Lake Okeechobee would store water that now gets dumped east and west to "
         "the coasts. It's supposed to be done in 2029.\n"
         "The Stormwater Treatment Areas are marshes built on purpose, where the plants pull phosphorus out of the "
         "water. They've cut it by about 80 percent. It's basically using a wetland to clean water, which Chapter "
         "46 talks about.\n"
         "Then I'd raise more of the Tamiami Trail road onto bridges and fill old canals so the water can move "
         "south again. More fresh water pushes back the salt water and protects the drinking water.")

# ---------------------------------------------------------------- 17 partners (table)
s = S[16]
fill(shape(s, 150), ["Who I'd work with"])
gf = [sh for sh in s.shapes if sh.has_table][0]
gf.left, gf.top = Inches(3.95), Inches(1.25)
resize_table(gf, [["Partner", "Why"],
                  ["U.S. Army Corps of Engineers", "Built the canals and now builds the restoration projects"],
                  ["South Florida Water Management District", "Runs water levels and the treatment marshes; pays python hunters"],
                  ["National Park Service", "Runs Everglades National Park, its fire program and research"],
                  ["Florida Fish and Wildlife (FWC)", "Python programs, pet amnesty, panther crossings"],
                  ["U.S. Fish and Wildlife Service", "Protects endangered species like the panther"],
                  ["USGS and USDA", "Research, monitoring and biocontrol insects"],
                  ["Seminole and Miccosukee Tribes", "Live in the Everglades and know it well"],
                  ["Nonprofits and universities", "Everglades Foundation, Audubon, UF and FIU: science and funding"]],
             [2.1, 3.45])
for row in gf.table.rows:
    row.height = Inches(0.36)
    for c in row.cells:
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.size = Pt(9)
notes(s, "About 30 seconds.\n"
         "I couldn't do this alone, so these are the partners and why I'd pick each one. The Army Corps of "
         "Engineers built the canals in the first place and now builds the restoration projects. The South Florida "
         "Water Management District runs the water day to day, plus the treatment marshes and the python hunters. "
         "The Park Service runs the park.\n"
         "FWC is the state wildlife agency, so it handles pythons, pet amnesty and panther crossings. The U.S. Fish "
         "and Wildlife Service protects endangered species. USGS and USDA do the research and find the biocontrol "
         "insects. The Seminole and Miccosukee Tribes live in the Everglades and have known it for generations. "
         "Nonprofits and universities add research, volunteers and money.")

# ---------------------------------------------------------------- 18 will it last (three columns)
s = S[17]
fill(shape(s, 108), ["Will it last?"])
headed(shape(s, 109), "Why it should", ["Once the water flows the natural way, the wetland cleans water and builds "
       "soil by itself (Ch 47.4).", "The tools already work: phosphorus is down about 80%, and melaleuca seeds up to "
       "90%."], size=12)
headed(shape(s, 110), "Pushback", ["The cost grew from about $8 billion in 2000 to about $23 billion.",
       "Farm groups may fight over land and phosphorus limits, homeowners worry about flooding, and pythons are "
       "hard to find."], size=12)
headed(shape(s, 111), "Community and economy", ["Safer drinking water for millions and fewer algae blooms on the "
       "coasts.", "Jobs in construction, python removal and tourism. The park gets about 1 million visitors a year.",
       "The costs are taxes and some farmland."], size=12)
notes(s, "About 35 seconds.\n"
         "Is it sustainable? Mostly yes, because it brings back natural processes. Once the water flows the natural "
         "way, the wetland cleans water and builds soil by itself, which is the sustainable development idea from "
         "Chapter 47. And the tools already work: phosphorus is down about 80 percent, and melaleuca seed "
         "production is down up to 90 percent.\n"
         "The pushback: the cost went from about 8 billion dollars in 2000 to about 23 billion. Farm and sugar "
         "groups may fight over giving up land and over stricter phosphorus limits. Homeowners worry about "
         "flooding, pythons are hard to find, and the sea keeps rising no matter what we do.\n"
         "For the community, it means safer drinking water and fewer algae blooms on the coasts, plus jobs in "
         "construction, python removal and tourism. The costs are taxes and some farmland.")

# ---------------------------------------------------------------- 19 timeline (roadmap)
s = S[18]
fill(shape(s, 370), ["Timeline"])
road = [(364, "Year 1: education, more python removal, pet amnesty"),
        (367, "Years 1 to 3: controlled burns, insect releases, eDNA checks"),
        (365, "2029: EAA Reservoir finished"),
        (368, "Years 5 to 10: panther crossings and the first corridor land"),
        (366, "Years 10 to 15: fill old canals, raise the Tamiami Trail"),
        (369, "Years 15 to 30+: finish CERP while peat and tree islands regrow")]
for num, t in road:
    sh = shape(s, num)
    c = sh.left + sh.width // 2
    sh.width = Inches(1.95); sh.left = int(c - sh.width // 2)
    sh.height = Inches(0.62)
    fill(sh, [t], size=9)
notes(s, "About 30 seconds.\n"
         "Realistically this takes more than 30 years. In the first year: education, more python removal and pet "
         "amnesty. Over the next couple of years: controlled burns, insect releases and eDNA monitoring. The EAA "
         "Reservoir is due in 2029.\n"
         "Around years 5 to 10, more panther crossings and the first protected corridor land. By years 10 to 15, "
         "fill old canals and raise more of the Tamiami Trail. After that, finish the rest of the restoration "
         "projects while the peat and tree islands slowly grow back. Python control will probably never fully stop.\n"
         "It's a long time, but the Everglades gives millions of people drinking water, flood protection and jobs. "
         "Thank you.")

# ---------------------------------------------------------------- 20 references (list)
s = S[19]
fill(shape(s, 82), ["References"])
refs = [
    "Dorcas, M. E., Willson, J. D., Reed, R. N., Snow, R. W., Rochford, M. R., Miller, M. A., Meshaka, W. E., Jr., "
    "Andreadis, P. T., Mazzotti, F. J., Romagosa, C. M., & Hart, K. M. (2012). Severe mammal declines coincide with "
    "proliferation of invasive Burmese pythons in Everglades National Park. Proceedings of the National Academy of "
    "Sciences, 109(7), 2418-2422. https://doi.org/10.1073/pnas.1115226109",
    "Florida Fish and Wildlife Conservation Commission. (n.d.). Wildlife crossings. "
    "https://myfwc.com/wildlifehabitats/wildlife/panther/wildlife-crossings/",
    "Florida Museum of Natural History. (2025). Threats to the Everglades. South Florida Aquatic Environments. "
    "https://www.floridamuseum.ufl.edu/southflorida/regions/everglades/threats",
    "Mader, S. S., & Windelspecht, M. (2024). Biology (2024 release, Chapters 44-47). McGraw Hill.",
    "National Park Service. (n.d.). Everglades National Park. https://www.nps.gov/ever/",
    "South Florida Ecosystem Restoration Task Force. (n.d.). Comprehensive Everglades Restoration Plan. "
    "https://www.evergladesrestoration.gov/comprehensive-everglades-restoration-plan",
    "South Florida Water Management District. (n.d.). Water quality improvement. https://www.sfwmd.gov/our-work/wq-stas",
    "U.S. Geological Survey. (n.d.). How have invasive pythons impacted Florida ecosystems? "
    "https://www.usgs.gov/faqs/how-have-invasive-pythons-impacted-florida-ecosystems"]
body = shape(s, 83)
body.left, body.top, body.width, body.height = Inches(4.35), Inches(1.2), Inches(5.4), Inches(4.25)
fill(body, [(3, r) for r in refs], size=8)
ITALIC = {0: "Proceedings of the National Academy of Sciences, 109", 1: "Wildlife crossings", 2: "Threats to the Everglades",
          3: "Biology", 4: "Everglades National Park", 5: "Comprehensive Everglades Restoration Plan",
          6: "Water quality improvement", 7: "How have invasive pythons impacted Florida ecosystems?"}
for i, p in enumerate(body.text_frame.paragraphs):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", str(int(Inches(0.3)))); pPr.set("indent", str(-int(Inches(0.3))))
    p.space_before = Pt(0); p.space_after = Pt(4)
    full = p.runs[0].text; key = ITALIC[i]; a = full.index(key)
    r0 = p.runs[0]
    r0.text = full[:a]
    r1 = copy.deepcopy(r0._r); r0._r.addnext(r1)
    r2 = copy.deepcopy(r0._r); r1.addnext(r2)
    from pptx.text.text import _Run
    R1, R2 = _Run(r1, p), _Run(r2, p)
    R1.text = key; R1.font.italic = True
    R2.text = full[a + len(key):]
textbox(s, 4.35, 4.72, 5.4, 0.5, ["Credits: presentation template Woodville by SlidesCarnival (CC BY license), with "
        "template artwork from Unsplash photographs. Everglades photographs: National Park Service (public domain), via "
        "Wikimedia Commons."], 8, RGBColor(0x3D, 0x6E, 0x7A))
_cr = s.shapes[-1].text_frame.paragraphs[0].runs[0]
_cr.hyperlink.address = "https://www.slidescarnival.com/template/woodville-free-presentation-template/4398"
_cr.font.color.rgb = RGBColor(0x3D, 0x6E, 0x7A); _cr.font.underline = False
notes(s, "A few seconds: \"These are my sources.\"")

# ---------------------------------------------------------------- 3 (new) where the Everglades is
s = MAP
fill(shape(s, 189), ["Where the Everglades is"])
textbox(s, 4.5, 1.12, 5.0, 0.45, "A huge, shallow wetland at the southern tip of Florida. The water moves slowly "
        "south, from the lake to the sea.", 10.5, RGBColor(0x5B, 0x6A, 0x62))
stops = [(191, "Lake Okeechobee", "where the water starts"),
         (192, "The River of Grass", "a sheet of water, miles wide, moving through sawgrass"),
         (193, "Florida Bay", "where the fresh water meets the sea")]
ys = [1.65, 2.98, 4.31]
for (num, head, sub), y in zip(stops, ys):
    bx = shape(s, num)
    bx.top, bx.height = Inches(y), Inches(0.78)
    fill(bx, [(0, head), (0, sub)], color=RGBColor(0x3D, 0x6E, 0x7A))
    ps = bx.text_frame.paragraphs
    for r in ps[0].runs: r.font.size = Pt(17)
    for r in ps[1].runs: r.font.size = Pt(10.5)
for num, y in [(194, 1.65 + 0.78), (195, 2.98 + 0.78)]:
    ln = shape(s, num)
    ln.top, ln.height = Inches(y), Inches(0.55)
    textbox(s, 6.7, y + 0.15, 1.6, 0.28, "flows south", 9, RGBColor(0x5B, 0x6A, 0x62))

# ---------------------------------------------------------------- final pass: sentence titles, short on-screen text
# Assertion-evidence titles; short phrases on screen with each term glossed; no textbook chapter tags,
# so the deck stands on its own. ALL indexes are the 23-slide order in structure_from_template.py.
def tb_starting(slide, start):
    return [sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.startswith(start)][0]

def cells_fill(slide, items, size=12):
    for num, h, b in items:
        headed(shape(slide, num), h, b, size=size)

def calibri(sh):
    for p_ in sh.text_frame.paragraphs:
        for r in p_.runs: r.font.name = "Calibri"

s = ALL[2]
fill(shape(s, 189), ["The Everglades is a slow, wide river"])
fill(tb_starting(s, "A huge"), ["A huge freshwater wetland: shallow water creeps south from the lake, through "
                                "sawgrass, to the sea."], size=10.5)

s = ALL[3]
fill(shape(s, 117), ["Inside: mostly sawgrass marsh"], size=22, color=DARK)
fill(shape(s, 118), ["Sawgrass marsh, cypress swamps, tree islands, and mangroves at the coast",
                     "Subtropical: wet from May to November, dry from December to April",
                     "Everglades National Park: 1.5 million acres at the southern end"], size=13)
calibri(shape(s, 118))

s = ALL[4]
fill(shape(s, 200), ["Abiotic factors: water matters most"])
cells_fill(s, [(201, "Water", "How deep it gets and how long it floods decide what grows"),
               (202, "Climate", "Warm and sunny, with a rainy summer and a dry winter"),
               (203, "Rock and soil", "Limestone under peat, which is dead sawgrass that rots slowly"),
               (205, "Nutrients", "Very little phosphorus; native plants are adapted to that"),
               (206, "Salinity", "Fresh inland, brackish (slightly salty) at the coast, salty in Florida Bay"),
               (207, "Disturbances", "Fire, hurricanes and drought: density-independent, since they hit no "
                                     "matter how crowded a population is")], size=13)

s = ALL[5]
fill(shape(s, 108), ["Plants and animals: who lives here"])
headed(shape(s, 109), "Plants", ["Sawgrass, a sedge (grass-like plant) with saw-toothed edges",
       "Cypress, mangroves, tree islands, pine rocklands, seagrass"], size=13)
headed(shape(s, 110), "Animals", "Wading birds, snail kites, crocodiles, manatees, deer, bobcats, fish and "
       "insects", size=13)
headed(shape(s, 111), "Two important roles", ["Alligator: a keystone species, with an effect far bigger than its "
       "numbers. Gator holes hold water in the dry season.", "Florida panther: a K-strategist, big and slow-breeding "
       "with few young. About 120 to 230 in 2017."], size=13)

s = ALL[6]
fill(shape(s, 101), ["Microbes, protists and fungi feed the system"])
headed(shape(s, 100), "Bacteria and archaea", ["Cyanobacteria in periphyton make food and fix nitrogen",
       "Decomposer bacteria break down dead material", "Sulfate-reducing bacteria turn mercury into methylmercury",
       "Methanogens (archaea) give off methane in the peat"], size=13)
headed(shape(s, 102), "Protists and fungi", ["Diatoms and green algae in periphyton, the base of the food web",
       "Protozoans eat bacteria", "Fungi decompose leaves and wood and form lichens"], size=13)

s = ALL[7]
fill(shape(s, 150), ["Energy moves up the food web"])

s = ALL[9]
fill(shape(s, 117), ["Burmese pythons spread fast"], size=22, color=DARK)
fill(shape(s, 118), ["From Southeast Asia; most likely released or escaped pets",
                     "Few predators, about 50 eggs at a time, eat almost anything",
                     "Numbers grew fast, like exponential growth",
                     "Tens of thousands live in South Florida now"], size=13)
calibri(shape(s, 118))

s = ALL[10]
fill(tb_starting(s, "What the pythons"), ["Mammals crashed after pythons spread"], size=15)

s = ALL[11]   # new: invasive plants (template title + list slide)
fill(shape(s, 82), ["Invasive plants crowd out native ones"])
fill(shape(s, 83), ["Melaleuca: an Australian tree planted in Florida from the late 1800s, partly to dry out wet "
                    "land. It grows into dense forests that replace the marsh.",
                    "Brazilian pepper: a shrub that takes over disturbed land",
                    "Old World climbing fern: smothers tree islands and carries fire up into the treetops",
                    "Native species didn't evolve with these invaders, so they have few defenses"], size=13)

s = ALL[12]   # climate panel: same text, chapter tag removed
pn = shape(s, 125)
fill(pn, [(0, "Salt water is moving in"),
          (1, "Seas have risen about 8 inches since the 1880s and may rise 1 to 4 more feet by 2100."),
          (1, "Salt kills sawgrass roots and the peat collapses. Mangroves like this one move into the marsh."),
          (1, "Salt can reach the Biscayne Aquifer (drinking water), and warmer water brings algae blooms and "
              "stronger storms.")], color=DARK)
for i, p_ in enumerate(pn.text_frame.paragraphs):
    for r in p_.runs:
        r.font.size = Pt(24 if i == 0 else 13); r.font.name = "Cambria" if i == 0 else "Calibri"
    p_.space_after = Pt(6)

s = ALL[13]
fill(shape(s, 82), ["Humans and manufacturing did the most damage"])
fill(shape(s, 83), ["Canals drained it for farms and cities: 1,400+ miles of canals and levees, and over half "
                    "the Everglades gone. Habitat loss is the top cause of extinction.",
                    "Farm fertilizer adds phosphorus, so cattails crowd out sawgrass",
                    "Incinerators and power plants release mercury, which builds up in fish, birds and panthers "
                    "(biomagnification)",
                    "Roads split the habitat, and cars kill panthers"], size=13)

s = ALL[15]
fill(shape(s, 189), ["My plan has three goals"])
fill(tb_starting(s, "Based on"), ["Following three restoration steps: start fast, copy nature, and aim for "
                                  "sustainable development (an ecosystem that keeps itself going)"], size=10.5)

s = ALL[16]
fill(shape(s, 108), ["Goal 1: get the water right"])
headed(shape(s, 109), "Store", "Finish the EAA Reservoir, a huge storage basin on former farmland south of Lake "
       "Okeechobee (due 2029)", size=13)
headed(shape(s, 110), "Clean", "Expand the Stormwater Treatment Areas, built marshes whose plants have cut "
       "phosphorus about 80%", size=13)
headed(shape(s, 111), "Flow", "Lift the Tamiami Trail, a highway that blocks the flow like a dam, onto bridges, "
       "and fill old canals", size=13)

s = ALL[17]   # new: goal 2
fill(shape(s, 108), ["Goal 2: stop the invaders"])
headed(shape(s, 109), "Remove pythons", ["Paid hunters, sniffer dogs and scout snakes (radio-tagged males that "
       "lead trackers to females)", "eDNA tests: traces of snake DNA in the water show where they are",
       "23,000+ removed since 2000"], size=12)
headed(shape(s, 110), "Stop new releases", ["Pet amnesty from FWC (Florida Fish and Wildlife Conservation "
       "Commission): turn in exotic pets with no penalty"], size=12)
headed(shape(s, 111), "Insects vs. melaleuca", ["Weevils and psyllids that eat melaleuca cut its seeds by up to "
       "90%", "This is biological control: using a natural enemy"], size=12)

s = ALL[18]   # new: goal 3
fill(shape(s, 108), ["Goal 3: reconnect the habitat"])
headed(shape(s, 109), "Panther crossings", ["Underpasses and fencing so panthers can cross highways",
       "Protected land that links habitats"], size=13)
headed(shape(s, 110), "Controlled burns", ["Planned fires that copy natural lightning fires and keep woody "
       "invaders down"], size=13)
headed(shape(s, 111), "Education", ["The panther as a flagship species: a loved animal that wins public support",
       "Less lawn fertilizer"], size=13)

s = ALL[19]
fill(shape(s, 150), ["Who I'd work with, and why"])

s = ALL[20]
fill(shape(s, 108), ["The plan can last, but expect pushback"])
headed(shape(s, 109), "Why it would last", ["Natural water flow does the upkeep: plants filter phosphorus, peat "
       "rebuilds, fresh water holds back salt", "It already works: phosphorus down about 80%, melaleuca seeds down "
       "up to 90%"], size=12)
headed(shape(s, 110), "Pushback and costs", ["Cost: about $8 billion in 2000, about $23 billion now",
       "Farm groups and flood worries", "Pythons can't be wiped out, so the spending never ends",
       "Taxes and some farmland"], size=12)
headed(shape(s, 111), "Benefits to the community and economy", ["Safer drinking water and fewer algae blooms",
       "Jobs in construction, python removal and tourism"], size=12)

s = ALL[21]
fill(shape(s, 370), ["This is a 30-year job"])

# ---------------------------------------------------------------- speaker notes = the video script
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_final import SCRIPT
assert len(SCRIPT) == len(ALL)
for sl_, (title_, sec_, paras_) in zip(ALL, SCRIPT):
    notes(sl_, f"About {sec_} seconds.\n" + "\n".join(paras_))

prs.core_properties.title = "Saving the River of Grass: Florida Everglades Conservation Plan"
prs.core_properties.author = ""
prs.save(OUT)
print("saved", OUT, len(prs.slides))
