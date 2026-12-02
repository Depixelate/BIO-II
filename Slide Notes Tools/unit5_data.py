"""Printed-notes data for Unit 5 (Ch 44-47): the same fields as print_notes_data.py, which merges this file in.

Sources: the four decks (Mader Biology 14e, Ch 44-47) and the textbook (Mader, Biology, 2024 Release; book pages
813-897, PDF page = book page + 19). Every correction and caption cites the textbook page or figure it comes from.
"""

CHAPTERS = [44, 45, 46, 47]
CHAPTER_NAMES = {44: "Population Ecology", 45: "Community and Ecosystem Ecology",
                 46: "Major Ecosystems of the Biosphere", 47: "Conservation of Biodiversity"}
# body font of the Unit 5 chapter and unit files (main notes, index, printable quick guides)
FONT_SIZE = 11   # the user's choice (Dec 2) for the main notes, index and printable quick guides; --fit gave 13


def s44(*ns):
    return [(44, n) for n in ns]


def s45(*ns):
    return [(45, n) for n in ns]


def s46(*ns):
    return [(46, n) for n in ns]


def s47(*ns):
    return [(47, n) for n in ns]


# ---------------------------------------------------------------- slides and figures
TEXT_ALT_MATCH = {}
TA_SKIP = {44: {63}, 45: {72}, 46: {60}, 47: {57}}   # the "Accessibility Content" cover slides
CYCLES, FRAMES, FRAME_EXTRA = {}, {}, {}
FIG_SKIP = {}
PRINT_BOTH = set()
FIG_SPLIT = {}
CAPTIONS = {}
PROCESS = {}
CORRECTIONS = {}
TYPO_FIX = {}
SLIDE_TEXT = {}
FIG_FIX = {}
FIG_TEXT = {}

# ---------------------------------------------------------------- lookup pages
TABLES, SEQUENCES, PLOIDY, USES, CLUES = [], [], [], [], []


# ======================================================================== Ch 44
FIG_FIX.update({
    (44, 8): [("Set of 3 panels shows clumped (a), random (b), & uniform (c ) distribution of birds.",
               "Three distribution patterns: a. Clumped: an elephant family. b. Random: daisies grown from windblown "
               "seeds. c. Uniform: nesting coastal birds, each pair defending its nesting site.")],
    (44, 14): [("A) Horizontal axis represents percent of life span ranging from 0 to 100 in increments of 50, while the "
                "vertical axis represents number of survivors ranging from 0 to 1000.The data is as follows: Death "
                "comes early on:",
                "Each graph: number of survivors (y; a log scale: 1,000, 100, 10, 0) against percent of life span (x, "
                "0 to 100). A) The three general curves. Type III, death comes early on:"),
               ("passing through (15, 5).Death unrelated to age:", "passing through (15, 5). Type II, death unrelated "
                                                                     "to age:"),
               ("passing through (50, 50).Death occurs after midpoint:", "passing through (50, 50). Type I, death "
                                                                           "occurs after the midpoint:"),
               ("passing through (90, 500).B) Horizontal axis represents percent of life span ranging from 0 to 100 in "
                "increments of 50, while the vertical axis represents number of survivors ranging from 0 to 1000.The "
                "data is as follows: Curve", "passing through (90, 500). B) Bluegrasses (close to type I): the curve"),
               ("passing through (50, 700).C) Horizontal axis represents percent of life span ranging from 0 to 100 in "
                "increments of 50, while the vertical axis represents number of survivors ranging from 0 to 1000.The "
                "data is as follows: Curve", "passing through (50, 700). C) Lizards (type II, a straight decline): the "
                                             "curve"),
               ("passing through (50, 50).D) Horizontal axis represents percent of life span ranging from 0 to 100 in "
                "increments of 50, while the vertical axis represents number of survivors ranging from 0 to 1 "
                "million.The data is as follows: Curve begins at (0, 1 million)",
                "passing through (50, 50). D) Mosquitoes (type III; the axis starts at 1 million): the curve begins "
                "at (0, 1 million)"),
               ("passing through (15, 5).Note:", "passing through (15, 5). Note:")],
    (44, 18): [("A) The colored petals are visible across the branch of plant.B) Cluster of different colored flowers.",
                "A) Aphids crowded on a plant stem. B) A field of different colored flowers (annual plants).")],
    (44, 20): [("A) The data for generation, population size and number of females is as follows: 0: 10.0: 51: 24.0: "
                "122: 57.6: 28.83: 138.2: 69.14: 331.7: 165.95: 796.1: 398.16: 1910.6: 955.37: 4585.4: 2292.78: "
                "11005.0: 5502.59: 26412.0: 13206.110: 63388.8: 31694.5B) Horizontal axis represents generations "
                "ranging from 0 to 10 in increments of 1, while the vertical axis represents population (in thousands) "
                "ranging from 0 to 70.The data is as follows: With R equals 2.4, curve begins at (0, 0) and ends at "
                "(10, 64), passing through (9, 20), where lag is at (2.5, 0) and exponential growth is at (9.5, 39).",
                "A) Table of population size (and number of females) in each generation: 0: 10 (5); 1: 24 (12); 2: "
                "57.6 (28.8); 3: 138.2 (69.1); 4: 331.7 (165.9); 5: 796.1 (398.1); 6: 1,910.6 (955.3); 7: 4,585.4 "
                "(2,292.7); 8: 11,005 (5,502.5); 9: 26,412 (13,206.1); 10: 63,388.8 (31,694.5). Each generation is 2.4 "
                "times the one before. B) Graph of population (thousands, 0 to 70) against generations (0 to 10), "
                "with R = 2.4: a J-shaped curve, nearly flat in the lag phase, then rising steeply in the exponential "
                "growth phase to about 64,000 at generation 10."),
               ("C) To calculate population size from year to year, use this formula:Nt equals number of females "
                "already present R equals net reproductive rate; and N sub t plus 1 equals population size the "
                "following yearNote: All data is approximate.",
                "C) Formula for population size from year to year: Nt+1 = R × Nt, where Nt = number of females "
                "already present, R = net reproductive rate, and Nt+1 = population size the following year. Note: All "
                "data is approximate.")],
    (44, 22): [("A) Table summarizes growth of yeast cells in laboratory culture data for time, number of individuals "
                "and number of individuals added per 2-hour period as follows: 0: 9.6: 02: 29.0: 19.44: 71.1: 42.16: "
                "174.6: 103.58: 350.7: 176.110: 513.3: 162.612: 594.4: 81.114: 640.8: 46.416: 655.9: 15.118: 661.8: "
                "5.9B) Horizontal axis represents time (in hours) ranging from 0 to 18 in increments of 2, while the "
                "vertical axis represents number of yeast cells (in thousands) ranging from 0 to 700 in increments of "
                "100.The data is as follows: Curve begins at (1, 0) and ends at (18, 600), where lag is at (2.4, 80), "
                "exponential growth is at (6.3, 270), deceleration is at (8.8, 620), stable equilibrium phase is at "
                "(14.9, 600). Note: All data is approximate. C) To calculate population growth as time passes, use "
                "this formula:N over t equals product of r and K minus N whole over K, where N equals population "
                "sizeN over t equals change in population size r equals rate of natural increaseK equals carrying "
                "capacity; and K minus N equals effect of carrying capacity on population growth K.",
                "A) Table: growth of yeast cells in a laboratory culture, counted every 2 hours from 0 to 18 hours. "
                "The number of individuals (N) rises 9.6, 29.0, 71.1, 174.6, 350.7, 513.3, 594.4, 640.8, 655.9, 661.8; "
                "the number added per 2-hour period rises from 0 to a peak of 176.1 (hours 6 to 8), then falls to "
                "5.9. B) Graph of the number of yeast cells (0 to 700) against time (0 to 18 hours): an "
                "S-shaped curve through the lag, exponential growth and deceleration phases to the stable equilibrium "
                "phase, where the number levels off and oscillates slightly. C) Formula for population growth as time "
                "passes: dN/dt = rN (K − N)/K, where N = population size, dN/dt = change in population size, r = rate "
                "of natural increase, K = carrying capacity, and (K − N)/K = the effect of carrying capacity on "
                "population growth. Note: All data is approximate.")],
    (44, 25): [("The horizontal axis represents years ranging from 1910 to 1950 in increments of 10, while the vertical "
                "axis represents number of reindeer ranging from 0 to 2000 in increments of 500.The data is as follows: "
                "Curve begins at 0 in 1910 and ends at 0 in 1950, where exponential growth is pointed at 1400 in 1935 "
                "and decline as a result of sudden resource depletion is pointed at 1800 in 1940.",
                "Number of reindeer (0 to 2,000) from 1910 to 1950: near 0 in 1910, exponential growth through the "
                "1930s to a peak of about 2,000 just before 1940, then a decline as a result of sudden resource "
                "depletion, to near 0 by 1950.")],
    (44, 26): [("The data is as follows: A straight line represents density-independent factors, while an upward "
                "sloping line represents density-dependent factors.",
                "Percent mortality (y) against population density (x). Density-independent factors: a flat line (the "
                "same percentage dies at any density). Density-dependent factors: a line that rises with density.")],
    (44, 28): [("predators.B) High", "predators. B) High")],
    (44, 38): [("Horizontal axis represents years ranging from 1970 to 2050, while the vertical axis represents billions "
                "of people ranging from 0 to 12 in increments of 2.The data is as follows: More-developed "
                "countries:Curve begins in 1970 at 0 and ends in 2050 at 1.7, showing increasing trend after 1950 at "
                "0.6.Less-developed countries:Curve begins in 1970 at 0 and ends in 2050 at 11, showing increasing "
                "trend after 1950 at 3.Lowest growth is marked between 2008 to 2050 at 7.8 while highest growth is "
                "marked between 2008 to 2050 at 10.5Note: All data is approximate.",
                "a. Predicted growth: billions of people (0 to 12) from 1750 to 2050. More-developed countries: a "
                "thin band, rising slowly after 1950 (about 0.6 billion) to about 1.7 billion by 2050. Less-developed "
                "countries: rising steeply after 1950 (about 3 billion) to about 11 billion by 2050. After 2008 the "
                "projection fans out between a lowest-growth and a highest-growth line. b. Lifestyle in a city of an "
                "MDC. c. Lifestyle in an LDC. Note: All data is approximate.")],
    (44, 40): [("More-developed countries (MDCs):Males:Horizontal axis represents population of males (in millions) "
                "ranging from 0 to 300 while the vertical axis represents age (in years) ranging from 0 to 4 through 80 "
                "plus. The data is as follows: Prereproductive: 0 to 4: 355 to 9: 4010 to 14: 4515 to 19: "
                "45Reproductive:20 to 24: 4825 to 29: 4830 to 34: 4935 to 39: 4940 to 44: 48Postreproductive:45 to "
                "49: 47.550 to 54: 3055 to 59: 3060 to 64: 2565 to 69: 2070 to 74: 2075 to 79: 1580 plus: "
                "17Horizontal axis represents population of females (in millions) ranging from 0 to 300 while the "
                "vertical axis represents age (in years) ranging from 0 to 4 through 80 plus. The data is as follows: "
                "Prereproductive:0 to 4: 355 to 9: 4010 to 14: 4515 to 19: 45Reproductive:20 to 24: 4825 to 29: "
                "4830 to 34: 4935 to 39: 4940 to 44: 48Postreproductive:45 to 49: 47.550 to 54: 3055 to 59: 3060 to "
                "64: 2165 to 69: 2570 to 74: 2075 to 79: 1580 plus: 20Less-developed countries (MDCs):Males:"
                "Horizontal axis represents population of males (in millions) ranging from 0 to 300 while the "
                "vertical axis represents age (in years) ranging from 0 to 4 through 80 plus. The data is as follows: "
                "Prereproductive: 0 to 4: 2755 to 9: 27010 to 14: 25015 to 19: 225Reproductive:20 to 24: 22025 to "
                "29: 21030 to 34: 17535 to 39: 15040 to 44: 125Postreproductive:45 to 49: 10050 to 54: 7555 to 59: "
                "5060 to 64: 4065 to 69: 3070 to 74: 2075 to 79: 1080 plus: 7Horizontal axis represents population of "
                "females (in millions) ranging from 0 to 300 while the vertical axis represents age (in years) "
                "ranging from 0 to 4 through 80 plus. The data is as follows: Prereproductive: 0 to 4: 2755 to 9: "
                "27010 to 14: 25015 to 19: 225Reproductive:20 to 24: 22025 to 29: 21030 to 34: 17535 to 39: 15040 "
                "to 44: 125Postreproductive:45 to 49: 10050 to 54: 7555 to 59: 5060 to 64: 4065 to 69: 3070 to 74: "
                "2075 to 79: 1580 plus: 7Note: All data is approximate.",
                "Two age-structure diagrams: millions of males (left) and females (right) in each 5-year age group, "
                "from 0–4 at the bottom to 80+ at the top. a. More-developed countries (MDCs): about 35 to 49 million "
                "per sex in each group up to age 49, then fewer (about 15 to 30 million) in the older groups. The "
                "sides are nearly straight: a stable shape. b. Less-developed countries (LDCs): the youngest group is "
                "the largest (about 275 million per sex aged 0–4), and each older group is smaller (about 125 million "
                "at 40–44, about 7 million at 80+). This is a pyramid: the population will keep growing. Note: All "
                "data is approximate.")],
    (44, 42): [("Population:Horizontal axis represents countries while the vertical axis represents population (in "
                "millions) ranging from 0 to 1500 in increments of 300.The data is as follows: US: 310Canada: "
                "50Mexico: 150China: 1350India: 1210Oil consumption:Horizontal axis represents countries while the "
                "vertical axis represents thousands of barrels per day ranging from 0 to 20000 in increments of "
                "5000.The data is as follows: US: 19000Canada: 2500Mexico: 2000China: 10500India: 3000Coal "
                "consumption:Horizontal axis represents countries while the vertical axis represents quantity of coal "
                "(in million of tons) ranging from 0 to 4500 in increments of 500.The data is as follows: US: "
                "900Canada: 700Mexico: 700China: 4400India: 900Carbon dioxide emissions:Horizontal axis represents "
                "countries while the vertical axis represents quantity of carbon dioxide (in million of metric tons) "
                "ranging from 0 to 9000 in increments of 1000.The data is as follows: US: 4000Canada: 400Mexico: "
                "350China: 8500India: 1900Note: All data is approximate.",
                "Four bar graphs; the U.S. and Canada are MDCs, Mexico, China and India are LDCs. a. Population "
                "(millions): U.S. 310, Canada about 35, Mexico about 120, China 1,350, India 1,210. b. Oil "
                "consumption (thousand barrels per day): U.S. 19,000, Canada 2,500, Mexico 2,000, China 10,500, "
                "India 3,000. c. Coal consumption (million tons): U.S. 900, Canada and Mexico under 50 each, China "
                "4,400, India 900. d. Carbon dioxide emissions (million metric tons): U.S. 4,000, Canada 400, Mexico "
                "350, China 8,500, India 1,900. Note: All data is approximate.")],
    (44, 47): [("A) Human society at present: Non renewable", "A) Human society at present: Nonrenewable"),
               ("B) Sustainable society:Non renewable energy and materials lead to processing and manufacturing which "
                "further leads to",
                "B) Sustainable society: renewable energy and materials lead to processing and manufacturing, which "
                "further leads to")],
})
# the age-structure blocks, described only as "blocks with steps"
FIG_TEXT.update({
    (44, 16): "Each diagram stacks three age groups: prereproductive at the bottom, reproductive in the middle, "
              "postreproductive at the top; the left half is males, the right half females. Increasing population: a "
              "pyramid; the prereproductive group is the largest (the birthrate is higher than the death rate). "
              "Stable population: a bell; the prereproductive and reproductive groups are about the same size, and "
              "the postreproductive group is the smallest. Decreasing population: an urn; the birthrate is below the "
              "death rate, so the prereproductive group is smaller than the reproductive group (the textbook: the "
              "postreproductive group is now the largest) (textbook Fig. 44.5, p. 817).",
})
CAPTIONS.update({
    (44, 10): "Mice, which have many offspring that mature quickly, have a much higher biotic potential than the "
              "rhinoceros, which has one or two offspring per infrequent reproductive event.",
    (44, 18): "Reproduction doesn't always fit the two patterns. a. Aphids reproduce asexually in summer and switch to "
              "sexual reproduction just before winter. b. Annual plants tend to make many seeds per reproductive "
              "event; how many germinate often depends on the environment.",
    (44, 25): "Reindeer released on St. Paul Island, Alaska (25 animals in 1911, no predators) grew exponentially to "
              "about 2,000 by 1938, overgrazed their range, and crashed to 8 by 1950. A boom followed by a crash is "
              "called irruptive (Malthusian) growth (p. 821).",
    (44, 27): "A flash flood, a density-independent factor, kills the same share of a low-density population (3 of 5 "
              "mice, 60%) as of a high-density one (12 of 20, also 60%).",
    (44, 28): "With 100 holes to hide in, 102 mice leave only 2 in the open, and the hawk may catch none (0%); 200 mice "
              "leave 100 in the open, and if it catches half, the predation rate is 50%. The denser the prey, the "
              "larger the share eaten (p. 822).",
    (44, 30): "a. Mouth-brooding frog (South America): the male carries the larvae in his vocal pouch until the "
              "froglets are released. b. Poison arrow frogs (Costa Rica): the tadpoles wiggle onto the parent's back "
              "and are carried to water. c. Midwife toad (Europe): the male carries strings of eggs around his hind "
              "legs and takes them to water when they are ready to hatch.",
    (44, 34): "Dandelions are r-strategists and bears are K-strategists, but most species fall somewhere between the "
              "two extremes.",
    (44, 42): "The MDCs have far smaller populations, but per person the U.S. uses 7.25 times as much oil as China and "
              "3.24 times as much coal as India, and makes 4.2 times as much CO₂ as Mexico. China emits the most CO₂ "
              "in total, but it also has the most people.",
    (44, 47): "a. Most MDC societies today have a “throwaway” mentality: high inputs of energy and materials, a large "
              "output of waste and heat, and minimal recycling. b. A sustainable society would use only renewable "
              "energy, reuse heat and waste materials, and recycle as much as possible.",
})
CORRECTIONS.update({
    (44, 9): "The third factor is the age distribution of the population, especially the number of reproductive "
             "females present. These are limiting factors: a population reaches its biotic potential only when they "
             "are kept to a minimum (p. 816).",
    (44, 17): "Many (not all) insects, such as winter moths, and annual plants, such as zinnias, are semelparous: the "
              "adults stop growing, put all their energy into one reproductive event, then die, leaving eggs or seeds "
              "that survive unfavorable conditions (p. 818).",
    (44, 35): "Over 8.0 billion people now. The number added each year peaked at about 87 million around 1990 and is "
              "now about 83 million (p. 826).",
    (44, 36): "MDC growth has stabilized at about 0.3% a year, but U.S. growth has no end in sight: 0.72% a year, plus "
              "many immigrants (p. 826).",
    (44, 48): "About 10% of the world's energy comes from nuclear power and 63% from fossil fuels (p. 829).",
    (44, 49): "Hydropower makes about 16% of the world's electricity and about 6.3% of U.S. electricity. Brazil, New "
              "Zealand and Switzerland make 50–66% of their electricity with it; Norway, the leading producer, about "
              "90% of its power. The textbook gives no figure for Canada (p. 830).",
    (44, 53): "The price of photovoltaic cells fell from about $100 per watt (early 1970s) to about $1–1.50 (2022) "
              "(p. 831).",
    (44, 59): "Contour and terrace farming reduce erosion and help minimize topsoil loss; rows of trees planted as "
              "“natural fences” around crops prevent topsoil loss due to wind (p. 832).",
})
TYPO_FIX.update({
    (44, 3): [("interactions of organisms among all organisms and their physical environment",
               "interactions of organisms with other organisms and with their physical environment")],
    (44, 56): [("an area of more than", "an area of more than 13,000 km²")],   # the number is a picture on the slide
    (44, 59): [("(“biocontrol).", "(“biocontrol”).")],
})

TABLES += [
    {"ch": 44, "title": "Levels of ecology", "head": ["Level", "What it is (example)"],
     "rows": [
         (["Habitat", "the place where an organism lives"], s44(3)),
         (["Population", "all the individuals of one species in one place at one time"], s44(3, 4)),
         (["Community", "all the populations of different species interacting in an area (a coral reef: algae, "
                        "corals, crustaceans, fishes)"], s44(3, 4)),
         (["Ecosystem", "a community plus its physical (abiotic) environment, such as sunlight"], s44(3, 4)),
         (["Biosphere", "the zones of Earth's soil, water and air where organisms live"], s44(3)),
     ]},
    {"ch": 44, "title": "Distribution patterns", "head": ["Pattern", "Example (why)"],
     "rows": [
         (["Clumped", "an elephant family (social animals live in groups); a species across its whole range"],
          s44(7, 8)),
         (["Random", "daisies or dandelions from windblown seeds"], s44(7, 8)),
         (["Uniform", "nesting coastal birds (each pair defends its nesting site)"], s44(7, 8)),
         (["Not constant", "desert shrubs (creosote bushes): clumped → random → uniform as they mature"], s44(7)),
     ]},
    {"ch": 44, "title": "Survivorship curves", "head": ["Type", "Who dies when", "Examples"],
     "rows": [
         (["Type I", "most survive past the midpoint; death near the end of the life span",
           "large mammals, humans in MDCs (textbook: pumas); bluegrass is close"], s44(13, 14)),
         (["Type II", "a constant death rate, unrelated to age (a straight line)",
           "songbirds, small mammals (textbook: mourning doves); lizards on the slide"], s44(13, 14)),
         (["Type III", "most die very young", "many invertebrates, fishes, most plants; mosquitoes"],
          s44(13, 14)),
     ]},
    {"ch": 44, "title": "Age structure diagrams", "head": ["Shape", "Population", "Why"],
     "rows": [
         (["Pyramid", "increasing (most LDCs: youthful)", "birthrate above the death rate: the prereproductive group is "
                                                         "the largest"], s44(15, 16, 39, 40)),
         (["Bell", "stable (many MDCs)", "prereproductive and reproductive groups about equal"], s44(15, 16, 39)),
         (["Urn", "decreasing", "birthrate below the death rate: fewer prereproductive than reproductive"],
          s44(15, 16)),
     ]},
    {"ch": 44, "title": "Growth models", "slides": s44(17, 19, 20, 21, 22, 23),
     "head": ["", "Exponential", "Logistic"],
     "rows": [
         ["Curve", "J-shaped", "S-shaped (sigmoidal)"],
         ["Phases", "lag, exponential growth", "lag, exponential growth, deceleration, stable equilibrium"],
         ["Limit", "none (unlimited resources)", "carrying capacity (K)"],
         ["Equation", "Nt+1 = R × Nt (R = net reproductive rate)", "dN/dt = rN (K − N)/K"],
         ["Breeding", "discrete generations, one event (semelparity; textbook: mayflies)",
          "repeated reproductive events (iteroparity)"],
         ["Example", "textbook: mayflies (R = 2.4)", "yeast in a lab culture"],
     ]},
    {"ch": 44, "title": "Regulating factors", "slides": s44(24, 26, 27, 28),
     "head": ["", "Density-independent", "Density-dependent"],
     "rows": [
         ["Kind", "usually abiotic: natural disasters (floods, droughts, freezes, fires)",
          "biotic: competition, predation, parasitism (textbook: disease)"],
         ["Effect", "the same percentage dies at any density (a flood kills 60% of 5 or of 20 mice)",
          "the percentage affected rises with density (a hawk finds more of 200 mice)"],
         ["Graph", "flat line", "rising line"],
     ]},
    {"ch": 44, "title": "r- vs K-strategists", "slides": s44(31, 32, 33, 34),
     "head": ["", "r-strategists (opportunistic)", "K-strategists (equilibrium)"],
     "rows": [
         ["Environment", "unstable, unpredictable; density-independent control", "stable, predictable; "
                                                                               "density-dependent control"],
         ["Population", "low relative to K", "near K"],
         ["Offspring", "many, small; little or no care; many die", "few, large; much care; most survive"],
         ["Adults", "small, mature early, short life span", "large, mature late, long life span"],
         ["Strength", "tend to be good dispersers and colonizers", "tend to be strong competitors"],
         ["Examples", "bacteria, some fungi, many insects, rodents, annual plants, dandelions",
          "long-lived plants, birds of prey, large mammals, bears"],
     ]},
    {"ch": 44, "title": "MDCs vs LDCs", "slides": s44(36, 37, 39, 41),
     "head": ["", "More-developed (MDCs)", "Less-developed (LDCs)"],
     "rows": [
         ["Where", "North America, Europe, Japan, Australia", "Latin America, Africa, Asia"],
         ["Growth", "slow; demographic transition done", "rapid"],
         ["Living", "high standard of living", "low standard of living"],
         ["Ages", "stable age structure", "youthful profile (keeps growing)"],
         ["Overpopulation", "from resource consumption", "from population growth"],
     ]},
    {"ch": 44, "title": "Energy sources", "head": ["Source", "How it works; drawbacks"],
     "rows": [
         (["Fossil fuels, nuclear", "nonrenewable; most of today's energy; fossil fuels drive climate change"],
          s44(48)),
         (["Hydropower", "falling water → electricity; large dams harm the environment, small dams are more "
                         "responsible"], s44(49, 50)),
         (["Geothermal", "Earth's internal heat (radioactive decay) makes steam and hot water for heating and "
                         "turbogenerators"], s44(51)),
         (["Wind", "low environmental impact; sell the excess, buy when the wind is short"], s44(52, 54)),
         (["Solar", "collected, converted, stored; passive home heating; photovoltaic cells"], s44(53, 54)),
         (["Hydrogen", "split from water by electrolysis using solar energy; burns cleanly to water; cars"],
          s44(53, 54)),
     ]},
    {"ch": 44, "title": "Farming", "head": ["Practice", "What it does"],
     "rows": [
         (["Modern farming", "few genetic varieties (vulnerable to pathogens); heavy fertilizer, pesticide, water "
                             "and fossil fuel use"], s44(58)),
         (["Polyculture", "several varieties in one field: fewer pests and diseases, less herbicide"], s44(59)),
         (["Crop rotation", "less nitrogen fertilizer"], s44(59)),
         (["Organic farming", "no synthetic pesticides or herbicides; integrated pest management, biocontrol "
                              "(natural predators)"], s44(59)),
         (["Contour, terrace farming", "reduce erosion and topsoil loss"], s44(59)),
         (["Drip irrigation", "saves about 50% of the water; used on less than 1% of irrigated land"], s44(57)),
     ]},
    {"ch": 44, "title": "Look-alikes", "head": ["These", "The difference"],
     "rows": [
         (["population vs community", "one species vs all the species in an area"], s44(3)),
         (["community vs ecosystem", "the living things vs the living things plus the environment"], s44(3)),
         (["habitat vs biosphere", "where one organism lives vs every place life is found"], s44(3)),
         (["density vs distribution", "how many per area vs how they are spread out"], s44(6)),
         (["rate of natural increase vs biotic potential", "actual births minus deaths vs the highest possible "
                                                           "rate"], s44(9)),
         (["r vs R", "rate of natural increase vs net reproductive rate (discrete generations)"], s44(9, 20)),
         (["cohort vs life table", "the group born together vs the record of how many survive"], s44(11)),
         (["type I vs type III survivorship", "most die old vs most die young"], s44(13)),
         (["semelparity vs iteroparity", "one reproductive event vs many"], s44(17)),
         (["exponential vs logistic growth", "J curve, no limit vs S curve, levels off at K"], s44(19, 21)),
         (["deceleration vs stable equilibrium", "growth slows vs births about equal deaths"], s44(21)),
         (["density-independent vs density-dependent", "abiotic, same % killed vs biotic, % rises with "
                                                      "density"], s44(24)),
         (["r-strategist vs K-strategist", "many offspring, no care vs few offspring, much care"], s44(32, 33)),
         (["replacement reproduction vs zero population growth", "two children per couple vs no increase in "
                                                                  "size"], s44(39)),
         (["renewable vs nonrenewable", "not limited (sun, wind) vs limited (land, fossil fuels, minerals)"],
          s44(43)),
         (["contour vs terrace farming", "plowing along the slope's contours vs steplike hills"], s44(59)),
     ]},
]

SEQUENCES += [
    {"ch": 44, "title": "Logistic growth phases", "slides": s44(21, 22),
     "note": "lag (small population, slow growth) → exponential growth (accelerating) → deceleration (resources run "
             "short) → stable equilibrium (births about equal deaths; the size oscillates around K)"},
    {"ch": 44, "title": "Reindeer boom and crash", "slides": s44(25),
     "note": "25 reindeer released on St. Paul Island in 1911, no predators → exponential growth to about 2,000 by "
             "1938 → overgrazing → crash to 8 by 1950 (irruptive growth)"},
    {"ch": 44, "title": "Demographic transition", "slides": s44(36),
     "note": "death rate falls (modern medicine, better conditions) → birthrate falls → growth slows and stabilizes "
             "(MDCs; LDCs are now going through it)"},
    {"ch": 44, "title": "Human population milestones", "slides": s44(35),
     "note": "1 billion (1800) → 2 billion (1930) → 4 billion (1974) → over 8 billion now (textbook; the slide: 7.5); "
             "growth was slow before 1750, then exponential"},
]

USES += [
    {"ch": 44, "title": "", "slides": s44(51, 53, 59, 61), "head": ["Technology", "Use (and why)"],
     "rows": [
         (["Geothermal steam", "home heating and steam-driven turbogenerators (renewable heat)"], s44(51)),
         (["Photovoltaic cells", "electricity from sunlight, used in the building or sold"], s44(53, 54)),
         (["Hydrogen fuel", "fuels cars; burns cleanly, its waste is water"], s44(53)),
         (["Biocontrol", "natural predators reduce pests instead of pesticides"], s44(59)),
         (["Green roofs", "temperature control, food, less rainwater runoff"], s44(61)),
     ]},
]

CLUES += [
    ("Populations and growth", [
        ("study of how organisms interact with each other and the environment", "ecology", s44(3)),
        ("place where an organism lives", "habitat", s44(3)),
        ("all the members of one species in one place at one time", "population", s44(3)),
        ("all the populations of different species in an area", "community", s44(3)),
        ("a community plus its physical environment", "ecosystem", s44(3)),
        ("zones of soil, water and air where life is found", "biosphere", s44(3)),
        ("statistical study of a population", "demography", s44(5)),
        ("number of individuals per unit area", "population density", s44(6)),
        ("pattern of dispersal across an area", "population distribution", s44(6)),
        ("environmental aspects that determine where an organism lives", "limiting factors", s44(6)),
        ("social animals that live in groups", "clumped distribution", s44(7, 8)),
        ("plants from windblown seeds", "random distribution", s44(8)),
        ("birds that each defend a nesting site", "uniform distribution", s44(8)),
        ("births minus deaths per year", "rate of natural increase (r)", s44(9)),
        ("the highest possible rate of natural increase", "biotic potential", s44(9)),
        ("members of a population born at the same time", "cohort", s44(11)),
        ("record of how many in a cohort are still alive", "life table", s44(11, 12)),
        ("probability of surviving to a given age", "survivorship", s44(11)),
        ("most survive until near the end of the life span", "type I survivorship", s44(13)),
        ("a constant death rate, unrelated to age", "type II survivorship", s44(13)),
        ("most die very young (mosquitoes)", "type III survivorship", s44(13, 14)),
        ("proportion of the population in each age group", "age distribution", s44(15)),
        ("one reproductive event, then death", "semelparity", s44(17)),
        ("many reproductive events in a lifetime", "iteroparity", s44(17)),
        ("J-shaped growth curve", "exponential growth", s44(19, 20)),
        ("S-shaped growth curve", "logistic growth", s44(21, 22)),
        ("net reproductive rate in Nt+1 = R × Nt", "R", s44(20)),
        ("slow growth because the population is small", "lag phase", s44(19, 21)),
        ("growth slows down", "deceleration phase", s44(21)),
        ("births and deaths about equal", "stable equilibrium phase", s44(21)),
        ("the most individuals the community can support", "carrying capacity (K)", s44(23)),
        ("the same percentage dies at any density (natural disasters)", "density-independent factor", s44(24, 27)),
        ("the percentage affected rises with density (predation)", "density-dependent factor", s44(24, 28)),
        ("reindeer boom and crash from overgrazing", "density-dependent effect", s44(25)),
    ]),
    ("Life histories and human impact", [
        ("number of births, age at reproduction, life span", "life history", s44(29)),
        ("frogs and toads that carry their eggs or young", "parental care", s44(29, 30)),
        ("many small offspring, no care, good colonizers", "r-strategists (opportunistic species)", s44(32)),
        ("few large offspring, much care, strong competitors", "K-strategists (equilibrium species)", s44(33)),
        ("dandelion / bear", "r-strategist / K-strategist", s44(34)),
        ("time it takes a population to double", "doubling time", s44(35)),
        ("death rate falls, then the birthrate falls", "demographic transition", s44(36)),
        ("slow growth, high standard of living", "more-developed countries (MDCs)", s44(36)),
        ("rapid growth, low standard of living", "less-developed countries (LDCs)", s44(37)),
        ("a large share of the population is young", "youthful profile", s44(39)),
        ("still grows even at replacement reproduction", "more young women entering than leaving the "
                                                         "reproductive years", s44(39)),
        ("no increase in population size", "zero population growth", s44(39)),
        ("population size, consumption per person, pollution", "environmental impact", s44(41)),
        ("overpopulation more obvious in MDCs", "increased resource consumption", s44(41)),
        ("land, fossil fuels, minerals", "nonrenewable resources", s44(43)),
        ("solar and wind energy", "renewable resources", s44(43)),
        ("a model of sustainability that recycles everything", "natural ecosystem", s44(45)),
        ("energy of falling water into electricity", "hydropower", s44(49)),
        ("Earth's internal heat from radioactive decay", "geothermal energy", s44(51)),
        ("collects electrons from a metal and sends them through wires", "photovoltaic (solar) cell", s44(53)),
        ("fuel made from water by electrolysis; burns to water", "hydrogen", s44(53)),
        ("underground reservoirs of fresh water", "aquifers", s44(56)),
        ("settling of the soil as it dries out", "land subsidence", s44(56)),
        ("delivers water to crops, saves about 50%", "drip irrigation", s44(57)),
        ("several crop varieties in one field", "polyculture", s44(59)),
        ("natural predators instead of pesticides", "biocontrol (integrated pest management)", s44(59)),
        ("steplike hills on steep slopes", "terrace farming", s44(59)),
        ("gardens on top of buildings", "green roofs", s44(61)),
        ("the outward spread of cities", "urban sprawl", s44(61)),
    ]),
]


# ======================================================================== Ch 45
FIG_FIX.update({
    (45, 4): [("a. coniferous forest animals: squirrel moose snowshoe hare bear red fox wolf b. tropical rainforest: "
               "kinkajou monkey anteater jaguar tapir bat sloth.",
               "a. Coniferous forest mammals: squirrel, moose, snowshoe hare, bear, red fox, wolf. b. Tropical rain "
               "forest mammals: kinkajou, monkey, anteater, jaguar, tapir, bat, sloth.")],
    (45, 7): [("The horizontal axis represents time while vertical axis represents popular density. The data is as "
               "follows: P. Aurelia grown separately shows a concave down upward sloping curve with trough and crest. "
               "P. caudatum grown separately shows a concave down upward sloping curve. Both species grown together "
               "shows upward sloping and downward sloping curves intersecting each other.",
               "Population density (y) against time (x) for two Paramecium species. P. aurelia grown separately: an "
               "S-shaped (sigmoidal) curve that levels off. P. caudatum grown separately: also an S-shaped curve. "
               "Both species grown together: P. aurelia rises and levels off, while P. caudatum rises a little, then "
               "declines (it dies out).")],
    (45, 9): [("G. fuliginosa exists alone on Crossman Island: Horizontal axis represents beak depth while vertical axis "
               "represents percent of sample ranging from 10 to 50 in increments of 20.The data is as follows: Small: "
               "G. fuliginosa: 29G. fuliginosa: 10G. fuliginosa: 10G. fuliginosa: 36G. fuliginosa: 20Medium: Not "
               "available Large: Not available G. fortis exists alone on Daphne Island:Horizontal axis represents beak "
               "depth while vertical axis represents percent of sample ranging from 10 to 50 in increments of 20.The "
               "data is as follows: Small to medium: G. fortis: 3G. fortis: 11G. fortis: 16G. fortis: 20G. fortis: "
               "10G. fortis: 3Medium: Not available Large: Not available Species coexist on Abingdon, Bindloe, James, "
               "and Jervis Islands:Horizontal axis represents beak depth while vertical axis represents percent of "
               "sample ranging from 10 to 50 in increments of 20.The data is as follows: Small:G. fuliginosa: 13G. "
               "fuliginosa: 30G. fuliginosa: 49G. fuliginosa: 10Medium: G. fortis: 3G. fortis: 20G. fortis: 20G. "
               "fortis: 31G. fortis: 11Large: G. magnirostris: 4G. magnirostris: 7G. magnirostris: 8G. magnirostris: "
               "7G. magnirostris: 12G. magnirostris: 10G. magnirostris: 14G. magnirostris: 5G. magnirostris: 5Note: "
               "All data is approximate.",
               "Three bar graphs of beak depth (small, medium, large) against percent of the sample, for three "
               "ground finches (Geospiza). G. fuliginosa alone on Crossman Island: intermediate beaks, between small "
               "and medium. G. fortis alone on Daphne Island: intermediate beaks too. Where the species coexist "
               "(Abingdon, Bindloe, James and Jervis Islands), G. fuliginosa has small beaks, G. fortis medium beaks "
               "and G. magnirostris large beaks. Note: All data is approximate.")],
    (45, 11): [("The region between high area of competition and low tide is labeled as bolanus, while the region "
                "between low area of competition and high tide is labeled as chthamalus.",
                "The rock from high tide (top) to low tide (bottom). Chthamalus lives from high tide down through the "
                "area of competition; Balanus lives from the area of competition down to low tide.")],
    (45, 14): [("Horizontal axis represents years ranging from 1987 to 2009, while vertical axis ranges from 0 to 5 in "
                "increments of 5 (left) and 0 to 100 in increments of 20 (right).The data is as follows: Snowshoe hares "
                "per ha:Curve begins in 1987 at 0.5 and ends in 2009 at 0.7 showing decreasing trend between 2005 to "
                "2009 at 1.Lynx tracks per 100 kilometer:Curve begins in 1987 at 11 and ends in 2009 at 20 showing "
                "decreasing trend between 2005 to 2009 at 40.",
                "Snowshoe hares per hectare (left axis, 0 to 5) and lynx tracks per 100 km (right axis, 0 to 100), "
                "1987 to 2009, in the boreal forest at Kluane, Yukon. Both populations rise and fall in cycles, with "
                "peaks around 1990, 1998–1999 and 2006. Each lynx peak comes slightly after the hare peak.")],
    (45, 16): [("A) Camouflage:A camouflaged animal across the surface.B) Warning colorization: A yellow and black toad "
                "over green leaf.C) Fright: An insect with eye and false head.",
                "A) Camouflage: a flounder (a fish) blending into the sandy bottom. B) Warning coloration: a yellow "
                "and black poison arrow frog on a green leaf. C) Fright: a lanternfly with an eye and a false head.")],
    (45, 18): [("& bumblebee bee on flower (d).", "& bumblebee on flower (d).")],
    (45, 24): [("A wild cow with bird sitting over its back.",
                "An African cape buffalo with a cattle egret sitting on its back.")],
    (45, 29): [("Set of 4 panels shows stages of primary succession labeled from A through D.",
                "Four stages of primary succession: a. Rock/lichen stage. b. Shrub stage (Dryas plant). c. Low tree "
                "stage. d. High tree stage.")],
    (45, 35): [("micrograph of producers (an ovoid cell bulged at the corners with a circular center) & a tree.",
                "producers: a micrograph of a diatom (an alga) & a tree.")],
    (45, 37): [("worm walking on the branch of a plant", "a caterpillar on a plant branch")],
    (45, 38): [("& a predator carrying a snake.", "& a hawk carrying a snake.")],
    (45, 39): [("micrograph of decomposers (multiple cylindrical organisms) & a mushroom.",
                "decomposers: a micrograph of rod-shaped bacteria & a mushroom.")],
    (45, 41): [("Illustrated solar energy usage by producers, consumers, decomposers and inorganic nutrient pool with "
                "heat and nutrients movement and release of heat.",
                "Solar energy enters the producers and passes on to the consumers and decomposers (energy arrows), "
                "leaving each of them as heat. Nutrients cycle (nutrient arrows) from the inorganic nutrient pool to "
                "the producers, consumers and decomposers, and back to the pool.")],
    (45, 47): [("Herbivores or omnivores:Chipmunks", "Herbivores or omnivores: chipmunks"),
               ("B) Detritus, mice and carnivores die forming fungi and bacteria in detritus, which is eaten by "
                "invertebrates, that are further eaten by carnivorous invertebrate. These are eaten by salamanders "
                "that eat foxes.",
                "B) Detrital food web: dead mice, carnivores and other organisms become detritus, with its fungi and "
                "bacteria, which is eaten by invertebrates (such as earthworms). These are eaten by carnivorous "
                "invertebrates, which are eaten by salamanders; salamanders in turn are food for foxes.")],
    (45, 52): [("relative dry weight of phytoplankton to zooplankton shown.",
                "Inverted pyramid: by relative dry weight, the zooplankton (herbivores) bar is wider than the "
                "phytoplankton (producers) bar under it.")],
    (45, 55): [("oceans.Exchange", "oceans. Exchange"), ("water.Community", "water. Community")],
    (45, 59): [("Human activities exchange carbon in atmosphere: The process of combustion.Natural events that exchange "
                "carbon in atmosphere:The plants, dead organisms and animal wastes turning to fossil fuels, decaying, "
                "runoff, respiration, bicarbonate formation, through ocean; photosynthesis, diffusion and "
                "sedimentation by calcium carbonate.",
                "Purple arrows are human activities, green arrows natural events. CO₂ in the atmosphere is the "
                "exchange pool. Photosynthesis takes CO₂ into plants; respiration returns it. Plants become dead "
                "organisms and animal wastes, which decay (releasing CO₂) or, over a long time, become fossil fuels. "
                "Human activities: the combustion of fossil fuels and the burning of forests add CO₂ to the "
                "atmosphere. In the ocean, CO₂ diffuses into the water and forms bicarbonate (HCO₃⁻); runoff from "
                "land enters too, and carbon in calcium carbonate (CaCO₃) settles out by sedimentation.")],
    (45, 62): [("Human activities that exchange phosphorus in atmosphere: The phosphate mining resulting in phosphates "
                "in soil; sewage treatment plants resulting in phosphates in solution. Natural events that exchange "
                "phosphorus in atmosphere:The mineable rock resulting in sedimentation, geological uplift, plants "
                "resulting in dead organisms and animal wastes and decomposers that add phosphates in soil, weathering "
                "results in phosphates in soil, runoff resulting in phosphates in solution which leads to biota, "
                "leading to detritus and sedimentation.",
                "Purple arrows are human activities, green arrows natural events; no part of this cycle is in the "
                "atmosphere. Human activities: phosphate mining (for fertilizer) adds phosphates to the soil, and "
                "sewage treatment plants add phosphates to the water (in solution). Natural events: weathering of "
                "rock puts phosphates in the soil; plants take them up; dead organisms and animal wastes go to the "
                "decomposers, which return phosphates to the soil. Runoff carries phosphates into the water, where "
                "aquatic biota use them; detritus sinks by sedimentation, and geological uplift brings the sediment "
                "back to land as mineable rock.")],
    (45, 64): [("Human activities that exchange nitrogen in atmosphere: The nitrogen runoff and nitrogen oxides "
                "resulting in formation of nitrates.Natural events that exchange nitrogen in atmosphere:The "
                "nitrogen-fixing bacteria in nodules and soil ammonium, proteins in animals and plants, nitrogen "
                "runoff, denitrifying bacteria, dead organisms and animal waste resulting in decomposers and ammonium "
                "which leads to nitrifying bacteria and plants.",
                "Purple arrows are human activities, green arrows natural events. Natural events: nitrogen-fixing "
                "bacteria in root nodules and in the soil turn N₂ from the atmosphere into ammonium (NH₄⁺); nitrifying "
                "bacteria turn ammonium into nitrates (NO₃⁻); plants take these up and make proteins, which pass to "
                "animals. Dead organisms and animal wastes go to the decomposers, which release ammonium again. "
                "Denitrifying bacteria turn nitrates back into N₂ in the atmosphere. Human activities: nitrogen oxides "
                "(NOx, from burning fossil fuels) and fertilizers add nitrates to the soil, and nitrogen runoff "
                "carries them into the water.")],
    (45, 70): [("The chart reads the following:Compare the energy use of this clothes washer with others before you buy. "
                "This model uses 686 kilowatts per year. Energy use (in kilowatts per year) range of all similar "
                "models: Uses last energy: 177Uses most energy: 1296Cloth washers using more energy cost more to "
                "operate. This mode's estimated yearly operating cost is: 55 dollars (when used with an electric "
                "water heater); and23 dollars (when used with a natural gas water heater).",
                "An Energy Guide label for a clothes washer: compare its energy use with others before you buy. This "
                "model uses 686 kWh (kilowatt-hours) per year; similar models range from 177 (uses least energy) to "
                "1,298 (uses most). Washers that use more energy cost more to operate: this model's estimated yearly "
                "operating cost is $55 with an electric water heater and $23 with a natural gas water heater.")],
})
# the water-cycle slide repeats the chemical-cycling model's description
FIG_TEXT.update({
    (45, 57): "Water vapor (H₂O in the atmosphere) comes from evaporation from the ocean and, on land, from "
              "transpiration from plants and evaporation from soil and lakes. Evaporation from the ocean is greater "
              "than precipitation to the ocean, so the wind carries a net transport of water vapor over the land. "
              "Precipitation over land becomes surface water (lakes, rivers) and groundwater in aquifers, which flow "
              "back to the ocean; some water is held as ice (textbook Fig. 45.21, p. 853).",
})
CAPTIONS.update({
    (45, 4): "Communities differ in composition: narrow-leaved evergreen trees dominate the coniferous forest, "
             "broad-leaved evergreens the tropical rain forest, and the rain forest has more species.",
    (45, 7): "With a fixed amount of food, P. aurelia is the better competitor and P. caudatum dies out: both tried "
             "to use the same resources, which led to competitive exclusion (Gause's experiments, 1930s).",
    (45, 9): "On the same island, the three species' beaks fit small, medium and large seeds. Alone, G. fortis and "
             "G. fuliginosa have the same intermediate beaks, so each can eat seeds of varied sizes.",
    (45, 10): "The five warblers are nearly the same size and all eat spruce caterpillars, but each spends more than "
              "half its time in a different part of the spruce tree, so they avoid direct competition (Robert "
              "MacArthur's study).",
    (45, 11): "Both species live in the area of competition. Above it only Chthamalus, a small barnacle, survives; "
              "below it only Balanus, a large barnacle, survives.",
    (45, 16): "b. The poison arrow frog's bright colors warn predators that it is dangerous to touch. c. The large "
              "false head of the South American lanternfly may startle a predator.",
    (45, 18): "The flower fly (a) and longhorn beetle (b) are Batesian mimics: they look like the yellow jacket wasp "
              "(c) but can't sting. The bumblebee (d) and the yellow jacket wasp are Müllerian mimics: they look "
              "alike, and both sting.",
    (45, 26): "Clark's nutcrackers eat the seeds of whitebark pine trees but also store them in the ground, so they "
              "disperse the seeds (mutualism). Grizzly bears eat the stored seeds, and the seeds germinate only "
              "after fire (p. 844).",
    (45, 27): "A cleaner wrasse in the mouth of a spotted sweetlip, feeding off parasites. Whether this helps the "
              "sweetlip or exploits it is still being investigated.",
    (45, 29): "Primary succession as glaciers retreated from Glacier Bay, Alaska. a. Lichens and mosses invade the "
              "bare rock. b. Small bushes grow in the new soil. c. Fast-growing alder trees add nutrients and water "
              "to the soil. d. Better soil lets a white spruce–western hemlock forest develop.",
    (45, 41): "Chemicals cycle, but energy flows through: as energy transformations repeat, all the energy from the "
              "sun eventually dissipates as heat.",
    (45, 43): "Only about 10% of the food energy a herbivore takes in passes on to carnivores. A large portion goes "
              "to detritus feeders through defecation, excretion and death, and another large portion is used in "
              "cellular respiration.",
    (45, 47): "a. Grazing food web: the tree (an autotroph) is the producer (first trophic level), the animals that "
              "eat it are primary consumers (second level), and the animals that eat them are secondary consumers "
              "(third level). b. Detrital food web: it begins with detritus (the bacteria and fungi of decay and the "
              "remains of dead organisms). Grazing-web animals sometimes eat its members (robins eat earthworms), so "
              "the two webs are linked.",
    (45, 50): "Biomass (g/m²) in a grazing food web in a bog at Silver Springs, Florida. The sharp drop between "
              "producers and herbivores fits the large role of the detrital food web in bogs.",
    (45, 55): "Reservoirs (fossil fuels, minerals in rocks, sediments in oceans) are normally relatively unavailable; "
              "exchange pools (atmosphere, soil, water) are available to the biotic community. When human activities "
              "(purple arrows) move chemicals from reservoirs and pools into the community, pollution can result.",
    (45, 68): "Rain forest destruction is a significant contributor to global climate change.",
})
CORRECTIONS.update({
    (45, 6): "The fundamental niche tends to be larger than the realized niche (p. 837).",
    (45, 8): "The textbook's example of character displacement is the Galápagos finches (45.1.9). Connell's barnacles "
             "on the Scottish coast show competition restricting a niche: the small Chthamalus could live in the "
             "whole intertidal zone (its fundamental niche), but the large Balanus crowds it out of the lower zone, so "
             "its realized niche is the upper zone, where it resists drying out better (p. 838–839).",
    (45, 25): "Whether cleaning symbiosis is mutualism is still being questioned (p. 844).",
    (45, 60): "The gases let solar radiation through but hinder the escape of infrared rays (heat) back into space "
              "(p. 854).",
})
TYPO_FIX.update({
    (45, 51): [("organisms×dry", "organisms × dry")],
    (45, 58): [("C O2", "CO₂")],
    (45, 61): [("Phosphorous from", "Phosphorus from"), ("phosphorous levels", "phosphorus levels")],
    (45, 63): [("N2 (nitrogen)", "N₂ (nitrogen)"), ("NH4+ (ammonium)", "NH₄⁺ (ammonium)")],
    (45, 67): [("C O2", "CO₂")],
})

TABLES += [
    {"ch": 45, "title": "Community and niche terms", "head": ["Term", "Meaning"],
     "rows": [
         (["Species composition (richness)", "the list of species in a community"], s45(3, 5)),
         (["Species diversity", "richness plus relative abundance: more species, more evenly spread = more "
                                "diverse"], s45(3, 5)),
         (["Habitat", "where an organism lives and reproduces"], s45(6)),
         (["Ecological niche", "the role a species plays: how it meets its energy, nutrient and survival needs"],
          s45(6)),
         (["Fundamental niche", "all the abiotic conditions it can survive in when no harmful species are present"],
          s45(6)),
         (["Realized niche", "the conditions it actually lives in, with competitors and predators present "
                             "(smaller)"], s45(6)),
     ]},
    {"ch": 45, "title": "Competition", "head": ["Example", "What it shows"],
     "rows": [
         (["Paramecium aurelia and P. caudatum (Gause)", "together, P. caudatum dies out: competitive exclusion"],
          s45(7, 8)),
         (["Owls and hawks", "same prey, different hunting times (textbook: night vs day): resource partitioning"],
          s45(8)),
         (["Galápagos ground finches", "beaks small, medium, large where they live together: character "
                                       "displacement"], s45(8, 9)),
         (["Five warblers", "each feeds in a different part of the spruce tree: niche specialization"], s45(10)),
         (["Barnacles: Chthamalus, Balanus", "Balanus crowds Chthamalus out of the lower zone: competition limits "
                                             "the realized niche"], s45(8, 11)),
     ]},
    {"ch": 45, "title": "Predators and prey", "head": ["Example", "What happens"],
     "rows": [
         (["Prickly-pear cactus and moth (Australia)", "the moth's caterpillars cut the cactus down; then the moth's "
                                                       "carrying capacity fell with its food"], s45(12)),
         (["Snowshoe hare and Canada lynx", "both populations cycle, the lynx lagging slightly behind; the lynx isn't "
                                            "the only cause"], s45(13, 14)),
         (["Parasitoids", "lay their eggs inside a host, which the larvae feed on"], s45(12)),
     ]},
    {"ch": 45, "title": "Prey defenses", "head": ["Defense", "Example"],
     "rows": [
         (["Camouflage", "blends into the background: flounder"], s45(15, 16)),
         (["Warning coloration", "bright colors warn of danger: poison arrow frog"], s45(15, 16)),
         (["Startle response", "false head with false eyes: South American lanternfly"], s45(15, 16)),
         (["Flocking", "herds jump and confuse a predator: springboks"], s45(15)),
         (["Batesian mimicry", "a harmless mimic: scarlet kingsnake (coral snake); flower fly, longhorn beetle "
                               "(wasp)"], s45(17, 18)),
         (["Müllerian mimicry", "mimics that share the defense: bumblebee and yellow jacket wasp (both sting)"],
          s45(17, 18)),
     ]},
    {"ch": 45, "title": "Symbiosis", "head": ["Type", "Species 1 / 2", "Examples"],
     "rows": [
         (["Parasitism", "benefited / harmed (not killed outright)",
           "heartworms (endoparasite), leeches (ectoparasite)"], s45(20, 21, 22)),
         (["Commensalism", "benefited / no effect", "clownfish in sea anemones; cattle egrets (may be "
                                                   "mutualism)"], s45(20, 23, 24)),
         (["Mutualism", "benefited / benefited", "gut bacteria, plants and pollinators (coevolution), Clark's "
                                                 "nutcrackers, cleaning symbiosis (still questioned)"], s45(20, 25, 26, 27)),
     ]},
    {"ch": 45, "title": "Succession", "slides": s45(28, 29, 30, 31, 32),
     "head": ["", "Primary", "Secondary"],
     "rows": [
         ["Starts on", "bare rock, no soil (glacial retreat, volcanic eruption)", "existing soil, after a "
                                                                                  "disturbance"],
         ["Stages", "lichens, mosses → shrubs → alder → spruce–hemlock forest",
          "grasses → shrubs → shrub/tree mix → trees"],
         ["First to arrive", "pioneer species (the first producers)", "pioneer species"],
     ]},
    {"ch": 45, "title": "Succession models", "head": ["Model", "Idea"],
     "rows": [
         (["Climax community", "succession leads to a mature, stable community set by climate and soil"], s45(31)),
         (["Facilitation", "each stage prepares the way for the next"], s45(31)),
         (["Inhibition", "colonists hold their space until they are damaged or die"], s45(32)),
         (["Tolerance", "many plants colonize at once; chance decides which arrive first"], s45(32)),
     ]},
    {"ch": 45, "title": "Who eats what", "head": ["Group", "Food (examples)"],
     "rows": [
         (["Photoautotrophs", "make food by photosynthesis (land plants, algae, diatoms)"], s45(34, 35)),
         (["Chemoautotrophs", "make food by oxidizing inorganic compounds (bacteria at hydrothermal vents)"],
          s45(34)),
         (["Herbivores", "plants and algae (caterpillars, rabbits)"], s45(36, 37)),
         (["Carnivores", "other animals (snakes, hawks)"], s45(36, 38)),
         (["Omnivores", "plants and animals (birds, chipmunks, mice in the food web)"], s45(36, 45)),
         (["Detritivores", "decomposing organic matter (earthworms)"], s45(36, 46)),
         (["Decomposers", "detritus; release inorganic substances for plants (bacteria, mushrooms)"], s45(36, 39)),
     ]},
    {"ch": 45, "title": "Food webs and pyramids", "head": ["Term", "Meaning"],
     "rows": [
         (["Grazing food web", "begins with a producer (an oak tree)"], s45(44, 45)),
         (["Detrital food web", "begins with detritus; may carry more of a forest's energy"], s45(44, 46)),
         (["Food chain", "a single path of energy flow"], s45(48)),
         (["Trophic level", "all the organisms that feed at the same level"], s45(48)),
         (["10% available to the next level", "of one level's energy; so few top carnivores can be supported"], s45(49)),
         (["Biomass", "number of organisms × dry weight of one"], s45(51)),
         (["Inverted pyramid", "in water, herbivores (zooplankton) outweigh the algae they eat fast"], s45(51, 52)),
     ]},
    {"ch": 45, "title": "Biogeochemical cycles", "head": ["Cycle", "Key steps", "Human effects"],
     "rows": [
         (["Water", "evaporation, condensation, precipitation; groundwater in aquifers; back to the ocean",
           "(textbook: aquifers drawn down faster than they refill)"], s45(56, 57)),
         (["Carbon", "CO₂ in the air is the exchange pool; photosynthesis, respiration; bicarbonate in water",
           "fossil fuel burning, deforestation: more CO₂, greenhouse effect"], s45(58, 59, 60)),
         (["Phosphorus", "uplift, weathering into soil, plants, animals, decay; runoff to water",
           "mining, fertilizer, sewage: eutrophication"], s45(61, 62)),
         (["Nitrogen", "fixation (to ammonium), nitrification (to nitrates), assimilation, denitrification",
           "nitrogen oxides, fertilizer runoff; acid deposition"], s45(63, 64, 65)),
     ]},
    {"ch": 45, "title": "Greenhouse gases", "head": ["Gas", "Main sources (effect)"],
     "rows": [
         (["Carbon dioxide", "fossil fuel burning, deforestation; more than natural cycles can recycle"],
          s45(60, 67, 68)),
         (["Nitrous oxide", "large-scale agriculture, fossil fuels"], s45(66, 67)),
         (["CFCs", "synthetic industrial compounds (also destroy the ozone layer)"], s45(66, 67)),
         (["Methane", "livestock, landfills, agriculture"], s45(66, 67)),
         (["Water vapor", "a contributor too"], s45(66)),
     ]},
    {"ch": 45, "title": "Look-alikes", "head": ["These", "The difference"],
     "rows": [
         (["species richness vs species diversity", "the list of species vs the list plus how many of each"],
          s45(3)),
         (["habitat vs niche", "where it lives vs the role it plays"], s45(6)),
         (["fundamental vs realized niche", "where it could live vs where it does live, with competitors"],
          s45(6)),
         (["competitive exclusion vs resource partitioning", "one species is eliminated vs they divide the "
                                                             "resources"], s45(8)),
         (["resource partitioning vs character displacement", "dividing the resources vs traits diverging where "
                                                              "species live together"], s45(8)),
         (["predator vs parasite vs parasitoid", "eats its prey vs feeds on a host vs lays eggs inside a host"],
          s45(12, 21)),
         (["camouflage vs warning coloration", "hides vs advertises danger"], s45(15)),
         (["Batesian vs Müllerian mimicry", "harmless mimic vs mimics that share the defense"], s45(17)),
         (["parasitism vs commensalism vs mutualism", "+/− vs +/0 vs +/+"], s45(20)),
         (["endoparasite vs ectoparasite", "inside the host vs on it"], s45(21)),
         (["primary vs secondary succession", "no soil vs soil present"], s45(28)),
         (["facilitation vs inhibition vs tolerance", "prepares the way vs blocks vs chance"], s45(31, 32)),
         (["photoautotroph vs chemoautotroph", "light vs inorganic chemicals"], s45(34)),
         (["detritivore vs decomposer", "eats decomposing matter vs breaks down detritus, releasing inorganic "
                                        "nutrients"], s45(36)),
         (["food chain vs food web", "one path vs interconnected paths"], s45(44, 48)),
         (["grazing vs detrital food web", "starts with a producer vs with detritus"], s45(44)),
         (["energy flow vs chemical cycling", "one way, lost as heat vs recycled"], s45(40, 53)),
         (["reservoir vs exchange pool", "normally unavailable vs where organisms get chemicals"], s45(54)),
         (["nitrogen fixation vs nitrification vs denitrification", "N₂ to ammonium vs to nitrates vs nitrates "
                                                                    "to N₂"], s45(63)),
         (["greenhouse effect vs ozone layer", "trapped heat vs the UV shield that CFCs destroy"], s45(60, 67)),
     ]},
]

SEQUENCES += [
    {"ch": 45, "title": "Primary succession (Glacier Bay)", "slides": s45(29),
     "note": "bare rock left by a glacier → lichens and mosses → shrubs (Dryas) → alder trees → white "
             "spruce–western hemlock forest"},
    {"ch": 45, "title": "Secondary succession", "slides": s45(30),
     "note": "grasses → low shrubs → high shrubs → shrub/tree mix → low trees → high trees → climax community"},
    {"ch": 45, "title": "Energy flow", "slides": s45(40, 42, 49),
     "note": "sun → producers (photosynthesis) → herbivores → carnivores, about 10% passed on at each step; the rest "
             "goes to respiration, waste and death, and ends as heat"},
    {"ch": 45, "title": "Water cycle", "slides": s45(56, 57),
     "note": "evaporation from the ocean → condensation into clouds → precipitation → surface water, groundwater, "
             "aquifers → back to the ocean"},
    {"ch": 45, "title": "Nitrogen cycle", "slides": s45(63, 64),
     "note": "N₂ in the air → nitrogen fixation by bacteria (ammonium) → nitrification (nitrates) → assimilation into "
             "plant proteins → animals → decomposers (ammonium) …; denitrification returns N₂ to the air"},
    {"ch": 45, "title": "Phosphorus cycle", "slides": s45(61, 62),
     "note": "ocean sediments → geologic uplift → weathering puts phosphate in the soil → plants → animals → death "
             "and decay return it to the soil; runoff carries some to the water (eutrophication if excessive)"},
]

USES += [
    {"ch": 45, "title": "", "slides": s45(69, 70), "head": ["Change", "Why it helps"],
     "rows": [
         (["ENERGY STAR products", "use less energy (textbook: bulbs can save up to $70 a year)"], s45(69)),
         (["Power-saving features", "less energy used while devices are idle"], s45(69)),
         (["Reduce, reuse, recycle", "less waste and energy use"], s45(69)),
         (["Energy Guide labels", "compare appliances' yearly energy use and cost before buying"], s45(70)),
     ]},
]

CLUES += [
    ("Communities", [
        ("populations of different species interacting in one environment", "community", s45(3)),
        ("the list of species in a community", "species composition (richness)", s45(3, 5)),
        ("richness plus relative abundance", "species diversity", s45(3, 5)),
        ("where an organism lives and reproduces", "habitat", s45(6)),
        ("the role a species plays in its community", "ecological niche", s45(6)),
        ("conditions it could survive in without competitors", "fundamental niche", s45(6)),
        ("conditions it actually lives in, with competitors", "realized niche", s45(6)),
        ("no two species can occupy the same niche indefinitely", "competitive exclusion principle", s45(8)),
        ("dividing resources to decrease competition", "resource partitioning", s45(8)),
        ("traits diverge where species live together", "character displacement", s45(8, 9)),
        ("finches with small, medium and large beaks", "Galápagos ground finches (Geospiza)", s45(9)),
        ("five species feeding in different parts of a spruce", "warblers", s45(10)),
        ("small barnacle of the upper intertidal zone", "Chthamalus", s45(11)),
        ("large barnacle of the lower zone", "Balanus", s45(11)),
        ("lays its eggs inside a host", "parasitoid", s45(12)),
        ("moth introduced to control a cactus", "prickly-pear cactus and moth", s45(12)),
        ("predator–prey cycles in the boreal forest", "snowshoe hare and Canada lynx", s45(13, 14)),
        ("blending into the background", "camouflage", s45(15, 16)),
        ("bright colors that warn of danger", "warning coloration", s45(15, 16)),
        ("false head that startles a predator", "lanternfly", s45(15, 16)),
        ("herd that jumps to confuse predators", "springboks", s45(15)),
        ("harmless mimic of a dangerous species", "Batesian mimicry", s45(17)),
        ("mimics that share the same defense", "Müllerian mimicry", s45(17)),
        ("scarlet kingsnake / coral snake", "Batesian mimic / model", s45(17)),
        ("close association of two species over a long time", "symbiosis", s45(19)),
        ("one benefits, the other is harmed", "parasitism", s45(20, 21)),
        ("parasite inside / on the host", "endoparasite (heartworm) / ectoparasite (leech)", s45(21)),
        ("one benefits, the other unaffected", "commensalism", s45(20, 23)),
        ("fish living among sea anemone tentacles", "clownfish (commensalism)", s45(23)),
        ("birds that eat insects flushed out by cattle", "cattle egrets", s45(23, 24)),
        ("both species benefit", "mutualism", s45(20, 25)),
        ("plants and pollinators adapting to each other", "coevolution", s45(25)),
        ("bird that eats and stores pine seeds", "Clark's nutcracker", s45(26)),
        ("small fish cleaning a large fish's mouth", "cleaning symbiosis", s45(25, 27)),
        ("a series of species replacements in a community", "ecological succession", s45(28)),
        ("succession that starts on bare rock", "primary succession", s45(28, 29)),
        ("succession after a disturbance, with soil present", "secondary succession", s45(28, 30)),
        ("first producers after a disturbance", "pioneer species", s45(28)),
        ("mature, stable end of succession", "climax community", s45(31)),
        ("each stage prepares the way for the next", "facilitation model", s45(31)),
        ("colonists hold their space until they die", "inhibition model", s45(32)),
        ("chance decides which seeds arrive first", "tolerance model", s45(32)),
    ]),
    ("Ecosystems and climate", [
        ("nonliving parts: atmosphere, water, soil", "abiotic components", s45(33)),
        ("make food from inorganic nutrients", "autotrophs (producers)", s45(34)),
        ("make food by oxidizing inorganic compounds", "chemoautotrophs", s45(34)),
        ("need preformed organic nutrients", "heterotrophs (consumers)", s45(36)),
        ("eat both plants and animals", "omnivores", s45(36)),
        ("feed on decomposing organic matter", "detritivores", s45(36)),
        ("release inorganic substances back to plants", "decomposers", s45(36)),
        ("the two fundamental phenomena of every ecosystem", "energy flow and chemical cycling", s45(40)),
        ("where most of the energy ends up", "heat", s45(40, 43)),
        ("interconnecting paths of energy flow", "food web", s45(44)),
        ("food web that begins with detritus", "detrital food web", s45(44, 46)),
        ("food web that begins with an oak tree", "grazing food web", s45(45)),
        ("a single path of energy flow", "food chain", s45(48)),
        ("organisms feeding at the same level", "trophic level", s45(48)),
        ("share of energy passed to the next level", "about 10%", s45(49)),
        ("number of organisms × dry weight", "biomass", s45(51)),
        ("more zooplankton than phytoplankton", "inverted pyramid", s45(52)),
        ("chemical pathways through living and nonliving parts", "biogeochemical cycles", s45(53)),
        ("source normally unavailable to producers", "reservoir", s45(54, 55)),
        ("source organisms take chemicals from", "exchange pool", s45(54, 55)),
        ("amount moved from one component to another per time", "transfer rate", s45(56)),
        ("water vapor cools and falls as rain", "condensation", s45(56)),
        ("CO₂ dissolved in water", "bicarbonate ions", s45(58)),
        ("gases let sunlight in but trap heat", "greenhouse effect", s45(60)),
        ("phosphate overenrichment of waterways", "eutrophication", s45(61)),
        ("bacteria turn N₂ into ammonium", "nitrogen fixation", s45(63)),
        ("production of nitrates", "nitrification", s45(63)),
        ("plants make proteins from ammonium and nitrates", "assimilation", s45(63)),
        ("nitrate back to nitrogen gas", "denitrification", s45(63)),
        ("acids from nitrogen oxides and sulfur dioxide", "acid deposition", s45(65)),
        ("synthetic gases that destroy the ozone layer", "CFCs", s45(67)),
        ("methane sources", "livestock, landfills, agriculture", s45(67)),
        ("label comparing an appliance's energy use", "Energy Guide", s45(70)),
    ]),
]

# ---------------------------------------------------------------- Ch 46
FIG_FIX.update({
    (46, 8): [("During the Winter solstice in December, the Northern Hemisphere tilts away from the sun; During the "
               "Vernal equinox in March, the sun aims directly at the equator; During the Summer solstice in June, the "
               "Northern Hemisphere tilts toward the sun; During the Autumnal equinox in September, the sun aims "
               "directly at the equator.",
               "Winter solstice (December): the Northern Hemisphere tilts away from the sun. Vernal equinox (March): "
               "the sun aims directly at the equator. Summer solstice (June): the Northern Hemisphere tilts toward the "
               "sun. Autumnal equinox (September): the sun aims directly at the equator again.")],
    (46, 9): [("The data is as follows:Westerlies: 60 degrees North (left to right).North east trade winds: 30 degrees "
               "North (right to left).Equatorial doldrums: 0 degrees.Equatorial doldrums: 0 degrees.South east trade "
               "winds: 30 degrees South (right to left).Westerlies: 60 degrees South (left to right)",
               "Circulation cells at the side: ascending moist air cools and loses moisture; descending dry air warms "
               "and retains moisture. At the equator (0°): the equatorial doldrums. Between 0° and 30°N: the northeast "
               "trade winds, blowing from east to west. Between 0° and 30°S: the southeast trade winds, also blowing "
               "from east to west. Between 30° and 60°, north and south: the westerlies, blowing from west to east.")],
    (46, 15): [("The horizontal axis represents mean annual precipitation (in centimeters) ranging from 0 to 450 in "
                "increments of 50, while the vertical axis represents mean annual temperature (in degrees Celsius) "
                "ranging from 30 to negative 15 in increments of 5.The data is as follows:Desert: It ranges within (0, "
                "30), (0, 50), (0, 20), and (50, 20). Semidesert: It ranges within (0, 20), (0, 40), (0, negative 5), "
                "and (25, negative 6). Tundra: It ranges within (0, negative 6), (0, negative 15), (25, negative 6), "
                "(170, 2.5) and (225, 2.5). Taiga: It ranges within (30, 2.5), (25, negative 6), and (175, 2). Shrub, "
                "woodland, grassland: They ranges within (30, 2.5), (80, 2.5), (50, 18), and (130, 18).Temperate "
                "deciduous forest: It ranges within (75, 2.5), (175, 2.5), (140, 18), and (240, 18).Thorn shrub and "
                "savanna: It ranges within (50, 30), (55, 18), (140, 30), and (130, 18).Tropical seasonal forest: It "
                "ranges within (140, 30), (130, 18), (265, 28), and (230, 18).Temperate rain forest: It ranges within "
                "(240, 18), (350, 18), (190, 2.5), and (240, 2.5).Tropical rain forest: It ranges within (260, 28), "
                "(240, 18), (350, 18), and (450, 25).",
                "Each biome is plotted by its mean annual temperature (vertical axis, from −15 °C at the top to 30 °C "
                "at the bottom) and mean annual precipitation (horizontal axis, 0 to 450 cm). Coldest (top): "
                "Arctic-alpine tundra, then taiga where it is a little warmer and wetter. Least rain (the narrow strip "
                "on the left): desert and semidesert. Cold to warm temperate, from less rain to more: shrubland, "
                "woodland and grassland; temperate deciduous forest; temperate rain forest. Tropical (warmest, bottom), "
                "from less rain to more: thorn scrub and savanna; tropical seasonal forest; tropical rain forest, which "
                "reaches about 450 cm.")],
    (46, 16): [("Tropical rain forest: Map shows sea-green colored regions of tropical rain forest across northern parts "
                "of South America, region linking North and South America, central western parts of Africa, southern "
                "borders of India, entire Sri Lanka, eastern regions and islands between Asia and Australia.Tropical "
                "deciduous forest: Map shows sea-green colored regions of eastern South America, region linking north "
                "and south America, central India, southern Asia, southern Africa, and northern Australia.Tropical "
                "grassland (savanna): Map shows yellow colored regions of savanna across north eastern central parts of "
                "South America, and regions of northern South America, central Africa, and northern Australia.Hot "
                "desert: Map shows orange colored regions of desert across south western North America, central and "
                "western parts of South America, northern Africa, southern Africa, entire middle east, and central "
                "Africa.Cold desert: Map shows light brown colored regions of cold desert across central North America, "
                "southern South America, and central and northern Asia. Temperate deciduous forest: Map shows red "
                "colored regions of temperate deciduous forest across north eastern parts of North America, region "
                "linking North and South America, central parts of Europe and western Russia, a small region in middle "
                "east, and parts of north eastern Asia.Taiga and temperate rain forests: Map shows blue colored regions "
                "of taiga and temperate rain forests across central parts of North America stretching from left to "
                "right, central parts of Russia stretching from left to right, and small part of south eastern, south "
                "eastern, and southern central Australia.Tundra: Map shows sea green colored regions of Tundra across "
                "Northwestern North America, Northern North America, outer borders of Greenland, and northern parts of "
                "Russia stretching from left to right.Temperate grassland: Map shows purple colored regions of "
                "temperate deciduous forest across north central parts of North America, eastern South America, "
                "southern regions of Europe stretching from left to right, central Russia stretching from left to "
                "right, a small region in northern middle east, parts of north and south Africa, and parts of west, "
                "central and east Australia.Permafrost or ice: Map shows white with green bordered regions across "
                "central Greenland.",
                "World map of the biomes, with 30°N, the equator and 30°S marked. Tropical rain forest: northern South "
                "America, Central America, west-central Africa, southern India and Sri Lanka, Southeast Asia and its "
                "islands. Tropical deciduous forest: Central America, eastern South America, India, southern Asia, "
                "southern Africa, northern Australia. Tropical grassland (savanna): northern and east-central South "
                "America, central Africa, northern Australia. Hot desert: southwestern North America, western South "
                "America, northern and southern Africa, the Middle East, central Australia. Cold desert: the interior "
                "of western North America, southern South America, central Asia. Temperate deciduous forest: eastern "
                "North America, Europe and western Russia, eastern Asia. Taiga and temperate rain forest: a band across "
                "northern North America and another across northern Europe and Russia, plus small areas in the far "
                "south (Tasmania, New Zealand). Tundra: the far north of North America and Russia, and Greenland's "
                "coasts. Temperate grassland (prairie): central North America, southeastern South America, a band from "
                "southeastern Europe into central Asia, parts of southern Africa and Australia. Permafrost or ice: "
                "Greenland's interior. Mountain ranges are marked separately.")],
    (46, 17): [("The horizontal axis represents increasing latitude, while the vertical axis represents increasing "
                "altitude. As latitude increases and altitude decreases, the biomes occur from top to bottom as: ice, "
                "alpine tundra, montaine, coniferous forest, deciduous forest, tropical forest, temperate deciduous "
                "forest, coniferous forest, tundra and ice.",
                "Increasing latitude runs left to right along the bottom, increasing altitude up the mountain on the "
                "left. Toward the poles (at low altitude): tropical forest, temperate deciduous forest, coniferous "
                "forest, tundra, ice. Up the mountain from the tropical forest at its base: deciduous forest, montane "
                "coniferous forest, alpine tundra, ice. The two sequences match.")],
    (46, 19): [("A) Distribution of Tundra: Choropleth map of the world shows sea green colored regions of Tundra across "
                "Northwestern North America, Northern North America, outer borders of Greenland, and northern parts of "
                "Russia stretching from left to right.B) A large area of land with smaller long multiple water bodies.C) "
                "A Bull caribou standing across a large land.",
                "a. Map: tundra across the far north of North America and Russia, and Greenland's coasts. b. A flat "
                "tundra landscape with many long, narrow pools of water. c. A bull caribou.")],
    (46, 22): [("A) Distribution of taiga biomes: Choropleth map of the world shows blue colored regions of taiga "
                "biomes across central parts of North America stretching from left to right, central parts of Russia "
                "stretching from left to right, and small part of south eastern Australia.B) A large area of land full "
                "of spruce trees.C) A Bull moose standing across a large land with a water body in front.",
                "a. Map: taiga in a band across northern North America and another across northern Europe and Russia "
                "(none in the Southern Hemisphere). b. Spruce trees in the taiga. c. A bull moose at the edge of a "
                "pond.")],
    (46, 26): [("A) Distribution of temperate deciduous forest: Choropleth map of the world shows red colored regions "
                "of temperate deciduous forest across north eastern parts of North America, region linking North and "
                "South America, central parts of Europe and western Russia, a small region in middle east, and parts of "
                "north eastern Asia.B) A large area of land full of trees.C) A bobcat standing on a hill.",
                "a. Map: temperate deciduous forest in eastern North America, Europe and western Russia, a small region "
                "in the Middle East, and eastern Asia. b. A forest of broad-leaved trees. c. A bobcat on a hill.")],
    (46, 29): [("Illustration shows forest floor consisting of ferns, understory consisting of lianas and epiphyte, "
                "and canopy.",
                "Three levels: the forest floor (ferns), the understory (lianas, an epiphyte), and the canopy at the "
                "top.")],
    (46, 30): [("A) Distribution of tropical rain forest:Choropleth map of the world shows sea-green colored regions of "
                "tropical rain forest across northern parts of South America, region linking North and South America, "
                "central western parts of Africa, southern borders of India, entire Sri Lanka, eastern regions and "
                "islands between Asia and Australia.B) A red colored epiphyte over a large plant.C) A jaguar roaming in "
                "a land.",
                "a. Map: tropical rain forest in northern South America, Central America, west-central Africa, southern "
                "India and Sri Lanka, and Southeast Asia and its islands. b. A red epiphyte growing on a broadleaf "
                "evergreen tree. c. A jaguar.")],
    (46, 32): [("A) Distribution of shrubland:Choropleth map of the world shows green colored regions of shrubland "
                "across smaller stripe-like regions of western North America, western South America, northern and "
                "southern Africa, southern Europe, western middle east, and southern Australia.B) A shrubland with "
                "multiple hills and vegetation.C) A roadrunner on the ground.",
                "a. Map: shrubland in narrow strips of western North America, western South America, northern and "
                "southern Africa, southern Europe, the western Middle East and southern Australia. b. Shrubland on "
                "hills (chaparral in California). c. A greater roadrunner on the ground.")],
    (46, 34): [("A) Distribution of temperate grassland:Choropleth map of the world shows purple colored regions of "
                "temperate deciduous forest across north central parts of North America, eastern South America, "
                "southern regions of Europe stretching from left to right, central Russia stretching from left to "
                "right, a small region in northern middle east, parts of north and south Africa, and parts of west, "
                "central and east Australia.B) A grassland with tall grass prairie.C) An American bison in a grassland.",
                "a. Map: temperate grassland in central North America, southeastern South America, a band from "
                "southern Europe across central Russia, a small region in the northern Middle East, parts of Africa, "
                "and parts of Australia. b. A tall-grass prairie. c. An American bison.")],
    (46, 35): [("A) Distribution of savannas:Choropleth map of the world shows yellow colored regions of savanna across "
                "north eastern central parts of South America, and regions of northern South America, central Africa, "
                "and northern Australia.B) Savanna full of acacia trees.C) Multiple mammals across a water body.",
                "a. Map: savanna in northern and east-central South America, central Africa and northern Australia. "
                "b. Savanna with acacia trees. c. Many large mammals at a water hole.")],
    (46, 37): [("A) Distribution of desert:Choropleth map of the world shows orange colored regions of desert across "
                "south western North America, central and western parts of South America, northern Africa, southern "
                "Africa, entire middle east, and central Africa.B) Desert full of pants.C) A kit fox standing on land.",
                "a. Map: desert in southwestern North America, western South America, northern and southern Africa, "
                "the Middle East and central Australia. b. Desert plants. c. A kit fox.")],
    (46, 39): [("Illustration shows stream, river, lake, estuary, open ocean with mangroves, rocky shores, turtle grass "
                "and coral reef.",
                "Water runs from a mountain stream into a river and a lake, then to the estuary and the coast "
                "(mangroves, rocky shores, turtle grass, a coral reef), and on to the open ocean.")],
    (46, 42): [("Set of 2 panels show (a) oligotrophic lake (with clear water), & (b) eutrophic lake (with layer of "
                "green plants over).",
                "a. An oligotrophic lake, with clear water. b. A eutrophic lake, covered by a layer of green plants.")],
    (46, 45): [("Summer stratification: Wind flows with epilimnion of 24 to 25 degree Celsius, thermocline and "
                "hypolimnion of 5 to 8 degree Celsius.Winter stratification: Wind flows with ice layer over the sea, "
                "with temperature of 2 to 3 degree Celsius and most of lake with 4 degree Celsius.Spring overturn:The "
                "wind flows, with circular motions in lake. Fall overturn:The wind flows, with circular motions in "
                "lake.",
                "A yearly cycle of four panels. Summer stratification: the epilimnion on top (24–25 °C), the "
                "thermocline in the middle, the hypolimnion at the bottom (5–8 °C). Fall overturn: with the wind, the "
                "water circulates through the whole lake. Winter stratification: ice on top; the water just under the "
                "ice is 2–3 °C, and most of the lake is 4 °C below it. Spring overturn: with the wind, the water circulates through the "
                "whole lake again.")],
    (46, 52): [("Set of 3 panels shows (a) mudflat with cluster of birds), (b) mangrove swap with plants, & (c ) rocky "
                "shore with multiple starfish.",
                "a. A mudflat with a flock of birds. b. A mangrove swamp. c. A rocky shore with many sea stars.")],
    (46, 56): [("Abyssal Zone (3000 meters to bottom): It includes tripod fish, brittle stars, gulper, sea cucumber "
                "and glass sponges. Bathypelagic Zone (1200 to 3000 meters): It includes sperm whale, hagfish, "
                "anglerfish, deep-sea shrimp and viperfish.Mesopelagic Zone (120 to 1200 meters):It includes giant "
                "squid, midshipman, mackerel, ocean bonito, tuna, prawn and lantern fish. Epipelagic Zone (0 to 120 "
                "meters):It includes sea turtle, barracuda, shark, dolphin, zooplankton, baleen whale, jellyfish, "
                "phytoplankton, dolphin and squid.",
                "Epipelagic zone (0–120 m): phytoplankton, zooplankton, jellyfish, squid, baleen whale, dolphin, "
                "shark, sea turtle, barracuda; ocean bonito and tuna at its lower border. Mesopelagic zone (120–1,200 "
                "m): mackerel, prawns, lantern fish, giant squid, midshipman. Bathypelagic zone (1,200–3,000 m): sperm "
                "whale, hagfish, anglerfish, viperfish, deep-sea shrimp. Abyssal zone (3,000 m to the bottom): tripod "
                "fish, brittle stars, glass sponges, sea cucumber; a gulper at its upper border.")],
    (46, 58): [("Warm currents: The following currents flow around the following areas: Japan Current: Between Asia "
                "and North America. Equatorial countercurrent: Across equator and between Australia and South "
                "America.Gulf Stream: Between North America and Europe; South America and Africa. Cold currents: The "
                "following currents flow around the following areas: West wind drift: Between Australia and "
                "Antarctica; South America and Africa.Humboldt current: Between Antarctica and South America. East "
                "wind drift: Between Antarctica and South America.",
                "World map of currents, warm in red, cold in blue; they circle clockwise in the Northern Hemisphere "
                "and counterclockwise in the Southern. Warm: the Japan Current (from Asia across the Pacific toward "
                "North America); the equatorial countercurrent (along the equator in the Pacific); the Gulf Stream "
                "(along North America's east coast toward Europe). Cold: the west wind drift (around the Southern "
                "Ocean, south of Australia, South America and Africa); the east wind drift (closer to Antarctica); the "
                "Humboldt Current (north along the west coast of South America).")],
})

FIG_TEXT.update({
    (46, 47): "Littoral zone (near the shore): rooted plants and clinging organisms; surface organisms such as the "
              "water strider (Gerris), which stands on the surface film with water-repellent feet. Limnetic zone (the "
              "sunlit open water): phytoplankton, zooplankton and fishes, including the northern pike (Esox lucius), a "
              "top carnivore. Profundal zone (below the light): bottom-dwelling organisms such as crayfishes and "
              "mollusks (also found in the littoral zone). Benthic zone: the bottom sediment. Insect larvae are shown "
              "in the water too (textbook Fig. 46.18, p. 877).",
})

CAPTIONS.update({
    (46, 8): "Because the Earth is a sphere, sunlight striking near the poles is spread over a wider area than at the "
             "equator. The seasons come from the tilt of the Earth's axis as it orbits the sun.",
    (46, 9): "Air rises and sinks as shown because the Earth rotates on its axis. The trade winds blow from the "
             "northeast (Northern Hemisphere) or southeast (Southern Hemisphere) toward the west; the westerlies blow "
             "toward the east.",
    (46, 11): "Winds from the sea rise over a coastal mountain range and release their moisture as they cool on the "
              "windward side. The leeward side gets relatively little rain: it lies in a \"rain shadow.\"",
    (46, 15): "The dashed line encloses a wide range of environments in which either grasses or woody plants can "
              "dominate, depending on the soil type.",
    (46, 17): "Biomes change with altitude just as they do with latitude, because vegetation is partly determined by "
              "temperature. Rainfall matters too, which is one reason grasslands, not forests, are sometimes found at "
              "the base of mountains.",
    (46, 19): "Tundra vegetation is mainly lichens, mosses, grasses and low-growing shrubs. Melting snow forms pools on "
              "the permanently frozen ground. Caribou feed on lichens, grasses and shrubs in summer, then migrate "
              "south for the winter.",
    (46, 22): "The taiga (the word means \"swampland\") spans northern Europe, Asia and North America. Spruce trees "
              "dominate, and moose frequent the ponds.",
    (46, 29): "The canopy has levels of its own, and some organisms spend their whole lives in one level. Lianas "
              "(hanging vines) climb into the canopy, where they produce leaves. Epiphytes are air plants that grow "
              "on the trees but don't parasitize them.",
    (46, 32): "Shrublands such as the California chaparral are subject to raging fires, but the shrubs are adapted to "
              "regrow quickly. Greater roadrunners live in the chaparral.",
    (46, 34): "Tall-grass prairies are seas of grasses dotted by pines and junipers. Bison, once abundant, are being "
              "reintroduced into some areas.",
    (46, 35): "The African savanna varies from grassland to widely spaced shrubs and Acacia trees, and supports a large "
              "assemblage of animal species.",
    (46, 37): "Desert plants are either succulents, which retain moisture, or shrubs with woody stems and small leaves, "
              "which lose little moisture. The kit fox is a desert carnivore.",
    (46, 39): "Precipitation enters in the mountains as snow and rain. Flowing downstream, the water collects nutrients "
              "and pollutants and deposits them in the estuary, which may damage coral reefs.",
    (46, 42): "Eutrophic lakes tend to have large populations of algae and rooted plants, so many decomposers, which "
              "use up much of the oxygen and leave little for fishes.",
    (46, 45): "The temperature profiles of a large oligotrophic lake in a temperate region. During the spring and fall "
              "overturns, the deep waters receive oxygen from the surface waters, and the surface waters receive "
              "inorganic nutrients from the deep waters.",
    (46, 52): "Mudflats are frequented by migrant birds. Mangrove swamps skirt the coasts of many tropical and "
              "subtropical lands. Sea stars and mollusks live in the tidal pools of rocky shores.",
    (46, 56): "The epipelagic, mesopelagic and bathypelagic zones of the open ocean (pelagic division), and the abyssal "
              "zone of the ocean floor (benthic division), each have their own organisms.",
    (46, 58): "Set in motion by the global winds, currents carry warm water to cool latitudes (e.g., the Gulf Stream) "
              "and cool water to warm latitudes (e.g., the Humboldt Current), with a major effect on the world's "
              "climates.",
})

CORRECTIONS.update({
    (46, 51): "The last point is about sandy shores: organisms can't attach to shifting, unstable sand, so nearly all "
              "the permanent residents live underground, in burrows and tubes (ghost crabs, sandworms, clams, sand "
              "dollars; p. 878).",
    (46, 54): "The epipelagic zone lacks the inorganic nutrients of shallow (coastal) waters, which is why it has less "
              "phytoplankton than they do. It still gets enough sunlight to support the most life of the three "
              "pelagic zones (p. 879, 882).",
    (46, 57): "Upwelling: cold offshore winds make cold, nutrient-rich water rise and take the place of the warm, "
              "nutrient-poor water (p. 880–881).",
})

TYPO_FIX.update({
    (46, 3): [("These are in turn influenced by.", "These are in turn influenced by:")],
    (46, 55): [("transfer to each tropic level pollutants", "transfer to each trophic level, pollutants")],
})

# ---------------------------------------------------------------- Ch 47
FIG_FIX.update({
    (47, 10): [("Pie chart shows number of species as: plants: 382000, animals: 1.5 million, fungi: 140000, bacteria "
                "and archaea: 10500 and protists 33100.",
                "Pie chart of described species: animals 1.5 million, plants 382,000, fungi 140,000, protists 33,100, "
                "bacteria and archaea 10,500.")],
    (47, 23): [("A fisherman with cluster of caught fish in the net being moved from the ocean into the dock.",
                "A fisherman unloading a net full of fish from the sea onto the dock.")],
    (47, 32): [("Horizontal axis ranges from 0 to 16, while vertical axis ranges from 1.0 to 3.0 in increments of "
                "0.5.The data is as follows: Curve begins at (1, 1.65) and ends at (16, 2.4), passing through (4, 2.2) "
                "and (8, 2.25).Note: All data is approximate.",
                "Rate of photosynthesis (vertical axis, 1.0 to 3.0) against the number of plant species (horizontal "
                "axis, 0 to 16). The rate rises steeply from about 1.65 with 1 species to about 2.2 with 4 species, "
                "then levels off: about 2.25 with 8 species and 2.4 with 16 (approximate values).")],
    (47, 35): [("The data is given as: habitat loss: 85, exotic species: 50, pollution: 30, overexploitation: 20; and "
                "disease: 4.",
                "a. Threats to wildlife, as the percentage of species affected: habitat loss 85, exotic species 50, "
                "pollution 24, overexploitation 17, disease 3. b. Macaws. c. Wildlife habitat is reduced: roads cut "
                "through the forest, leaving patches of forest and destroyed areas.")],
    (47, 37): [("Set of 2 panels shows a hut across a large land (a), & and an organism with an egg across a land (b).",
                "a. A house and the trees around it overgrown by an introduced vine. b. A mongoose next to a bird's "
                "egg.")],
    (47, 48): [("Set of 2 panels shows fish caught in net and a circular mass with a white center as labeled from A to "
                "B.",
                "a. Fishing by use of a drag net: a net packed with fish. b. The result of drag-net fishing: a bare, "
                "scraped seafloor.")],
    (47, 51): [("Set of 2 panels shows Grizzly bear with its young born (a) & old growth forest with northern spotted "
                "owl (b).",
                "a. A grizzly bear with its cubs. b. An old-growth forest, with a northern spotted owl (inset).")],
    (47, 54): [("Figure shows percentage of habitat patch with area subject to edge effect increasing from 30.55 to "
                "88.8 through 43.75 and 64.",
                "a. Four habitat patches, each with the same depth of edge: as the patch gets smaller, the share of it "
                "subject to the edge effect rises from 30.55% to 43.75%, 64% and 88.8%. b. A nest with a "
                "brown-headed cowbird chick and a yellow warbler chick.")],
})

FIG_TEXT.update({
    (47, 15): "A graph from 1979 to 1989 at Flathead Lake, Montana, with the opossum shrimp introduced in 1981: kokanee "
              "salmon (bars, × 1,000), bald eagles (bars, × 7) and opossum shrimp (line, per m²). The shrimp stay near "
              "zero at first, then shoot up to about 125 per m² in 1986 and fall back to about 25 by 1989. Salmon and "
              "eagles go up and down through 1985 (between about 25 and 120), then crash to near zero by 1987–1989. "
              "Drawings around the graph show the food web: bald eagle, grizzly bear, kokanee salmon, the opossum "
              "shrimp (Mysis relicta) and the zooplankton (textbook Fig. 47.3, p. 885).",
    (47, 45): "a. Mean global temperature change (°C) from 1860 to 2100. The record stays between about −0.5 and 0 °C "
              "until about 1980, then rises. Three projections fan out after 2000; by 2060 they reach about 1.5 °C "
              "(minimum likely increase), 3.0 °C (most probable temperature for a twofold increase in CO₂) and 4.5 °C "
              "(maximum likely increase). b. A bleached, lifeless coral reef (textbook Fig. 47.10, p. 892).",
})

CAPTIONS.update({
    (47, 8): "Each field contributes information that is put together into the large picture.",
    (47, 10): "Insects make up over half of the described species. The total on Earth is estimated at around 8.7 "
              "million species.",
    (47, 15): "Humans introduced the opossum shrimp as prey for the salmon. Instead, the shrimp competed with the salmon "
              "for zooplankton, and the salmon, eagle and bear populations declined.",
    (47, 21): "Ladybugs can be used as a biological control for aphids.",
    (47, 32): "The higher the biodiversity (measured by the number of plant species), the greater the rate of "
              "photosynthesis in an experimental community.",
    (47, 35): "In a study of imperiled U.S. plants and animals, habitat loss was the greatest threat. Macaws of South "
              "American rain forests are endangered for many of the same reasons. In Brazil, road construction opened "
              "up the rain forest to fragmentation, leaving patches of forest and degraded land where wildlife "
              "couldn't live.",
    (47, 37): "Introduced vines such as Japanese honeysuckle have taken over forests and crowded out native plants. "
              "Mongooses were introduced into Hawaii to control rats, but they also prey on native birds.",
    (47, 45): "Mean global temperature is expected to rise because of the greenhouse gases added to the atmosphere. A "
              "rise of only a few degrees causes coral reefs to \"bleach\" and become lifeless; with migration, coral "
              "reefs could move northward.",
    (47, 48): "Alaskan pollock caught by dragging a net along the seafloor, and the seafloor after the net has passed. "
              "Trawling has been called the marine equivalent of clear-cutting a forest.",
    (47, 51): "When particular species are protected, other wildlife benefits. The Greater Yellowstone Ecosystem was "
              "delineated to save grizzly bears, which need a very large habitat; the remaining old-growth forests of "
              "the Pacific Northwest aren't being logged, to save the northern spotted owl.",
    (47, 54): "The smaller the patch, the greater the share of it subject to the edge effect. Cowbirds lay their eggs "
              "in the nests of songbirds such as yellow warblers; the bigger cowbird chick gets most of the food the "
              "warbler parent brings.",
})

CORRECTIONS.update({
    (47, 9): "Newer counts (as of 2022): over 733 animal species and 940 plant species in the United States, and more "
             "than 41,000 species worldwide, are in danger of extinction (p. 884).",
    (47, 10): "Newer counts: over 2.1 million described species, insects over half of them: animals 1.56 million, "
              "plants 403,800, fungi 148,000, protists 33,100, bacteria and archaea 30,000, viruses 3,100 (Fig. 47.2).",
    (47, 18): "The prescription drugs are valued at over $350 billion, and the drugs still to be found in rain forests "
              "at over $200 billion. The textbook's example is quinine, from the bark of the cinchona tree, used to "
              "treat malaria (p. 886).",
    (47, 40): "Sulfur dioxide comes from power plants, nitrogen oxides from automobile exhaust (p. 891).",
    (47, 43): "In the experiment, 20–30% of the exposed young salmon couldn't make the transition (p. 892).",
    (47, 46): "Today over 36,000 species receive some protection, from over 182 countries (p. 893).",
    (47, 49): "Flagship species, not \"flagstone.\" Keystone species are valued for their role in an ecosystem, "
              "flagship species for their appeal; the grizzly bear is both (p. 894).",
})

TYPO_FIX.update({
    (47, 25): [("phosphorous", "phosphorus")],
    (47, 39): [("particularly threatened by.", "particularly threatened by:")],
    (47, 42): [("ozone (O3)", "ozone (O₃)")],
    (47, 44): [("such as C O2,", "such as CO₂,")],
    (47, 50): [("rates maybe approximately", "rates may be approximately")],
    (47, 55): [("subdiscipline of conversation ecology", "subdiscipline of conservation biology")],
})

TABLES += [
    {"ch": 46, "title": "Climate terms", "head": ["Term", "Meaning"],
     "rows": [
         (["Climate vs weather", "the prevailing conditions over a long period vs the conditions over a short "
                                 "period"], s46(3)),
         (["Tropics", "the warm band around the equator (the slide: within about 26.5° N and S)"], s46(4)),
         (["Temperate regions", "north of 23.5°N and south of 23.5°S"], s46(4)),
         (["Seasons", "caused by the tilt of the Earth as it orbits the sun; none at the equator"], s46(4, 8)),
         (["Topography", "the physical features of the land, e.g., mountains"], s46(10)),
         (["Windward side", "the coastal side of a mountain range: rising air cools and drops its rain"], s46(10, 11)),
         (["Leeward side (rain shadow)", "the interior side: descending air absorbs moisture, so it is dry"],
          s46(10, 11)),
         (["Sea breeze", "by day the land warms faster, its air rises and cool ocean air blows in; reversed at "
                         "night"], s46(12)),
         (["Monsoon", "wet ocean winds blow onshore for almost half the year (India, southern Asia)"], s46(13)),
         (["Lake effect", "winter arctic winds pick up moisture over the Great Lakes and drop it as snow "
                          "(Buffalo, NY)"], s46(13)),
     ]},
    {"ch": 46, "title": "Air circulation by latitude", "head": ["Latitude", "Air", "Result"],
     "rows": [
         (["Equator (0°)", "warm, moist air rises (low pressure)", "heavy rain; calm doldrums"], s46(5, 7)),
         (["About 30° N and S", "air cools and sinks; dry air warms (high pressure)",
           "low rainfall: the great deserts; trade winds blow from east to west"], s46(5, 7)),
         (["About 60° N and S", "warmed air rises and cools (low pressure)",
           "high rainfall: great temperate forests"], s46(5)),
         (["30° to 60°", "prevailing westerlies blow from west to east", "wet west coasts (Pacific Northwest)"],
          s46(7)),
         (["Poles", "air descends (high pressure)", "little precipitation; weak polar easterlies nearby"],
          s46(5, 7)),
     ]},
    {"ch": 46, "title": "Land biomes", "slides": s46(18, 21, 23, 24, 27, 31, 33, 36),
     "head": ["Biome", "Climate", "Plants and animals"],
     "rows": [
         ["Tundra", "cold, dark much of the year; about 20 cm rain; permafrost", "no trees; caribou, few "
                                                                               "year-round animals"],
         ["Taiga (coniferous)", "long, cold, snowy winters; warm, humid summers",
          "spruce, pine, fir; mosses, lichens; moose, bears, wolves, beavers"],
         ["Temperate rain forest", "plentiful rain, rich soil (Pacific Northwest)",
          "tallest conifers (coastal redwoods); northern spotted owl"],
         ["Temperate deciduous forest", "moderate; 75–150 cm; well-defined seasons",
          "oak, beech, sycamore, maple (lose leaves in fall); squirrels, turkeys, frogs"],
         ["Tropical rain forest", "warm; over 190 cm; 12 hours of sun a day",
          "canopy, understory, floor; epiphytes; most animals in trees"],
         ["Shrubland (chaparral)", "dry summers, wet winters; fires",
          "short woody shrubs, waxy evergreen leaves; mule deer, roadrunner"],
         ["Temperate grassland", "over 25 cm, too little for trees; cold winters, hot dry summers",
          "grasses (tall-grass prairie); bison; most now farmland"],
         ["Savanna", "cool dry season, hot rainy season", "grasses, few trees (acacia); large mammals"],
         ["Desert", "under 25 cm; around 30°; hot days, cold nights",
          "succulents, thick epidermis; nocturnal or burrowing reptiles, insects; kit fox"],
     ]},
    {"ch": 46, "title": "Biome numbers", "head": ["Biome", "Numbers"],
     "rows": [
         (["Tundra", "about 20 cm of rain a year; 20% of Earth's land"], s46(18)),
         (["Taiga", "about 11% of Earth's landmasses"], s46(21)),
         (["Temperate rain forest", "some trees 800 years old"], s46(23)),
         (["Temperate deciduous forest", "75–150 cm a year; growing season 140–300 days"], s46(24)),
         (["Tropical rain forest", "over 190 cm; about 50% of Earth's biodiversity; 2.4 acres destroyed a second "
                                   "(78 million a year); 137 species lost a day"], s46(27, 28)),
         (["Grassland", "over 25 cm of rain a year"], s46(33)),
         (["Desert", "under 25 cm; nearly 30% of Earth's land"], s46(36)),
     ]},
    {"ch": 46, "title": "Forest layers and soils", "head": ["Term", "Meaning"],
     "rows": [
         (["Canopy", "the top layer, formed by the tallest trees"], s46(25, 27, 29)),
         (["Understory", "the shorter trees below the canopy"], s46(25, 27, 29)),
         (["Humus", "the layer of fallen, decaying leaves that makes deciduous-forest soil fertile"], s46(25)),
         (["Epiphytes", "plants that grow on other plants, usually with roots of their own that absorb moisture and minerals from "
                        "the air (bromeliads, orchids, ferns)"], s46(27, 29, 30)),
         (["Lianas", "woody vines that climb into the canopy"], s46(29)),
         (["Slash-and-burn", "the ash from burned trees feeds crops for a few years; works on a small scale "
                             "only"], s46(28)),
         (["Laterite", "reddish iron and aluminum oxides; bakes brick-hard once the trees are cleared"], s46(28)),
         (["Montane coniferous forest / alpine tundra", "the coniferous forest and tundra of a mountain"],
          s46(14, 17, 20)),
     ]},
    {"ch": 46, "title": "Fresh water", "head": ["Term", "Meaning"],
     "rows": [
         (["Water table", "the layer of water saturating the ground"], s46(38)),
         (["Aquifers", "underground rivers"], s46(38)),
         (["Mountain streams", "cold, low in nutrients and biodiversity (mayflies, trout); warmer and richer "
                               "downstream"], s46(40)),
         (["Oligotrophic lake", "little organic matter, low productivity, clear water"], s46(41, 42)),
         (["Eutrophic lake", "plentiful organic matter, high productivity"], s46(41, 42)),
         (["Eutrophication", "a large input of nutrients in a short time"], s46(41)),
     ]},
    {"ch": 46, "title": "Lake layers and overturn", "head": ["Term", "What happens"],
     "rows": [
         (["Epilimnion", "warm surface layer; phytoplankton release oxygen; becomes nutrient-poor in summer"],
          s46(43, 45)),
         (["Thermocline", "middle layer, cooler than the epilimnion"], s46(43, 45)),
         (["Hypolimnion", "cold bottom layer; detritus decomposes, using up oxygen but releasing nutrients"],
          s46(43, 45)),
         (["Fall overturn", "the surface water becomes cooler than the bottom water, sinks, and mixes the lake "
                            "until the temperature is uniform"], s46(44, 45)),
         (["Spring overturn", "as the ice melts, the cooler top water sinks below the warmer bottom water; the "
                              "lake mixes again"], s46(44, 45)),
     ]},
    {"ch": 46, "title": "Lake life zones", "head": ["Zone", "Where; who lives there"],
     "rows": [
         (["Plankton", "free-drifting microscopic organisms: phytoplankton (algae, producers), zooplankton (eat "
                       "them)"], s46(46)),
         (["Littoral zone", "closest to shore: protozoans, invertebrates, fishes, some reptiles"], s46(46, 47)),
         (["Limnetic zone", "sunlit open water: small fishes eat plankton, larger fish eat them"], s46(46, 47)),
         (["Profundal zone", "below light penetration: feed on debris from above"], s46(46, 47)),
         (["Benthic zone", "the sediment at the bottom: bottom dwellers, decomposers"], s46(46, 47)),
     ]},
    {"ch": 46, "title": "Wetlands and coasts", "head": ["Ecosystem", "Features"],
     "rows": [
         (["Marshes", "often or always flooded; rushes, reeds, grasses; waterfowl; one of the most productive "
                      "ecosystems"], s46(48)),
         (["Swamps", "woody plants or shrubs; American alligator a top predator"], s46(48)),
         (["Bogs", "acidic water, peat, sphagnum moss; rain-fed, nutrient-poor; moose"], s46(48)),
         (["Estuaries", "fresh water meets seawater; nutrient-rich, productive; mudflats, mangrove swamps, "
                        "rocky shores"], s46(50, 52)),
         (["Intertidal zone", "between high- and low-tide marks: barnacles above, brown algae in the middle, "
                              "seaweeds below"], s46(51)),
         (["Coral reefs", "mostly shallow, warm, sunlit tropical water; stony corals with zooxanthellae (mutualism)"],
          s46(53)),
     ]},
    {"ch": 46, "title": "Ocean zones", "head": ["Zone", "Features"],
     "rows": [
         (["Epipelagic", "the sunlit top (0–120 m); fewer nutrients and phytoplankton than coastal waters"],
          s46(54, 56)),
         (["Mesopelagic", "deeper, no light; carnivores; some migrate up to feed at night"], s46(54, 56)),
         (["Bathypelagic", "complete darkness except bioluminescence; carnivores, scavengers"], s46(54, 56)),
         (["Abyssal", "the deepest: high pressure, extreme cold; life depends on sinking debris"], s46(55, 56)),
         (["Hydrothermal vents", "seawater heated to about 350 °C makes hydrogen sulfide, the energy source of "
                                 "chemoautotrophs"], s46(55)),
     ]},
    {"ch": 46, "title": "Ocean currents", "head": ["Current or event", "Effect"],
     "rows": [
         (["Gulf Stream", "warm Caribbean water to the east coast of North America and western Europe"],
          s46(57, 58)),
         (["Humboldt Current", "cold water north along the west coast of South America"], s46(57, 58)),
         (["Upwelling", "cold, nutrient-rich water rises and replaces warm, nutrient-poor water"], s46(57)),
         (["El Niño–Southern Oscillation", "the Humboldt Current stays warm: no upwelling, stagnation, fisheries "
                                           "decline, global climate changes"], s46(57)),
     ]},
    {"ch": 46, "title": "Look-alikes", "head": ["These", "The difference"],
     "rows": [
         (["climate vs weather", "long period vs short period"], s46(3)),
         (["tropics vs temperate regions", "near the equator vs beyond 23.5° N and S"], s46(4)),
         (["windward vs leeward side", "the wet coastal side vs the dry interior side (rain shadow)"], s46(10)),
         (["trade winds vs westerlies vs polar easterlies", "near the equator vs 30°–60°, blowing west to east vs "
                                                             "higher latitudes, east to west"], s46(7)),
         (["monsoon vs lake effect", "onshore ocean winds bring rain in southern Asia vs Great Lakes moisture "
                                     "falls as snow"], s46(13)),
         (["arctic tundra vs alpine tundra", "near the poles vs near mountain peaks"], s46(14, 18)),
         (["taiga vs montane coniferous forest vs temperate rain forest", "the northern band vs on mountains vs "
                                                                         "the wet Pacific coast"], s46(20, 23)),
         (["temperate deciduous forest vs tropical rain forest", "seasons, leaves shed vs warm, very wet, most "
                                                                 "diverse"], s46(24, 27)),
         (["temperate grassland vs savanna", "cold winters, hot dry summers vs cool dry and hot rainy seasons, "
                                             "few trees"], s46(33)),
         (["epiphyte vs liana", "plant growing on another plant vs woody vine"], s46(27, 29)),
         (["oligotrophic vs eutrophic", "few nutrients, low productivity vs many, high"], s46(41)),
         (["epilimnion vs thermocline vs hypolimnion", "warm top vs middle vs cold bottom"], s46(43)),
         (["fall vs spring overturn", "surface water cools and sinks vs ice melts and the top water sinks"],
          s46(44)),
         (["phytoplankton vs zooplankton", "producers (algae) vs tiny animals that eat them"], s46(46)),
         (["littoral vs limnetic vs profundal vs benthic", "shore vs sunlit open water vs below the light vs "
                                                            "bottom sediment"], s46(46)),
         (["marsh vs swamp vs bog", "grasses vs woody plants vs acidic peat and sphagnum"], s46(48)),
         (["estuary vs intertidal zone", "where fresh and salt water mix vs the shore between the tide marks"],
          s46(50, 51)),
         (["epipelagic vs mesopelagic vs bathypelagic vs abyssal", "sunlit vs dark, carnivores vs darkest open "
                                                                    "water vs deep sea floor"], s46(54, 55)),
         (["upwelling vs El Niño", "cold, rich water rises vs it fails to"], s46(57)),
     ]},
]

SEQUENCES += [
    {"ch": 46, "title": "Biomes from the equator to the North Pole", "slides": s46(14, 17),
     "note": "tropical rain forest → temperate deciduous forest → coniferous forest → tundra; the same sequence up a "
             "mountain: deciduous forest → montane coniferous forest → alpine tundra"},
    {"ch": 46, "title": "Rain shadow", "slides": s46(10, 11),
     "note": "moist sea air meets a coastal mountain range → rises and cools on the windward side → rain → the air "
             "descends on the leeward side, absorbing moisture → dry, clear rain shadow"},
    {"ch": 46, "title": "A temperate lake's year", "slides": s46(43, 44, 45),
     "note": "summer stratification (warm epilimnion over the thermocline and cold hypolimnion) → fall overturn "
             "(mixing) → winter stratification (ice on top, 4 °C below) → spring overturn (mixing) → summer again"},
    {"ch": 46, "title": "Water from the mountains to the sea", "slides": s46(38, 39, 40),
     "note": "melting snow at high elevations → cold mountain streams → rivers, lakes and ponds (warmer, more "
             "nutrients) → estuary → ocean; some water sinks into the ground (water table, aquifers)"},
    {"ch": 46, "title": "Slash-and-burn in the tropics", "slides": s46(28),
     "note": "trees cut and burned → the ash feeds crops for several years → iron and aluminum oxides (laterite) "
             "bake brick-hard in the sun → the land won't support crops"},
]

USES += [
    {"ch": 46, "title": "", "slides": s46(49, 50, 57), "head": ["Ecosystem", "Service (why it matters)"],
     "rows": [
         (["Wetlands", "filter water and break down toxic wastes and excess nutrients"], s46(49)),
         (["Wetlands", "absorb storm water and overflow, protecting farms and towns from floods"], s46(49)),
         (["Estuaries", "nursery of the sea: nearly two-thirds of marine fishes and shellfish develop there"],
          s46(50)),
         (["Upwelling", "nutrient-rich water supports fisheries (textbook: Peru and northern Chile)"], s46(57)),
     ]},
]

CLUES += [
    ("Climate and land biomes", [
        ("weather over a long period", "climate", s46(3)),
        ("why there are seasons", "the tilt of the Earth", s46(4, 8)),
        ("calm winds at the equator", "doldrums", s46(7)),
        ("winds that blow west to east between 30° and 60°", "prevailing westerlies", s46(7)),
        ("weak winds at high latitudes, east to west", "polar easterlies", s46(7)),
        ("where the great deserts lie", "about 30° N and S (high pressure)", s46(5, 36)),
        ("the physical features of the land", "topography", s46(10)),
        ("dry side of a coastal mountain range", "leeward side (rain shadow)", s46(10, 11)),
        ("wet ocean winds blow onshore for half the year", "monsoon (India, southern Asia)", s46(13)),
        ("heavy snow in Buffalo, New York", "lake effect", s46(13)),
        ("major terrestrial ecosystem set by climate", "biome", s46(14)),
        ("tundra near a mountain peak", "alpine tundra", s46(14, 17)),
        ("ground that never thaws", "permafrost", s46(18)),
        ("biome with no trees, near the polar seas", "arctic tundra", s46(18)),
        ("northern coniferous forest of spruce, pine and fir", "taiga", s46(21)),
        ("no comparable biome in the Southern Hemisphere", "taiga", s46(21)),
        ("old-growth forest of the Pacific Northwest", "temperate rain forest", s46(23)),
        ("endangered owl of the temperate rain forest", "northern spotted owl", s46(23)),
        ("trees that lose their leaves in fall", "deciduous", s46(24)),
        ("tallest trees form it", "canopy", s46(25, 27)),
        ("decaying leaves that make the soil fertile", "humus", s46(25)),
        ("richest land biome, about 50% of biodiversity", "tropical rain forest", s46(27)),
        ("plants growing on other plants", "epiphytes (bromeliads, orchids)", s46(27)),
        ("woody vines climbing into the canopy", "lianas", s46(29)),
        ("brick-hard reddish soil after clearing", "laterite", s46(28)),
        ("dense California shrubland that needs fire", "chaparral", s46(31)),
        ("too dry for trees, but more than 25 cm of rain", "grassland", s46(33)),
        ("grasses with few trees; cool dry and hot rainy seasons", "savanna", s46(33, 35)),
        ("under 25 cm of rain, hot days and cold nights", "desert", s46(36)),
        ("desert carnivore in the photo", "kit fox", s46(37)),
    ]),
    ("Aquatic ecosystems", [
        ("the layer of water in the ground", "water table", s46(38)),
        ("underground rivers", "aquifers", s46(38)),
        ("cold, nutrient-poor, with mayflies and trout", "mountain streams", s46(40)),
        ("clear lake with little organic matter", "oligotrophic", s46(41, 42)),
        ("lake rich in organic matter", "eutrophic", s46(41, 42)),
        ("large input of nutrients in a short time", "eutrophication", s46(41)),
        ("warm surface layer of a lake", "epilimnion", s46(43)),
        ("cold bottom layer, short of oxygen", "hypolimnion", s46(43)),
        ("middle lake layer", "thermocline", s46(43)),
        ("mixing when the surface water cools", "fall overturn", s46(44)),
        ("mixing when the ice melts", "spring overturn", s46(44)),
        ("photosynthetic algae drifting in the water", "phytoplankton", s46(46)),
        ("lake zone closest to shore", "littoral zone", s46(46)),
        ("sunlit open water of a lake", "limnetic zone", s46(46)),
        ("lake zone below light penetration", "profundal zone", s46(46)),
        ("sediment at the soil-water interface", "benthic zone", s46(46)),
        ("wetland of rushes, reeds and grasses", "marsh", s46(48)),
        ("wetland dominated by woody plants", "swamp", s46(48)),
        ("acidic wetland with peat and sphagnum", "bog", s46(48)),
        ("top predator in many swamps", "American alligator", s46(48)),
        ("where fresh water and seawater mix", "estuary", s46(50)),
        ("nursery of the sea", "estuaries", s46(50)),
        ("between the high- and low-tide marks", "intertidal zone", s46(51)),
        ("algae living in corals", "zooxanthellae", s46(53)),
        ("sunlit zone of the open ocean", "epipelagic zone", s46(54)),
        ("darkness except bioluminescent light", "bathypelagic zone", s46(54)),
        ("deepest ocean zone, fed by sinking debris", "abyssal zone", s46(55)),
        ("seawater heated to about 350 °C", "hydrothermal vents", s46(55)),
        ("pollutants concentrate up the food web", "biomagnification", s46(55)),
        ("warms western Europe", "Gulf Stream", s46(57)),
        ("cold current along western South America", "Humboldt Current", s46(57)),
        ("cold, nutrient-rich water rises", "upwelling", s46(57)),
        ("upwelling fails and fisheries decline", "El Niño–Southern Oscillation", s46(57)),
    ]),
]

TABLES += [
    {"ch": 47, "title": "Conservation terms", "head": ["Term", "Meaning"],
     "rows": [
         (["Conservation biology", "studies biodiversity to conserve natural resources for this and future "
                                   "generations; science plus its application"], s47(5, 6)),
         (["Biodiversity", "the variety of life on Earth (about 8.7 million species, not counting bacteria or "
                           "viruses)"], s47(5, 9)),
         (["Bioinformatics", "collecting and analyzing biological information and making it available by "
                             "computer"], s47(7)),
         (["Endangered species", "in peril of immediate extinction throughout all or most of its range"], s47(9)),
         (["Threatened species", "likely to become endangered in the near future"], s47(9)),
         (["Biodiversity hotspots", "small areas with many species: about 44% of higher plants and 35% of land "
                                    "vertebrates on 1.4% of the land"], s47(16, 49)),
     ]},
    {"ch": 47, "title": "Three levels of biodiversity", "head": ["Level", "What it is (example)"],
     "rows": [
         (["Genetic diversity", "variation within a population; small, isolated populations are more likely to go "
                                "extinct"], s47(11, 12)),
         (["Community diversity", "depends on how species interact; save key species and the whole community "
                                  "(opossum shrimp at Flathead Lake)"], s47(11, 13, 15)),
         (["Landscape diversity", "interactions among a group of ecosystems (mountains, rivers, grasslands); hurt "
                                  "by fragmentation"], s47(11, 14)),
     ]},
    {"ch": 47, "title": "Direct values", "head": ["Value", "Examples"],
     "rows": [
         (["Medicinal", "most U.S. prescription drugs came from living organisms; rosy periwinkle (leukemia, "
                        "Hodgkin's disease); nine-banded armadillo (research)"], s47(17, 18, 19)),
         (["Agricultural", "wheat, corn and rice from wild plants; pollinators (honeybees, lesser long-nosed bat); "
                           "natural predators of pests (ladybugs)"], s47(17, 20, 21)),
         (["Consumptive use", "wild fish and seafood; wild fruits, vegetables, skins, fibers, beeswax, seaweed"],
          s47(17, 22, 23)),
     ]},
    {"ch": 47, "title": "Indirect values", "head": ["Service", "What ecosystems do"],
     "rows": [
         (["Biogeochemical cycles", "supply fresh water, remove CO₂, take up excess soil nitrogen, provide "
                                    "phosphate"], s47(24, 25)),
         (["Waste recycling", "decomposers turn wastes into inorganic nutrients; communities break down heavy "
                              "metals and pesticides"], s47(24, 26)),
         (["Provision of fresh water", "the water cycle; forests soak up rain and release it slowly, reducing "
                                       "floods"], s47(24, 27)),
         (["Prevention of soil erosion", "intact ecosystems hold the soil; deforestation brings silt"],
          s47(24, 28)),
         (["Regulation of climate", "shade trees cut energy bills 10–20%; forests take up CO₂"], s47(24, 29)),
         (["Ecotourism", "people pay to visit nature (Florida: $67 billion a year); tours beat logging"],
          s47(24, 30)),
     ]},
    {"ch": 47, "title": "Causes of extinction", "head": ["Cause", "Share of imperiled U.S. species; examples"],
     "rows": [
         (["Habitat loss", "85%; tropical rain forests, coral reefs (60% destroyed or nearly)"], s47(33, 34, 35)),
         (["Exotic species", "50%; lionfish, myrtle tree, brown tree snake, opossum shrimp"], s47(33, 36, 38)),
         (["Pollution", "24%; acid deposition, eutrophication, ozone depletion, organic chemicals"],
          s47(33, 39)),
         (["Overexploitation", "17%; poaching (tigers), overfishing"], s47(33, 46, 47)),
         (["Disease", "3%"], s47(33)),
     ]},
    {"ch": 47, "title": "Exotic species", "head": ["Species", "Where; harm"],
     "rows": [
         (["Lionfish", "dumped into the Atlantic around 1985; no predators there; eats over 50 kinds of fish; "
                       "reduces coral reef biodiversity"], s47(3, 4)),
         (["Opossum shrimp", "introduced as salmon food; ate their zooplankton instead; salmon, eagles, bears "
                             "declined"], s47(15)),
         (["Myrtle tree", "introduced to the Hawaiian Islands"], s47(38)),
         (["Brown tree snake", "introduced to Pacific Ocean islands"], s47(38)),
         (["Mongoose", "(textbook) introduced into Hawaii against rats; also preys on native birds"], s47(37)),
     ]},
    {"ch": 47, "title": "Pollution", "head": ["Pollutant", "Source; effect"],
     "rows": [
         (["Acid deposition", "sulfur dioxide and nitrogen oxides form acids; weakens trees, kills invertebrates "
                              "and decomposers; lifeless lakes"], s47(39, 40)),
         (["Eutrophication", "excess nutrients (farms, lawns, sewage) → algal bloom → decomposers use up oxygen → "
                             "fish die"], s47(39, 41)),
         (["Ozone depletion", "chlorine from CFCs (Freon) destroys the ozone that blocks UV; harms crops, trees, "
                              "plankton, immune systems"], s47(39, 42)),
         (["Organic chemicals", "nonylphenols mimic hormones; young salmon can't adjust to salt water"],
          s47(39, 43)),
         (["Climate change", "greenhouse gases (CO₂) trap heat; climates shift toward the poles; coral "
                             "bleaching"], s47(44, 45)),
     ]},
    {"ch": 47, "title": "Overexploitation", "head": ["Example", "Facts"],
     "rows": [
         (["Positive feedback cycle", "the fewer left, the more each is worth, the more incentive to take them"],
          s47(46)),
         (["Wildlife trade", "about $20 billion a year, $8 billion of it illegal"], s47(46)),
         (["CITES (1973)", "keeps international trade from threatening species' survival"], s47(46)),
         (["Tigers", "Siberian tiger worth over $500,000; Bengal tiger fur up to $100,000"], s47(47)),
         (["Purse-seine fishing", "a huge net surrounds a school of tuna; dolphins die in it"], s47(47)),
         (["Trawling", "nets dragged along the seafloor for bottom-dwelling fish; devastates the sea bottom"],
          s47(47, 48)),
     ]},
    {"ch": 47, "title": "Conservation techniques", "head": ["Idea", "Meaning (example)"],
     "rows": [
         (["Keystone species", "influences the viability of a community; its loss brings more extinctions "
                               "(grizzly bear)"], s47(49, 51)),
         (["Flagship species", "charismatic, moves the public to act (monarch butterflies, lions, tigers, "
                               "dolphins, pandas)"], s47(49)),
         (["Metapopulation", "a large population split into small isolated ones by habitat fragmentation"],
          s47(50)),
         (["Source population", "stable or growing; birthrate likely above the death rate"], s47(50)),
         (["Sink population", "moved to a poorer habitat; births equal to or below deaths"], s47(50)),
         (["Landscape preservation", "save the connected ecosystems of an animal's whole range (grizzly); helps "
                                     "other wildlife too"], s47(52)),
         (["Edge effect", "edge habitat differs from the interior: brighter, warmer, drier, windier"],
          s47(53, 54)),
         (["Restoration ecology", "returns ecosystems to their natural state"], s47(55)),
     ]},
    {"ch": 47, "title": "Restoration principles", "head": ["Principle", "Why"],
     "rows": [
         (["Begin as soon as possible", "before the remaining fragments of habitat are lost"], s47(55)),
         (["Mimic natural processes", "use biological techniques once the natural history is understood"],
          s47(55)),
         (["Sustainable development", "the ecosystem sustains itself while still serving humans"], s47(55)),
     ]},
    {"ch": 47, "title": "Look-alikes", "head": ["These", "The difference"],
     "rows": [
         (["endangered vs threatened", "in peril of immediate extinction vs likely to become endangered"],
          s47(9)),
         (["genetic vs community vs landscape diversity", "within a population vs among interacting species vs "
                                                          "among ecosystems"], s47(11)),
         (["direct vs indirect value", "measurable economic value vs services without one"], s47(17, 24)),
         (["medicinal vs agricultural vs consumptive use value", "drugs vs crops, pollinators, pest control vs "
                                                                 "wild products harvested"], s47(17)),
         (["exotic vs native species", "introduced into a new ecosystem vs adapted there"], s47(36, 38)),
         (["acid deposition vs eutrophication", "acids from SO₂ and NOx vs excess nutrients feeding algae"],
          s47(40, 41)),
         (["ozone depletion vs climate change", "CFCs thin the UV shield vs greenhouse gases trap heat"],
          s47(42, 44)),
         (["overexploitation vs habitat loss", "taking too many individuals vs destroying where they live"],
          s47(33, 46)),
         (["keystone vs flagship species", "matters for its role vs for its appeal"], s47(49)),
         (["source vs sink population", "births likely above deaths vs births equal to or below deaths"], s47(50)),
         (["metapopulation vs population", "split into isolated subpopulations vs one group"], s47(50)),
         (["landscape vs edge", "a group of interacting ecosystems vs a transition between habitats"],
          s47(14, 53)),
         (["conservation biology vs restoration ecology", "the whole field vs its subdiscipline that restores "
                                                          "ecosystems"], s47(5, 55)),
     ]},
]

SEQUENCES += [
    {"ch": 47, "title": "Lionfish invasion", "slides": s47(3),
     "note": "native top predator → kept in aquariums → dumped into the Atlantic around 1985 → no predators → by 2000 "
             "one of the predominant Caribbean predators → coral reef biodiversity falls"},
    {"ch": 47, "title": "Opossum shrimp at Flathead Lake", "slides": s47(15),
     "note": "shrimp introduced as salmon food (1981) → shrimp eat the zooplankton the salmon need → kokanee salmon "
             "crash → bald eagles and grizzly bears lose food and decline"},
    {"ch": 47, "title": "Eutrophication", "slides": s47(41),
     "note": "excess nutrients run off → algal bloom → the algae die → decomposers break them down, using up oxygen "
             "→ fish and other organisms die"},
    {"ch": 47, "title": "Habitat loss in the rain forest", "slides": s47(35),
     "note": "roads cut through the forest → patches of forest → destroyed areas where wildlife can't live"},
    {"ch": 47, "title": "Overexploitation spiral", "slides": s47(46),
     "note": "fewer individuals → each more valuable → more incentive to capture the rest → even fewer"},
]

USES += [
    {"ch": 47, "title": "", "slides": s47(18, 19, 20, 21, 29, 30), "head": ["Species or service", "Use (why it "
                                                                                                    "matters)"],
     "rows": [
         (["Rosy periwinkle", "drugs against leukemia and Hodgkin's disease; raised children's survival"],
          s47(18, 19)),
         (["Nine-banded armadillo", "medical research"], s47(19)),
         (["Honeybees", "pollinate $15 billion of U.S. crops a year (over 130 fruits and vegetables)"], s47(20)),
         (["Lesser long-nosed bat", "pollinates agricultural and other plants"], s47(21)),
         (["Ladybugs", "biological control of agricultural pests"], s47(21)),
         (["Shade trees", "placed near a home, cut energy bills 10–20%"], s47(29)),
         (["Ecotours", "guided forest tours earn more than destroying the forest"], s47(30)),
     ]},
]

CLUES += [
    ("Biodiversity and its value", [
        ("venomous reef fish invading the Caribbean", "lionfish", s47(3)),
        ("field that studies biodiversity to conserve it", "conservation biology", s47(5)),
        ("computer collection and analysis of biological data", "bioinformatics", s47(7)),
        ("in peril of immediate extinction", "endangered species", s47(9)),
        ("likely to become endangered soon", "threatened species", s47(9)),
        ("estimated number of species on Earth", "about 8.7 million", s47(9)),
        ("variation among members of a population", "genetic diversity", s47(12)),
        ("depends on interactions of species", "community diversity", s47(13)),
        ("group of interacting ecosystems", "landscape", s47(14)),
        ("introduced as salmon food, ate the zooplankton", "opossum shrimp", s47(15)),
        ("where biodiversity is highest", "the tropics", s47(16)),
        ("areas with a large concentration of species", "biodiversity hotspots", s47(16)),
        ("examples of hotspots", "Madagascar, Cape region, Indonesia, California coast, Great Barrier Reef",
         s47(16)),
        ("economic value to humans", "direct value", s47(17)),
        ("plant whose chemicals treat leukemia", "rosy periwinkle", s47(18)),
        ("mammal used in medical research", "nine-banded armadillo", s47(19)),
        ("wiped out over 30% of U.S. commercial honeybees", "colony collapse disorder", s47(20)),
        ("insects used against crop pests", "ladybugs", s47(21)),
        ("wild products sold commercially", "consumptive use value", s47(22)),
        ("services without a measurable economic value", "indirect value", s47(24)),
        ("break down wastes into inorganic nutrients", "decomposers (waste recycling)", s47(26)),
        ("forests release water for days or weeks", "provision of fresh water", s47(27)),
        ("silt buildup after deforestation", "soil erosion", s47(28)),
        ("shade trees cut energy bills 10–20%", "regulation of climate", s47(29)),
        ("vacations in natural settings", "ecotourism", s47(30)),
        ("photosynthesis rises with species number", "biodiversity and productivity", s47(31, 32)),
    ]),
    ("Threats and conservation", [
        ("involved in 85% of imperiled species", "habitat loss", s47(33)),
        ("nonnative species brought into a new ecosystem", "exotic (introduced) species", s47(36)),
        ("two main ways humans introduce species", "horticulture and agriculture; accidental transport", s47(36)),
        ("tree introduced to Hawaii", "myrtle tree", s47(38)),
        ("snake introduced to Pacific islands", "brown tree snake", s47(38)),
        ("third main cause of extinction", "pollution", s47(39)),
        ("acids from sulfur dioxide and nitrogen oxides", "acid deposition", s47(40)),
        ("thick green layer of algae", "algal bloom", s47(41)),
        ("chlorine from CFCs destroys it", "ozone in the stratosphere", s47(42)),
        ("hormone-mimicking chemicals", "nonylphenols", s47(43)),
        ("gases that trap heat", "greenhouse gases", s47(44)),
        ("corals lose color with warming", "coral bleaching", s47(45)),
        ("taking more than can be replaced", "overexploitation", s47(46)),
        ("1973 agreement on trade in species", "CITES", s47(46)),
        ("net that surrounds a school of tuna", "purse-seine fishing", s47(47)),
        ("nets dragged along the seafloor", "trawling", s47(47, 48)),
        ("species whose loss brings more extinctions", "keystone species", s47(49)),
        ("charismatic species (pandas, tigers)", "flagship species", s47(49)),
        ("keystone species of the northwestern U.S.", "grizzly bear", s47(49, 51)),
        ("population split by habitat fragmentation", "metapopulation", s47(50)),
        ("stable or growing population", "source population", s47(50)),
        ("population in a less favorable habitat", "sink population", s47(50)),
        ("owl of old-growth forests", "northern spotted owl", s47(51)),
        ("transition from one habitat to another", "edge", s47(53)),
        ("forest edges brighter, warmer, drier, windier", "edge effect", s47(53)),
        ("bird that lays eggs in songbird nests", "brown-headed cowbird", s47(54)),
        ("returns ecosystems to their natural state", "restoration ecology", s47(55)),
        ("self-sustaining ecosystem that serves humans", "sustainable development", s47(55)),
    ]),
]


# Final review (Dec 2): short alt texts rewritten as plain points (panel filler dropped, typos fixed, a wrong panel
# count corrected), applied after the fixes above.
for _k, _fixes in {
    (44, 4): [("A panel of organism (fish), species, population, community, and ecosystem.",
               "The ecological levels: an organism (a fish), a species, a population, a community and an ecosystem.")],
    (44, 27): [("Set of 2 panels shows low (a) and high density of mice across an area (b).",
                "a. A flash flood through a field with few mice (low density). b. The same flood through a field "
                "with many mice (high density).")],
    (44, 30): [("Set of 3 panels shows parental care among mouth brooding frog (a), strawberry poison arrow frog (b), "
                "and midwife toad (c ).",
                "Parental care: a. A mouth-brooding frog. b. A strawberry poison arrow frog. c. A midwife toad.")],
    (44, 34): [("Characteristics noted are the following: Opportunistic Species (r-strategist)- small individuals; "
                "short lifespan; fast to mature; many offspring; little or no care of offspring; many offspring die "
                "before reproducing; early reproductive age. Equilibrium Species (k-strategist)- large individuals; "
                "long lifespan; slow to mature; few and large offspring; much care of offspring; most young survive to "
                "reproductive age; adapted to stable environment.",
                "Opportunistic species (r-strategists), e.g. dandelions: small individuals; short life span; fast to "
                "mature; many offspring; little or no care of offspring; many offspring die before reproducing; early "
                "reproductive age. Equilibrium species (K-strategists), e.g. bears: large individuals; long life span; "
                "slow to mature; few and large offspring; much care of offspring; most young survive to reproductive "
                "age; adapted to a stable environment.")],
    (44, 46): [("Illustration shows increasing human population results in increase in land, water, food, energy, and "
                "minerals.",
                "A growing human population needs more land, water, food, energy and minerals.")],
    (44, 47): [("A) Human society at present: Nonrenewable energy and materials lead to processing and manufacturing "
                "which further leads to waste energy (heat) and waste materials with minimal recycling. Products lead "
                "to waste materials, while products with minimal recycling lead to processing and manufacturing. "
                "B) Sustainable society: renewable energy and materials lead to processing and manufacturing, which "
                "further leads to waste energy (heat) and waste materials with maximal recycling. Products lead to "
                "waste materials, while products with maximal recycling lead to processing and manufacturing.",
                "A) Human society at present: nonrenewable energy and materials go into processing and manufacturing, "
                "which turns out products, waste energy (heat) and waste materials. Used products become waste "
                "materials too. Thin arrows show minimal recycling of products and wastes back into processing and "
                "manufacturing. B) Sustainable society: renewable energy and materials go through the same steps. "
                "Thick arrows show maximal recycling of products, waste heat and waste materials back into "
                "processing and manufacturing.")],
    (44, 50): [("A hydropower plant spread across a large area.",
                "A hydropower dam, with water pouring through its gates.")],
    (44, 54): [("Set of 3 panels shows the renewable energy sources: wind (a), solar (b), and hydrogen (c ).",
                "Other renewable energy sources: a. Wind (a wind farm). b. Solar (solar panels on a roof). "
                "c. Hydrogen (a hydrogen-fueled car).")],
    (45, 10): [("A panel shows cape may warbler, black-throated green warbler, bay-breasted warbler, blackburnian "
                "warbler and yellow-rumped warbler.",
                "Five warblers in a spruce tree: the Cape May, black-throated green, bay-breasted, Blackburnian and "
                "yellow-rumped warblers. Beside each bird, a small tree is shaded where that species spends most of "
                "its time.")],
    (45, 18): [("Set of 3 panels shows flower fly on flower (a), longhorn beetle on leaf (b), yellow jacket wasp on "
                "leaf (c ), & bumblebee on flower (d).",
                "Four panels: a. A flower fly on a flower. b. A longhorn beetle on a leaf. c. A yellow jacket wasp on "
                "a leaf. d. A bumblebee on a flower.")],
    (45, 22): [("A long coiled worm across the inside surface of heart stretching from top to bottom.",
                "Heartworms, long coiled worms, spread across the inside of a heart from top to bottom.")],
    (45, 26): [("A bird with food in its beak over a plant branch.",
                "A Clark's nutcracker with food in its beak, on a pine branch.")],
    (45, 35): [("Set of 2 panels shows producers: a micrograph of a diatom (an alga) & a tree.",
                "Producers: a micrograph of a diatom (an alga) and a tree.")],
    (45, 37): [("Set of 2 panels shows herbivores: a caterpillar on a plant branch & a rabbit.",
                "Herbivores: a caterpillar on a plant branch and a rabbit.")],
    (45, 38): [("Set of 2 panels shows carnivores: a snake eating an animal, & a hawk carrying a snake.",
                "Carnivores: a snake eating an animal and a hawk carrying a snake.")],
    (45, 39): [("Set of 2 panels shows decomposers: a micrograph of rod-shaped bacteria & a mushroom.",
                "Decomposers: a micrograph of rod-shaped bacteria and a mushroom.")],
    (45, 43): [("Cellular respiration leads to heat to environment, growth and reproduction leads to energy to "
                "carnivores while death, excretion and defecation leads to energy to detritus feeders.",
                "A giraffe's food energy goes three ways. Cellular respiration: heat to the environment. Growth and "
                "reproduction: energy for carnivores. Death, excretion and defecation: energy for detritus "
                "feeders.")],
    (45, 50): [("Autotrophs: 809 g per m squared; Herbivores: 37 g per m squared; Carnivores: 11 g per m squared; Top "
                "carnivores: 1.5 g per m squared.",
                "A pyramid of biomass, in g/m²: autotrophs 809; herbivores 37; carnivores 11; top carnivores 1.5.")],
    (45, 55): [("Reservoir: It consists of fossil fuels, minerals in rocks, and sediment in oceans. Exchange pool: It "
                "consists of atmosphere, soil, and water. Community: It consists of producers, consumers, and "
                "decomposers (which are interconnected).",
                "Reservoir: fossil fuels, minerals in rocks and sediments in oceans. Exchange pool: the atmosphere, "
                "soil and water. Community: producers, consumers and decomposers, all interconnected.")],
    (45, 68): [("A large area of land with multiple cut down trees.",
                "A large area of rain forest cleared: stumps on the ground, a few trees left standing.")],
    (46, 11): [("Illustration shows moist and dry air with condensation, rain shadow, windward side and leeward side.",
                "Moist air from the sea rises up the windward side, cools and condenses, and drops its rain. Dry air "
                "descends the leeward side: the rain shadow.")],
    (47, 4): [("A lionfish in an ocean.", "A lionfish swimming over a coral reef.")],
    (47, 19): [("Wild species, like the rosy periwinkle, are sources of many medicines. The nine-banded armadillo plays "
                "a role in medical research. Fish provide food.",
                "Wild species, like the rosy periwinkle, are sources of many medicines. The nine-banded armadillo "
                "plays a role in medical research. The description adds that fish provide food, but this slide has "
                "no fish photo; the fish are on 47.2.23.")],
}.items():
    FIG_FIX.setdefault(_k, []).extend(_fixes)
