"""Unit 5 quick guides (Ch 44-47), merged into quick_guides.QUICK_GUIDE; same format and rules as unit3_guides.py
(big idea first, concept before term, word roots, examples, the why, look-alikes and myths in "Traps", a self-test
per section)."""

QUICK_GUIDE = {}

# ======================================================================== Ch 44
QUICK_GUIDE[44] = {
    "intro": [
        "**What this chapter is about.** Ecology at the level of the **population**: how ecologists describe a "
        "population, how it grows, what stops it growing, and how species differ in the way they reproduce. "
        "Then it turns to the human population and how we could live sustainably (44.1.3).",
        "**The map.** Ecology works at several levels, each inside the next: one organism, a population (one "
        "species), a community (many species), an ecosystem (the community plus its surroundings), and the "
        "biosphere (all of them) (44.1.3, 44.1.4). This chapter stays at the population level; Ch 45 moves up to "
        "communities and ecosystems.",
    ],
    "sections": {
        1: [
            {"big": "Ecology studies how living things interact with each other and with their surroundings. It "
                    "works at levels from one organism up to the whole biosphere."},
            ("The levels of ecology", [
                "Word roots: ecology comes from Greek oikos, “home”, and logy, “study of” (textbook p. 814).",
                "**Ecology** is the study of how organisms interact with other organisms and with their physical "
                "environment (44.1.3).",
                "The place where an organism lives is its **habitat** (44.1.3).",
                "All the individuals of one species in one place at one time form a **population**. All the "
                "populations of different species interacting in that place form a **community**, e.g. a coral "
                "reef (44.1.3).",
                "A community together with its physical environment is an **ecosystem**; sunlight is one of its "
                "variables. The zones of soil, water and air where organisms live make up the **biosphere** "
                "(44.1.3).",
                "Modern ecology doesn't only describe: it also predicts, e.g. how a population will grow (44.1.3).",
            ]),
            {"fig": (44, 4), "caption": "The ecological levels, from one fish (organism) up to the ecosystem. Each "
                                        "level contains the one before it."},
            ("Traps", [
                "Population = one species; community = many species. Don't swap them.",
                "Community vs ecosystem: the ecosystem adds the nonliving surroundings (sunlight, water, soil).",
                "Habitat is a place; a population is a group of organisms.",
            ]),
            {"check": [
                ("All the trout in one stream this year are a ...?",
                 "Population: one species, in one place, at one time (44.1.3)."),
                ("What does an ecosystem include that a community doesn't?",
                 "The physical environment, e.g. sunlight (44.1.3)."),
            ]},
        ],
        2: [
            {"big": "To describe a population, ecologists measure how crowded it is, how its members are spread "
                    "out, how fast it grows, how long its members live, and its mix of ages. Together these are "
                    "its demography."},
            ("Density and distribution", [
                "The statistical study of a population is **demography**. It covers the population's density, "
                "distribution and growth rate (44.2.5).",
                "The number of individuals per unit area is the **population density**. On its own it can "
                "mislead, because the individuals are rarely spread evenly (44.2.6).",
                "The pattern in which they are spread over the area is the **population distribution** (44.2.6).",
                "Features of the environment that decide where an organism can live are **limiting factors**. "
                "Example: trout need the high oxygen of cool mountain streams; carp tolerate less oxygen, so they "
                "live in rivers near the coast (44.2.6).",
                "Three patterns (44.2.7, 44.2.8): **clumped**, in groups (an elephant family); **random**, no "
                "pattern (daisies grown from windblown seeds); **uniform**, evenly spaced (nesting birds, each "
                "pair defending its site).",
                "A pattern can change: in one study, desert shrubs went from clumped to random to uniform as they "
                "matured (44.2.7).",
            ]),
            {"fig": (44, 8), "caption": "The three distribution patterns: clumped (elephants), random (daisies) and "
                                        "uniform (nesting birds). Compare the spacing in each photo."},
            ("How fast a population can grow", [
                "Births minus deaths per year is the **rate of natural increase (r)** (44.2.9).",
                "Worked example: with 30 births and 10 deaths a year per 1,000 individuals, r = (30 − 10) / 1,000 "
                "= 0.02, a growth rate of 2% (p. 816).",
                "The highest r a population can reach is its **biotic potential** (44.2.9).",
                "What sets it: how many offspring survive to reproduce, the competition within the population, "
                "the age at and number of chances to reproduce, and disease and predators (44.2.9). The textbook "
                "adds the age distribution, especially the number of reproductive females (p. 816).",
                "A population reaches its biotic potential only when these limiting factors are kept to a minimum "
                "(p. 816).",
                "Example: mice have many young that mature fast, so their biotic potential is much higher than a "
                "rhinoceros's, which has one or two young at a time (44.2.10).",
            ]),
            {"fig": (44, 10), "caption": "Biotic potential compared: a mouse nursing a large litter (left) and a rhinoceros with a "
                                         "single calf (right)."},
            ("Who survives: life tables and survivorship curves", [
                "All the members of a population born at the same time form a **cohort**. A **life table** shows "
                "how many of them are still alive after each interval (44.2.11).",
                "Example: in a bluegrass cohort, the share dying in each 3-month interval rises as the plants "
                "age (44.2.12).",
                "The chance that a newborn survives to a given age is its **survivorship**. A **survivorship "
                "curve** plots how many are still alive at each age (44.2.11).",
                "**Type I**: most live past the middle of the life span and die near its end (bluegrass is close "
                "to this). **Type II**: deaths are steady, unrelated to age (lizards). **Type III**: most die very "
                "young (mosquitoes) (44.2.13, 44.2.14).",
            ]),
            {"fig": (44, 14), "caption": "Survivorship curves: Type I stays high, then drops late; Type II is a "
                                         "straight decline; Type III drops early. Find the Type III curve's early "
                                         "drop in the mosquito graph."},
            ("Age distribution", [
                "The share of the population in each age group is its **age distribution**. The three groups are "
                "prereproductive, reproductive and postreproductive (44.2.15).",
                "An age structure diagram stacks the groups, youngest at the bottom. A growing population is a "
                "**pyramid** (the youngest group is the largest); a stable one is a **bell**; a shrinking one is "
                "an **urn** (the youngest group is smaller than the ones above it) (44.2.15, 44.2.16).",
                "Why it matters: the age distribution reflects the population's past and future history; many "
                "young people now means many parents later (44.2.15).",
            ]),
            {"fig": (44, 16), "caption": "Age structure diagrams: compare the width of the bottom bar (the young) in "
                                         "the pyramid, the bell and the urn."},
            ("Traps", [
                "Density = how many per area; distribution = how they are spread out.",
                "r = births minus deaths; biotic potential = the maximum r.",
                "Type I dies old; Type III dies young. Type II's deaths don't depend on age.",
                "Pyramid = increasing; bell = stable; urn = decreasing.",
            ]),
            {"check": [
                ("Nesting seabirds evenly spaced, each defending its site: which distribution?",
                 "Uniform: each pair defends its nesting site, which keeps the nests evenly spaced (44.2.8)."),
                ("You compare a mouse and a rhinoceros. Which has the higher biotic potential, and why?",
                 "The mouse: it has many young that mature fast, while the rhinoceros has one or two at a time "
                 "(44.2.10)."),
                ("You follow a cohort of mosquitoes and find that most die very young. Which survivorship curve is "
                 "this?",
                 "Type III: the curve drops steeply at the start, because most deaths come early (44.2.13–14)."),
                ("Which age structure shape shows a growing population?",
                 "A pyramid: its youngest group is the largest, so more people will enter the reproductive years "
                 "than leave them (44.2.16, 44.6.39)."),
            ]},
        ],
        3: [
            {"big": "Populations grow in two basic ways. With nothing holding them back, they grow faster and "
                    "faster (exponential, a J curve). When limiting factors push back, growth slows and levels off "
                    "at the carrying capacity (logistic, an S curve)."},
            ("One reproductive event or many?", [
                "Reproducing once in a lifetime is **semelparity** (Gk. seme, “once”; L. parous, “to bear”) "
                "(44.3.17; p. 818).",
                "Many insects (winter moths) and annual plants (zinnias) do this: the adults put all their energy "
                "into one event and then die, leaving eggs or seeds that survive bad conditions. That makes it "
                "an adaptation to an unstable environment (44.3.17; p. 818).",
                "Reproducing many times is **iteroparity** (Gk. itero, “repeat”): most vertebrates, shrubs and "
                "trees. It suits a stable environment, where the offspring have a good chance of surviving "
                "(44.3.17; p. 818).",
                "Not every species fits: aphids reproduce asexually in summer and sexually just before winter "
                "(44.3.18).",
            ]),
            ("Exponential growth: the J curve", [
                "When the number of reproducing females keeps rising, each generation adds more individuals than "
                "the last. That is **exponential growth**. Biotic potential is in full effect, and the birthrate "
                "is at its maximum (44.3.19).",
                "It has two phases: the **lag phase**, slow because the population is small, then the "
                "**exponential growth phase**, which keeps accelerating (44.3.19).",
                "The model multiplies the population each generation by the **net reproductive rate (R)**. With "
                "R = 2.4, 10 individuals become about 63,000 in 10 generations: a J-shaped curve (44.3.20).",
                "Analogy: exponential growth works like compound interest: the bigger the population, the more it "
                "adds each generation. It breaks down because real populations run into limiting factors.",
                "Why it can't last: more individuals → wastes build up and food runs short → predation, "
                "parasites, disease and competition increase → growth slows. In reality these limiting factors "
                "stop exponential growth (44.3.19).",
            ]),
            {"fig": (44, 20), "caption": "The J curve: nearly flat at first (lag phase), then shooting up. Check the "
                                         "table: each generation is 2.4 times the one before."},
            ("Logistic growth: the S curve", [
                "Growth that limiting factors oppose is **logistic growth** (44.3.21).",
                "Four phases: lag; exponential growth; **deceleration**, when growth slows; **stable "
                "equilibrium**, with little if any growth, because births and deaths are about equal (44.3.21).",
                "Example: yeast cells in a lab culture rose from about 10 to about 660 in 18 hours, then leveled "
                "off (44.3.22).",
                "The level it settles at is the **carrying capacity (K)**: the largest number of individuals of a "
                "species the environment can support (44.3.23).",
                "Near K, resources become scarce, and competition and predation show up (44.3.23).",
                "How the logistic equation does this: it multiplies the growth term rN by (K − N)/K, the unused "
                "share of the carrying capacity. When N is small, (K − N)/K is close to 1, so growth is nearly "
                "exponential; when N reaches K, it is 0, so growth stops (44.3.22; p. 821).",
                "Why it matters: a fish population harvested for food grows fastest, with the highest birthrate, "
                "in the exponential phase; overfished, it sinks back into the lag phase for years (p. 821).",
                "K isn't fixed: it shifts with conditions such as the year's rainfall (44.3.23).",
            ]),
            {"fig": (44, 22), "caption": "The S curve of yeast growth: find the lag, the steep middle, the slowing "
                                         "(deceleration) and the flat top at the carrying capacity."},
            ("Traps", [
                "Semelparity = once (insects, annual plants); iteroparity = repeatedly (most vertebrates, trees).",
                "J curve = exponential; S curve = logistic. Both start with a lag phase.",
                "r = rate of natural increase (per year); R = net reproductive rate (per generation); K = "
                "carrying capacity. Three different letters.",
                "Common mistake: thinking exponential growth is fast from the start. It starts slowly (the lag "
                "phase) and speeds up (44.3.19).",
            ]),
            {"check": [
                ("A mayfly reproduces once and dies. Which pattern?",
                 "Semelparity: one reproductive event in a lifetime (44.3.17; p. 819)."),
                ("Name the four phases of logistic growth.",
                 "Lag, exponential growth, deceleration, stable equilibrium (44.3.21)."),
                ("What happens to births and deaths at the carrying capacity?",
                 "They are about equal, so the population stops growing: the stable equilibrium phase (44.3.21)."),
            ]},
        ],
        4: [
            {"big": "What keeps populations in check? Some factors kill the same share at any density, such as "
                    "floods. Others hit harder as the population gets more crowded, such as competition, "
                    "predation and parasites."},
            ("Density-independent and density-dependent factors", [
                "Both biotic (living) and abiotic (nonliving) conditions regulate population size (44.4.24).",
                "A factor whose effect doesn't depend on how crowded the population is, is a **density-"
                "independent factor**: natural disasters (44.4.24). A flash flood kills 60% of the mice whether "
                "there are 5 or 20 (44.4.27).",
                "A factor that affects a larger share as density rises is a **density-dependent factor**: "
                "competition, predation, parasitism (44.4.24).",
                "Predation example: with 100 holes to hide in, 102 mice leave 2 in the open, but 200 mice leave "
                "100 in the open, so a hawk catches a much larger share (44.4.28).",
                "On a graph of percent mortality against density, density-independent factors give a flat line; "
                "density-dependent factors give a rising line (44.4.26).",
                "Boom and crash: 25 reindeer were released on St. Paul Island, Alaska, where they had no "
                "predators. Chain: exponential growth to about 2,000 → overgrazing → the food runs out → a crash "
                "to 8 by 1950. A boom followed by a crash is called **irruptive (Malthusian) growth** (44.4.25; "
                "p. 821).",
            ]),
            {"fig": (44, 27), "caption": "Density-independent: the same flash flood drowns the same share of mice (60%) whether "
                                         "the field holds few (a) or many (b)."},
            {"fig": (44, 28), "caption": "Density-dependent predation: few mice (a) attract few hawks; crowded mice (b), many of "
                                         "them left without a hiding hole, attract more hawks."},
            {"fig": (44, 26), "caption": "Percent mortality against population density: the density-independent "
                                         "line stays flat; the density-dependent line climbs."},
            {"fig": (44, 25), "caption": "St. Paul Island reindeer: the curve shoots up through the 1930s (exponential growth), "
                                         "peaks near 2,000, then crashes as the food runs out (irruptive growth)."},
            ("Traps", [
                "Density-independent = same share killed at any density (floods, disasters). Density-dependent = "
                "a bigger share when crowded (competition, predation, parasites).",
                "A density-independent factor can still kill many: what matters is that the percentage doesn't "
                "change with density (44.4.27).",
            ]),
            {"check": [
                ("A flood kills 60% of a small and 60% of a large population. Which kind of factor?",
                 "Density-independent: the share killed doesn't change with density (44.4.27)."),
                ("Name three density-dependent factors.",
                 "Competition, predation and parasitism: each one hits a larger share of a crowded population "
                 "(44.4.24)."),
                ("What happened to the St. Paul Island reindeer?",
                 "With no predators they grew exponentially to about 2,000, overgrazed their food, and crashed to "
                 "8 by 1950: irruptive growth (44.4.25; p. 821)."),
            ]},
        ],
        5: [
            {"big": "Each population has a limited energy budget to split between growing, reproducing and caring "
                    "for young. At one extreme are r-strategists (many young, no care, short lives); at the other, "
                    "K-strategists (few young, much care, long lives)."},
            ("Life histories", [
                "A population's set of reproductive traits is its **life history**: births per reproduction, age "
                "at reproduction, life span, and the chance of living the whole span (44.5.29).",
                "Why they differ: a population captures only so much energy, and how it divides that energy "
                "between living, reproducing and caring for its young has evolved (44.5.29).",
                "Related species can differ: some frogs and toads care for their young. The male mouth-brooding "
                "frog carries the larvae in his vocal pouch; poison arrow frog tadpoles ride on a parent's back to "
                "water; the male midwife toad carries strings of eggs on his hind legs (44.5.29, 44.5.30).",
            ]),
            {"fig": (44, 30), "caption": "Parental care in frogs and toads: the mouth-brooding frog (a), the strawberry poison "
                                         "arrow frog (b), and the midwife toad with strings of eggs on its hind legs (c)."},
            ("r-selection and K-selection", [
                "The names come from the growth models: r is the rate of natural increase, K the carrying "
                "capacity (44.5.31).",
                "In unstable, unpredictable places, density-independent factors control growth, and the "
                "population stays well below K. There, fast reproduction pays: the species are **r-strategists "
                "(opportunistic species)** (44.5.32).",
                "r-strategists: many offspring, small body, early maturity, short life span, little or no "
                "parental care; they tend to be good dispersers and colonizers. Examples: bacteria, some fungi, many insects, "
                "rodents, annual plants, dandelions (44.5.32, 44.5.34).",
                "In stable, predictable places, density-dependent factors control the population, which tends to "
                "stay near K. There, competing well pays: the species are **K-strategists (equilibrium species)** "
                "(44.5.33).",
                "K-strategists: few offspring, large body, late maturity, long life span, much parental care, "
                "and they tend to be strong competitors. Examples: long-lived plants, birds of prey, large mammals, bears (44.5.33, "
                "44.5.34).",
                "Most species fall somewhere between the two extremes (44.5.34).",
                "Pattern: the less predictable the environment, the more a species relies on many small offspring "
                "that mostly die young; the more stable it is, the more it invests in a few that mostly survive "
                "(44.5.32–34).",
                "Link to survivorship: r-strategists' young mostly die before reproducing, the Type III pattern; "
                "K-strategists' young mostly survive, closer to Type I (44.2.13, 44.5.34).",
            ]),
            {"fig": (44, 34), "caption": "r- vs K-strategists compared trait by trait: dandelions (r) and bears (K). "
                                         "Read across each row."},
            ("Traps", [
                "r-strategist = opportunistic species; K-strategist = equilibrium species. Don't swap the names.",
                "r-strategists: unstable places, density-independent control, below K. K-strategists: stable "
                "places, density-dependent control, near K.",
                "r and K describe strategies, not two separate groups: most species are in between.",
            ]),
            {"check": [
                ("Small body, early maturity, many young, no care: which strategy? Give an example.",
                 "r-strategist (opportunistic species), the strategy of unstable environments: dandelions, "
                 "insects, rodents (44.5.32, 44.5.34)."),
                ("What controls population size in K-selected populations?",
                 "Density-dependent factors; the size tends to stay near K (44.5.33)."),
                ("Name a frog or toad that cares for its young.",
                 "Mouth-brooding frog, poison arrow frog or midwife toad (44.5.30)."),
            ]},
        ],
        6: [
            {"big": "The human population grew slowly until about 1750, then exponentially. Most of today's growth "
                    "is in less-developed countries, while more-developed countries use far more resources per "
                    "person."},
            ("How we grew", [
                "Growth was slow before 1750, then became exponential as more reproducing individuals were added "
                "(44.6.35).",
                "1 billion people in 1800, 2 billion in 1930, 4 billion in 1974; the textbook now gives over "
                "8 billion (44.6.35; p. 826).",
                "The number added each year peaked at about 87 million around 1990 (44.6.35).",
                "The time the population takes to double is its **doubling time**, estimated at 35 to 60+ years "
                "(44.6.35).",
            ]),
            ("More- and less-developed countries", [
                "**More-developed countries (MDCs)**: North America, Europe, Japan, Australia. Slow growth and a "
                "high standard of living (44.6.36).",
                "They went through a **demographic transition**, a fall in the death rate followed by a fall in "
                "the birthrate. Chain: modern medicine and better living conditions → the death rate falls → the "
                "population grows fast (the MDCs doubled between 1850 and 1950) → shortly after, the birthrate "
                "falls → growth slows, now about 0.3% a year (44.6.36; p. 826).",
                "An exception: U.S. growth hasn't stopped, at 0.72% a year plus many immigrants (p. 826).",
                "**Less-developed countries (LDCs)**: Latin America, Africa, Asia. Rapid growth and a low standard "
                "of living (44.6.37).",
                "Ways to slow LDC growth: family planning; social progress (education, raising the status of "
                "women, reducing child mortality), which may reduce the wish for large families; and delaying the "
                "first child and spacing births more widely (44.6.37).",
                "Almost all the growth projected to 2050 is in the LDCs (44.6.38).",
            ]),
            {"fig": (44, 38), "caption": "World population to 2050: the thin MDC band at the bottom rises slowly, while the LDC "
                                         "band above it makes almost all the growth. Photos: city life in an MDC (b) and in an LDC "
                                         "(c)."},
            ("Age structure and future growth", [
                "Many MDCs have a stable age structure. Most LDCs have a youthful one, with a large share of "
                "young people (44.6.39).",
                "Each couple having just enough children to replace themselves (two) is **replacement "
                "reproduction**. No increase in population size is **zero population growth** (44.6.39; p. 827).",
                "Myth: if each couple has two children, growth stops at once. Fact: when more young women are "
                "entering their reproductive years than older women are leaving them, replacement reproduction "
                "still makes the population grow (44.6.39; p. 827).",
            ]),
            {"fig": (44, 40), "caption": "Age structure of MDCs (straight sides: stable) vs LDCs (a wide base of "
                                         "children: growing). Compare the bottom bars."},
            ("Environmental impact", [
                "A population's environmental impact depends on its size, its resource use per person, and the "
                "pollution that use causes (44.6.41).",
                "Two kinds of **overpopulation**: from population growth, more obvious in LDCs; from increased "
                "resource consumption, more obvious in MDCs (44.6.41).",
                "Example: the U.S. has far fewer people than China or India, yet uses more oil than China and as "
                "much coal as India (44.6.42).",
                "High consumption leads to pollution and may cause a mass extinction of wildlife (44.6.41).",
            ]),
            {"fig": (44, 42), "caption": "MDCs (blue: the U.S., Canada) vs LDCs (green: Mexico, China, India): compare the small "
                                         "U.S. population bar with its tall oil bar."},
            ("Traps", [
                "Demographic transition: the death rate falls first, then the birthrate. Not the other way round.",
                "MDCs: overpopulation from consumption. LDCs: overpopulation from growth.",
                "Replacement reproduction (two children per couple) isn't yet zero population growth in a young "
                "population.",
            ]),
            {"check": [
                ("Give the two steps of a demographic transition, in order.",
                 "First the death rate falls (modern medicine, better living conditions), then the birthrate falls "
                 "(44.6.36; p. 826)."),
                ("Why will most LDCs keep growing after reaching replacement reproduction?",
                 "Their youthful age structure: more young women entering the reproductive years (44.6.39)."),
                ("Which kind of overpopulation is more obvious in MDCs?",
                 "Overpopulation from increased resource consumption: fewer people, but each uses far more "
                 "(44.6.41–42)."),
            ]},
        ],
        7: [
            {"big": "We use resources faster than they can be replaced. A natural ecosystem shows the way: it runs "
                    "on renewable solar energy and recycles its materials. The section goes resource by resource: "
                    "energy, water, food, cities."},
            ("Unsustainable vs sustainable", [
                "Human use of natural resources is the main cause of today's loss of biodiversity (44.7.43).",
                "Resources limited in supply are **nonrenewable** (land, fossil fuels, minerals). Resources not "
                "limited in supply are **renewable** (solar and wind energy) (44.7.43).",
                "Signs we are not sustainable: most energy comes from fossil fuels, which cause global warming, "
                "**acid precipitation** and **smog**; fresh water is used faster than it is replaced; farming "
                "needs fossil fuel, fertilizer and pesticides; half the U.S. harvest feeds animals (10 lb of "
                "grain makes 1 lb of meat); mining and minerals pollute (44.7.44).",
                "The path: move away from nonrenewable resources, provide for future generations, conserve "
                "biodiversity (44.7.45).",
                "The model is a natural ecosystem: it uses renewable solar energy, and its materials cycle through "
                "herbivores, carnivores and detritivores back to the producers, so there is no trash (44.7.45).",
                "A **sustainable society** would use renewable energy, reuse heat and waste materials, and "
                "recycle as much as possible. Today's “throwaway” society recycles little (44.7.47).",
            ]),
            {"fig": (44, 47), "caption": "Today's society (top) vs a sustainable one (bottom): follow the arrows and "
                                         "compare the size of the recycling loop."},
            ("Energy", [
                "Most energy now comes from nonrenewable sources: fossil fuels (63% in the textbook) and nuclear "
                "power (10%). Fossil fuels are primary contributors to climate change (44.7.48; p. 829).",
                "**Hydropower**: dams turn the energy of falling water into electricity, about 16% of the "
                "world's. Large dams harm the environment; small dams make less power each but are the more "
                "responsible choice (44.7.49; p. 830).",
                "**Geothermal energy** is Earth's internal heat: radioactive decay underground heats rocks, which "
                "turn underground water into steam for home heating and turbines. The California Geysers Project "
                "is one of the largest (44.7.51).",
                "**Wind power**: a wind farm needs about as much land as a coal-fired plant, with a much lower "
                "environmental impact; a community can sell its extra electricity (44.7.52).",
                "Solar heating works when windows face the sun, the building is insulated, and heat is stored "
                "(water tanks, rocks, bricks) (44.7.53).",
                "A **photovoltaic (solar) cell** makes electricity by passing electrons from a donating metal "
                "through wires (44.7.53).",
                "Solar power could also split water by **electrolysis**. Burning the hydrogen gives water as its "
                "waste product, so hydrogen is a clean-burning fuel for cars (44.7.53).",
            ]),
            {"fig": (44, 54), "caption": "Other renewable energy sources: a wind farm (a), solar panels on a roof (b) and a "
                                         "hydrogen-fueled car (c)."},
            ("Water", [
                "Most fresh water goes to industry and agriculture; about 60% worldwide irrigates crops (44.7.55).",
                "Dams increase supply but lose water to evaporation and seepage, make the river saltier "
                "downstream, fill up with sediment, and harm wildlife up- and downstream (44.7.55).",
                "**Aquifers** are underground reservoirs. Pumping them dries out the soil, and the ground "
                "settles: **land subsidence**. Chain: pumping → the soil dries out → the ground sinks → canals, "
                "buildings and underground pipes are damaged. In California's San Joaquin valley, over 13,000 km² "
                "sank at least 30 cm (44.7.56).",
                "Solutions: drought- and salt-tolerant crops; **drip irrigation**, which saves about 50% more "
                "water but is used on under 1% of irrigated land; reusing water; dual-flush toilets (44.7.57).",
            ]),
            ("Food", [
                "Farms could feed everyone 2,500 calories a day, yet over 1 billion people are malnourished, "
                "because of poor distribution and grain fed to livestock (44.7.58).",
                "Harms of modern farming: little genetic variation in crops (open to pests and pathogens); heavy "
                "use of fertilizers, pesticides and herbicides (less fertile soil, resistant insects, pollution); "
                "irrigation; fossil fuels (44.7.58).",
                "Planting several crop varieties in a field is **polyculture**: fewer pests and diseases, less "
                "herbicide. **Crop rotation** reduces nitrogen fertilizer (44.7.59).",
                "**Organic farming** avoids synthetic pesticides and herbicides. It uses **integrated pest "
                "management**: beneficial insects and natural predators (biocontrol) keep pests down (44.7.59).",
                "**Contour farming** and **terrace farming** reduce erosion and topsoil loss (44.7.59; p. 832).",
            ]),
            ("Cities", [
                "People are moving from the countryside to cities (44.7.60).",
                "City pollution: car exhaust; runoff of pollutants from **impervious surfaces** (pavement and "
                "roofs that water can't soak into); noise; industrial and household wastes (44.7.60).",
                "Future cities need public transit and carpooling; buildings of sustainable or recycled materials "
                "with **green roofs** (plants that help control temperature, supply food and cut runoff); "
                "renovation of older areas to limit **urban sprawl**; green spaces of native plants; and better "
                "storm-water control (sediment traps, artificial wetlands, holding ponds, porous paving) "
                "(44.7.61).",
            ]),
            ("Traps", [
                "Renewable = not limited (sun, wind). Nonrenewable = limited (land, fossil fuels, minerals): land "
                "counts as nonrenewable.",
                "Hydropower = falling water; geothermal = Earth's internal heat.",
                "Photovoltaic cell = sunlight to electricity; electrolysis = splitting water into hydrogen.",
                "Polyculture = several crops at once; crop rotation = different crops in turn.",
            ]),
            {"check": [
                ("Why is a natural ecosystem a model of sustainability?",
                 "It runs on renewable solar energy and recycles its materials (44.7.45)."),
                ("Where does geothermal energy come from?",
                 "Earth's internal heat, from radioactive decay underground (44.7.51)."),
                ("What is land subsidence, and what causes it?",
                 "The ground sinking as the soil dries out, from pumping aquifers (44.7.56)."),
                ("Which farming method uses natural predators instead of synthetic pesticides?",
                 "Organic farming: its integrated pest management lets natural predators keep the pests down "
                 "(biocontrol) (44.7.59)."),
            ]},
        ],
    },
    "look_up": [
        "Population sizes, dates and percentages: 44.6.35–42 and the lookup tables.",
        "Energy shares per source, with the textbook's newer numbers: 44.7.48–49.",
        "The bluegrass life table: 44.2.12.",
    ],
}

# ======================================================================== Ch 45
QUICK_GUIDE[45] = {
    "intro": [
        "**What this chapter is about.** One level up from Ch 44: the **community**, all the species living "
        "together in one place, and the **ecosystem**, the community plus its nonliving surroundings (45.1.3, "
        "45.3.33). First, how species interact (competition, predation, symbiosis); then how communities change "
        "over time (succession); then how energy flows and chemicals cycle through ecosystems; and last, what "
        "humans are doing to the climate.",
        "**The thread.** An ecosystem runs on two processes: energy flows through it one way, from the sun to "
        "heat, while chemicals cycle round and round (45.3.40, 45.3.41).",
    ],
    "sections": {
        1: [
            {"big": "A community is more than a species list: how many species there are, how common each is, and "
                    "how they interact (competing, eating each other, living together) shape it."},
            ("Communities and niches", [
                "The populations of different species interacting in one environment form a **community** "
                "(45.1.3).",
                "Its list of species is its **species composition**, also called **species richness**. "
                "**Species diversity** adds how common each species is: the more species, and the more evenly "
                "the individuals are spread among them, the greater the diversity (45.1.3, 45.1.5).",
                "Example: a coniferous forest and a tropical rain forest have different mammals, plants and other "
                "animals, and the rain forest has the higher species richness (45.1.4, 45.1.5).",
                "The area where an organism lives and reproduces is its **habitat**. The role a species plays in "
                "its community, including how it meets its energy, nutrient and survival needs, is its "
                "**ecological niche** (45.1.6).",
                "Analogy: the habitat is a species' address; the niche is its job. It breaks down because a "
                "niche also includes the conditions the species can tolerate.",
                "All the abiotic conditions in which a species could survive, with no competitors or predators "
                "around, form its **fundamental niche**. The conditions in which it actually lives in nature, "
                "with them present, form its **realized niche**. The fundamental niche tends to be larger "
                "(45.1.6; p. 837).",
            ]),
            ("Competition", [
                "The **competitive exclusion principle**: no two species can occupy the same niche at the same "
                "time indefinitely (45.1.8).",
                "Gause's experiment: two Paramecium species each grew well alone, but together, with a fixed "
                "amount of food, P. aurelia won and P. caudatum died out (45.1.7).",
                "Species can share instead. Dividing the resources so they compete less is **resource "
                "partitioning**. It leads to **niche specialization** and less niche overlap (45.1.8). Example: "
                "owls and hawks eat the same small rodents, but owls hunt at night and hawks by day (45.1.8; "
                "p. 838).",
                "Five warbler species all eat spruce caterpillars, but each spends most of its time in a "
                "different part of the spruce tree (45.1.10).",
                "When species' traits are more different where they live together than where each lives alone, "
                "that is **character displacement** (45.1.8). Example: on islands shared by three Galápagos "
                "ground finches, their beaks are small, medium and large; alone, a species has intermediate "
                "beaks (45.1.9).",
                "Barnacles show competition squeezing a niche: the small Chthamalus could live in the whole "
                "intertidal zone, but the large Balanus crowds it out of the lower part (45.1.8, 45.1.11; "
                "p. 838–839).",
            ]),
            {"fig": (45, 7), "caption": "Gause's Paramecium experiment: each species grown alone (top two graphs) levels off at a "
                                        "high density; grown together (bottom), P. aurelia keeps rising while P. caudatum dies "
                                        "out."},
            {"fig": (45, 10), "caption": "Five warblers in one spruce: the shaded part of each small tree shows where that species "
                                         "spends more than half its time."},
            {"fig": (45, 9), "caption": "Character displacement in Galápagos finches: compare the beak depths when "
                                        "a species lives alone (top two graphs) with when all three live together "
                                        "(bottom)."},
            {"fig": (45, 11), "caption": "Barnacles on a rock: Chthamalus above, Balanus below; the band where they overlap is the "
                                         "area of competition, and Balanus wins it."},
            ("Predators and prey", [
                "One organism, the **predator**, feeding on another, the **prey**, is **predation**. Parasitism "
                "counts as a type of predation (45.1.12).",
                "Common mistake: picturing predation as just a lion killing a zebra. On the slides, parasitism "
                "counts as predation too, and the prey can be a plant (the prickly-pear cactus below) (45.1.12).",
                "**Parasitoids** lay their eggs inside a host; the larvae feed on it and sometimes kill it "
                "(45.1.12; p. 839).",
                "It's a two-way street: predators can lower prey density, and prey numbers affect predator "
                "numbers (45.1.12).",
                "Example: prickly-pear cacti brought to Australia spread over millions of acres until a moth "
                "whose caterpillar eats them was introduced. Now both are at low densities: the moth's carrying "
                "capacity dropped once its food supply shrank (45.1.12; p. 839).",
                "Predator and prey numbers may cycle, with the predator peak lagging slightly behind the prey "
                "peak. Example: snowshoe hares and Canada lynx (45.1.13, 45.1.14).",
                "Chain: hares increase → with more food, the lynx increase a little later → the hares decline → "
                "the lynx decline → the hares recover (45.1.13–14).",
                "The lynx isn't the only cause: the hare cycle comes from three levels interacting, the "
                "predators, the hares and the plants they eat (45.1.13; p. 841).",
            ]),
            {"fig": (45, 14), "caption": "Hare and lynx numbers rise and fall together; check that each lynx peak "
                                         "comes slightly after a hare peak."},
            ("Prey defenses and mimicry", [
                "Ways prey avoid being eaten are **prey defenses**: keen senses, speed, armor, spines or thorns, "
                "tails that break off, chemicals, camouflage, warning coloration, startling structures and "
                "flocking (45.1.15).",
                "**Camouflage** hides the prey: a flounder blending into the sand (45.1.15, 45.1.16).",
                "**Warning coloration** advertises danger: the bright poison arrow frog is dangerous to touch "
                "(45.1.16).",
                "A sudden or odd structure can trigger a **startle response**: the South American lantern fly's "
                "large false head may startle a predator (45.1.15, 45.1.16).",
                "Flocking protects too: springboks (45.1.15).",
                "One species resembling another that has an obvious defense is **mimicry** (45.1.17).",
                "A mimic that lacks the defense is a **Batesian mimic** (named for Henry Bates): the harmless "
                "scarlet kingsnake looks like the venomous coral snake; flower flies and longhorn beetles look like "
                "wasps but can't sting (45.1.17, 45.1.18; p. 842).",
                "Mimics that share the defense are **Müllerian mimics**: the bumblebee and the yellow jacket wasp "
                "look alike, and both sting (45.1.17, 45.1.18).",
                "Why mimicry works: a predator that has experienced the model's defense remembers it and avoids "
                "animals that look similar (p. 842).",
            ]),
            {"fig": (45, 16), "caption": "Antipredator defenses: camouflage (a, a flounder on the sand), warning coloration (b, a "
                                         "poison arrow frog) and fright (c, the lantern fly's false head)."},
            {"fig": (45, 18), "caption": "Mimicry among insects: the flower fly (a) and beetle (b) are harmless "
                                         "Batesian mimics of the wasp (c); the bumblebee (d) and wasp both sting "
                                         "(Müllerian)."},
            ("Symbiosis", [
                "A close association between two different species over a long time is **symbiosis**. Its three "
                "types differ in who benefits (45.1.19, 45.1.20):",
                "**Parasitism**: one benefits, the other is harmed. A parasite takes nourishment from its host but "
                "doesn't try to kill it; the harm ranges from slight weakening to death over time (45.1.20, "
                "45.1.21).",
                "Small parasites tend to live inside the host, as **endoparasites** (heartworms); larger ones "
                "outside, as **ectoparasites** (leeches) (45.1.21).",
                "**Commensalism**: one benefits, the other is unaffected. Clownfish shelter among sea anemones' "
                "tentacles (45.1.23).",
                "Many supposed examples may turn out to be mutualism or parasitism. Cattle egrets eat the prey that "
                "cattle flush out of the grass (commensalism), and also remove the cattle's ectoparasites "
                "(mutualism) (45.1.23, 45.1.24).",
                "**Mutualism**: both benefit, though not always equally. Examples: bacteria in the human "
                "intestine; plants and their pollinators (45.1.25).",
                "Clark's nutcrackers eat whitebark pine seeds but also store them in the ground, spreading the "
                "pine (45.1.26).",
                "Plants and pollinators show **coevolution**: two species changing over time in response to each "
                "other (45.1.25).",
                "Pattern: in each symbiosis one species benefits; the three types differ in what happens to the "
                "other: harmed (parasitism), unaffected (commensalism) or benefited too (mutualism) (45.1.20).",
                "**Cleaning symbiosis**: small fish, shrimp or birds eat the parasites of larger animals, like a "
                "cleaner wrasse in a sweetlip's mouth. Whether it is mutualism is still being questioned "
                "(45.1.25, 45.1.27; p. 844).",
            ]),
            {"fig": (45, 22), "caption": "Heartworms, endoparasites, coiled inside a host's heart."},
            {"fig": (45, 24), "caption": "A cattle egret riding on an African cape buffalo: it eats the insects the buffalo stirs "
                                         "up, and also its ectoparasites."},
            {"fig": (45, 26), "caption": "A Clark's nutcracker in a whitebark pine: it eats the seeds but also stores them in the "
                                         "ground, spreading the pine."},
            {"fig": (45, 27), "caption": "Cleaning symbiosis: a cleaner wrasse feeding on parasites inside a sweetlip's mouth."},
            ("Traps", [
                "Species richness = how many species; species diversity = richness plus how evenly they are "
                "spread.",
                "Habitat = where; niche = role. Fundamental niche (possible) is larger than the realized niche "
                "(actual).",
                "Resource partitioning (sharing resources) vs character displacement (traits diverging where "
                "species live together).",
                "Batesian mimic: harmless copy. Müllerian mimics: both are harmful.",
                "Parasitism (+/−), commensalism (+/0), mutualism (+/+).",
                "Camouflage hides; warning coloration advertises.",
                "Character displacement's example is the Galápagos finches. The barnacles show competition "
                "squeezing a realized niche: the slide (45.1.8) lists them under character displacement, the "
                "textbook doesn't.",
                "Parasite (doesn't try to kill its host) vs parasitoid (its larvae feed on the host and sometimes "
                "kill it).",
            ]),
            {"check": [
                ("Two Paramecium species can't coexist on the same food. Which principle?",
                 "Competitive exclusion: two species can't occupy the same niche at the same time indefinitely, so "
                 "one dies out (45.1.7–8)."),
                ("Galápagos finches have more different beaks where they live together. What is this called?",
                 "Character displacement: where the species live together, their beaks diverge, so each eats seeds "
                 "of a different size (45.1.8–9)."),
                ("A harmless kingsnake looks like a venomous coral snake. Which mimicry?",
                 "Batesian: a harmless mimic copies a dangerous model, and predators that learned to avoid the "
                 "model avoid the mimic too (45.1.17; p. 842)."),
                ("Clownfish and sea anemones: which symbiosis?",
                 "Commensalism: the clownfish gets shelter, and the anemone is unaffected (45.1.23)."),
                ("What is the difference between the fundamental and the realized niche?",
                 "Fundamental: all the conditions a species could live in with no competitors or predators; realized: where it actually lives, with them present. The fundamental niche tends to be larger (45.1.6)."),
                ("A bumblebee and a yellow jacket look alike, and both sting. Which mimicry?",
                 "Müllerian: both share the defense, so one warning look protects both (45.1.17–18)."),
                ("Cattle egrets eat the insects cattle flush out, and also remove the cattle's ectoparasites. Commensalism or mutualism?",
                 "The feeding alone would be commensalism; removing the ectoparasites makes it mutualism (45.1.23–24)."),
                ("Why do snowshoe hare and lynx numbers cycle?",
                 "Predator and prey numbers affect each other, and the plants the hares eat play a part too (45.1.13; p. 841)."),
            ]},
        ],
        2: [
            {"big": "Communities change over time as one set of species replaces another. Succession starts on "
                    "bare rock (primary) or on soil left after a disturbance (secondary)."},
            ("Succession", [
                "A change in a community through a series of species replacements is **ecological succession** "
                "(45.2.28).",
                "**Primary succession** starts where there is no soil: wind, water and other abiotic factors "
                "form soil from exposed rock (45.2.28).",
                "Example, as glaciers retreated at Glacier Bay, Alaska: lichens and mosses invade the bare rock → "
                "small bushes grow in the new soil → fast-growing alder trees add nutrients → a spruce and "
                "hemlock forest grows (45.2.29).",
                "**Secondary succession** follows a disturbance on existing soil: grasses → low shrubs → high "
                "shrubs → a mix of shrubs and trees → low trees → high trees → a climax community (45.2.28, "
                "45.2.30).",
                "The first producers to move into an area are **pioneer species**, like the lichens and mosses on "
                "bare rock (45.2.28, 45.2.29).",
            ]),
            {"fig": (45, 29), "caption": "Primary succession at Glacier Bay: follow the four stages from bare rock "
                                         "with lichens to a high forest."},
            {"fig": (45, 30), "caption": "Secondary succession on existing soil: read the strip along the bottom, from grasses "
                                         "through shrubs and low trees to high trees and a climax community."},
            ("Models of succession", [
                "**Climax community** model: succession in an area leads to a mature, stable community; climate "
                "and soil decide whether it ends as desert, grassland or forest (45.2.31).",
                "**Facilitation model**: each stage makes it easier for the next stage's organisms to move in and "
                "replace it (45.2.31).",
                "**Inhibition model**: the first colonists hold others back until the colonists are damaged or "
                "die (45.2.32).",
                "**Tolerance model**: different plants colonize at the same time, and chance decides which seeds "
                "arrive first. It accounts for the grass, shrub, forest sequence often seen (45.2.32).",
                "Open question: we don't know whether succession has an endpoint, because the process may not be "
                "complete on Earth (45.2.32).",
            ]),
            ("Traps", [
                "Primary succession = no soil at the start (bare rock); secondary = soil already there (after a "
                "fire or farming).",
                "Facilitation (earlier species help later ones) vs inhibition (earlier species block them) vs "
                "tolerance (different plants colonize at the same time; chance decides).",
            ]),
            {"check": [
                ("You find lichens growing on bare rock left by a retreating glacier. Which kind of succession is "
                 "this, and what are the lichens called?",
                 "Primary succession, because there is no soil yet; the lichens are pioneer species, the first "
                 "producers to move in (45.2.28–29)."),
                ("Which model says each stage paves the way for the next?",
                 "Facilitation: each stage makes it easier for the next stage's organisms to move in (45.2.31)."),
                ("Which model says chance decides which seeds arrive first?",
                 "Tolerance: different plants colonize at the same time, and chance decides which seeds arrive "
                 "first (45.2.32)."),
                ("You watch an abandoned farm field fill with grasses, then shrubs, then trees. Which kind of "
                 "succession is this?",
                 "Secondary succession: the soil was already there (45.2.28, 45.2.30)."),
            ]},
        ],
        3: [
            {"big": "Energy enters an ecosystem as sunlight, passes from producers to consumers, and leaves as heat: "
                    "it flows one way. Chemicals such as carbon, nitrogen and phosphorus cycle again and again "
                    "between living things and the environment."},
            ("Who's who in an ecosystem", [
                "The nonliving parts of an ecosystem (atmosphere, water, soil) are its **abiotic components**; the "
                "living things are its **biotic components**, sorted by how they get food (45.3.33).",
                "Organisms that make organic nutrients from inorganic ones, using an outside energy source, are "
                "**autotrophs**, the **producers**. They make food for themselves and for the rest of the "
                "community (45.3.34).",
                "Producers that use sunlight are **photoautotrophs**: land plants and algae such as diatoms "
                "(45.3.34, 45.3.35).",
                "Some bacteria get energy by oxidizing inorganic compounds: **chemoautotrophs**. They support the "
                "communities at hydrothermal vents in the deep sea (45.3.34).",
                "Organisms that need ready-made organic nutrients are **heterotrophs**, the **consumers** "
                "(45.3.36).",
                "Word roots: heterotroph is from Greek hetero, “different”, and trophe, “food” (textbook p. 317). "
                "The same trophe gives the trophic level, a feeding level (45.3.48).",
                "**Herbivores** eat plants and algae (caterpillars, rabbits); **carnivores** eat other animals "
                "(snakes, hawks); **omnivores** eat both (45.3.36–38).",
                "**Detritivores** eat **detritus**, decomposing organic matter (earthworms). **Decomposers** "
                "(bacteria, fungi such as mushrooms) break detritus down and release inorganic substances that "
                "plants take up again (45.3.36, 45.3.39; p. 848).",
            ]),
            ("Energy flow", [
                "Energy flow begins when producers absorb solar energy and make organic nutrients by "
                "photosynthesis (45.3.40).",
                "Producers use much of it themselves, so only part passes to consumers; only a small part of what "
                "lower-level consumers eat reaches higher-level carnivores (45.3.40).",
                "Where it goes: each organism uses energy for its own metabolism, growth and reproduction; more "
                "is lost in excretion, defecation and organisms that die uneaten (45.3.42).",
                "Example: only about 10% of the food energy a herbivore takes in passes on to carnivores. Much "
                "goes to detritus feeders, and much is used in cellular respiration and lost as heat (45.3.43).",
                "In the end, all the energy dissipates into the environment as heat (45.3.40, 45.3.41).",
                "Chain: sunlight → producers (photosynthesis) → herbivores → carnivores, with energy lost as heat "
                "at every step (45.3.40–41).",
                "Analogy: energy is like fuel burned on a trip, used once; chemicals are like returnable bottles, "
                "used again and again. It breaks down because chemicals change form as they cycle (CO₂ into "
                "sugar and back).",
            ]),
            {"fig": (45, 43), "caption": "Where a giraffe's food energy goes: cellular respiration (heat to the environment), "
                                         "growth and reproduction (energy for carnivores), and death, excretion and defecation "
                                         "(energy for detritus feeders)."},
            {"fig": (45, 41), "caption": "The nature of an ecosystem: energy arrows run one way from the sun and end "
                                         "as heat; nutrient arrows loop back to the inorganic nutrient pool."},
            ("Food webs, food chains and trophic levels", [
                "The interconnecting paths of energy flow, who eats whom, form a **food web** (45.3.44).",
                "A **grazing food web** starts with a producer: oak leaves eaten by insects, rabbits and deer; nuts "
                "eaten by birds, chipmunks and mice, which are omnivores because they also eat caterpillars "
                "(45.3.44, 45.3.45).",
                "A **detrital food web** starts with detritus: detritus → earthworms → carnivorous invertebrates "
                "→ shrews or salamanders (45.3.46).",
                "The two webs are joined, because detrital-web animals become food for aboveground carnivores. "
                "In a forest, more energy may flow through the detrital web than the grazing web (45.3.46).",
                "A single path of energy flow is a **food chain**. A **trophic level** is a feeding level: all the "
                "organisms that feed at the same step of a chain (45.3.48).",
            ]),
            {"fig": (45, 47), "caption": "Grazing (top) and detrital (bottom) food webs in a forest: find where a "
                                         "detrital-web animal is eaten by a grazing-web carnivore."},
            ("Ecological pyramids", [
                "Only about 10% of the energy of one trophic level is available to the next (45.3.49).",
                "Example: herbivores eating 1,000 kg of plants make about 100 kg of herbivore tissue, then 10 kg "
                "of carnivore, then 1 kg of top carnivore (p. 851).",
                "Why it matters: that is why a food web can support few top-level carnivores (45.3.49).",
                "An **ecological pyramid** shows these losses, level by level. It can be based on the number of "
                "organisms or on the biomass at each level (45.3.49).",
                "**Biomass** is the number of organisms × the dry weight of the organic matter in one organism "
                "(45.3.51).",
                "Example: in a Florida bog, producers 809 g/m², herbivores 37, carnivores 11, top carnivores "
                "1.5 (45.3.50).",
                "In water, the pyramid can be **inverted**: zooplankton (herbivores) can outweigh the "
                "phytoplankton (algae) because the algae are eaten so fast (45.3.51, 45.3.52).",
            ]),
            {"fig": (45, 50), "caption": "A pyramid of biomass (Florida bog): 809 g/m² of autotrophs at the base, then 37 of "
                                         "herbivores, 11 of carnivores and 1.5 of top carnivores."},
            {"fig": (45, 52), "caption": "An inverted pyramid of biomass: the wide zooplankton bar sits on the narrow "
                                         "phytoplankton bar it feeds on."},
            ("Chemical cycling", [
                "The pathways by which chemicals circulate through ecosystems, through both living and nonliving "
                "(geologic) parts, are **biogeochemical cycles**: water, carbon, phosphorus, nitrogen (45.3.53).",
                "A **reservoir** holds a chemical that is normally unavailable to producers: carbon in calcium "
                "carbonate shells on the ocean floor, fossil fuels, minerals in rocks (45.3.54, 45.3.55).",
                "An **exchange pool** is a source organisms generally take chemicals from: the atmosphere, soil, "
                "water (45.3.54, 45.3.55).",
                "Chemicals can also stay in the **biotic community**, passing along food chains and perhaps never "
                "entering a pool (45.3.54).",
                "Human activities cause pollution because they upset the normal balance, moving chemicals from "
                "reservoirs and pools into the community (45.3.54, 45.3.55).",
            ]),
            {"fig": (45, 55), "caption": "The model for chemical cycling: reservoirs, exchange pools and the biotic "
                                         "community; the purple arrows are human activities."},
            ("The four cycles", [
                "**Water cycle**: water evaporates → it rises, cools and condenses → it falls as precipitation → "
                "on land it soaks into the ground or runs into surface waters and aquifers → it returns to the "
                "ocean (45.3.56). Plants add water vapor by transpiration (45.3.57).",
                "The amount of a substance moving from one part of the environment to another in a set time is "
                "its **transfer rate** (45.3.56).",
                "**Carbon cycle**: CO₂ in the atmosphere is the exchange pool. Photosynthesis takes it in; "
                "respiration returns it. In water, CO₂ forms bicarbonate ions, in balance with the CO₂ in the "
                "air (45.3.58, 45.3.59).",
                "Burning fossil fuels and forests has raised atmospheric CO₂ every year (45.3.58, 45.3.59).",
                "**Phosphorus cycle**: it has no atmospheric part. Chain: geologic uplift brings ocean sediments "
                "onto land → rocks weather and release phosphate ions into the soil → plants take them up → "
                "animals eat the plants → death and decay return phosphate to the soil (45.3.61, 45.3.62).",
                "Some phosphate runs off into water. Too much causes **eutrophication**, overenrichment of "
                "waterways (45.3.61).",
                "**Nitrogen cycle**, first the forms of nitrogen: nitrogen gas (N₂) makes up about 78% of the air, but "
                "plants can't use it; they use ammonium (NH₄⁺) and nitrates (NO₃⁻) (45.3.63; p. 855).",
                "Bacteria fix the air's N₂ into ammonium; some live in nodules on legume roots. That is "
                "**nitrogen fixation** (45.3.63).",
                "Making nitrates, which plants also use, is **nitrification**. Plants taking up ammonium and "
                "nitrates to make proteins and nucleic acids is **assimilation**. Turning nitrate back into "
                "nitrogen gas is **denitrification** (45.3.63, 45.3.64).",
                "Chain: N₂ in the air → (nitrogen fixation, by bacteria) ammonium → (nitrification) nitrates → "
                "(assimilation) plant proteins → animals → (decomposers) ammonium again; denitrification returns "
                "nitrates to the air as N₂ (45.3.63–64).",
                "**Acid deposition**: nitrogen oxides and sulfur dioxide from burning fossil fuels combine with "
                "water vapor into acids. They kill trees, harm lakes and forests, reduce crop yields and corrode "
                "marble, metal and stonework (45.3.65).",
            ]),
            {"fig": (45, 57), "caption": "The water cycle: follow evaporation from the ocean, transport of the vapor over land by "
                                         "wind, precipitation, transpiration from plants, and runoff and groundwater back to the "
                                         "sea."},
            {"fig": (45, 59), "caption": "The carbon cycle: CO₂ in the atmosphere at the top. Photosynthesis takes it in; "
                                         "respiration, decay and combustion (purple: human) return it; in the ocean it becomes "
                                         "bicarbonate and CaCO₃."},
            {"fig": (45, 62), "caption": "The phosphorus cycle has no atmosphere box: follow phosphate from rock (weathering, "
                                         "mining, fertilizer) into the soil, plants, animals and decomposers, then by runoff into "
                                         "the water and the sediments."},
            {"fig": (45, 64), "caption": "The nitrogen cycle: follow N₂ from the air through fixation (to "
                                         "ammonium), nitrification (to nitrates) and denitrification (back to N₂)."},
            ("The greenhouse effect", [
                "Gases such as carbon dioxide, nitrous oxide and methane let sunlight through but hinder the "
                "escape of infrared rays (heat) back into space, trapping heat: the **greenhouse effect**. It "
                "leads to **global warming** and climate change (45.3.60; p. 854).",
                "Chain: burning fossil fuels and forests → more CO₂ in the air → more heat kept in → Earth warms, "
                "the polar regions most → glaciers melt → the sea level rises → seawater floods coastal farmland "
                "(45.3.59–60).",
            ]),
            ("Traps", [
                "Energy flows (one way, lost as heat); chemicals cycle. Energy is not recycled.",
                "Detritivores eat detritus (earthworms); decomposers break it down chemically (bacteria, fungi).",
                "Food chain = one path; food web = all the interconnected paths.",
                "Reservoir = unavailable store (shells, fossil fuels); exchange pool = available source (air, "
                "soil).",
                "Nitrogen fixation (N₂ to ammonium) vs nitrification (to nitrates) vs denitrification (nitrate to "
                "N₂) vs assimilation (uptake by plants).",
                "The phosphorus cycle has no atmospheric part; the carbon and nitrogen cycles do.",
                "Greenhouse gases hinder the escape of heat into space; they don't reflect it back (45.3.60 is "
                "corrected).",
                "Common mistake: assuming the producers have the most biomass in water too. There the pyramid can "
                "be inverted (45.3.51).",
            ]),
            {"check": [
                ("What share of one trophic level's energy is available to the next?",
                 "About 10%: the rest is used by the organisms themselves, mostly lost as heat, or goes to "
                 "detritus (45.3.43, 45.3.49)."),
                ("Bacteria at deep-sea vents make food from inorganic compounds. What are they?",
                 "Chemoautotrophs: producers that get their energy by oxidizing inorganic compounds instead of "
                 "using light (45.3.34)."),
                ("Which process returns nitrogen to the atmosphere?",
                 "Denitrification: bacteria turn nitrates back into nitrogen gas (45.3.63–64)."),
                ("Name a reservoir and an exchange pool of carbon.",
                 "Reservoir: calcium carbonate shells or fossil fuels; exchange pool: the atmosphere "
                 "(45.3.54–55)."),
                ("Why can a pyramid of biomass be inverted in water?",
                 "The zooplankton can outweigh the phytoplankton they eat, because the algae are eaten so fast (45.3.51–52)."),
                ("Which cycle has no atmospheric part?",
                 "The phosphorus cycle: phosphate moves from rock to soil, organisms and water, and back to rock "
                 "through sediments, with no stage in the air (45.3.61–62)."),
                ("Earthworms eating dead leaves on a forest floor belong to which food web?",
                 "The detrital food web: it starts with detritus (the dead leaves), not with a living producer "
                 "(45.3.46)."),
            ]},
        ],
        4: [
            {"big": "Today's climate change is most likely caused by humans and is faster than anything in the last "
                    "1,300 years. Natural processes release CO₂ in balance; fossil fuels add more than Earth's "
                    "cycles can absorb."},
            ("Causes", [
                "The current changes are most likely human-induced (45.4.66).",
                "The big contributors: carbon dioxide, nitrous oxide, **chlorofluorocarbons (CFCs)**, methane and "
                "even water vapor. Some are natural; others come from, or are increased by, humans (45.4.66).",
                "Cellular respiration and decomposition release CO₂ without upsetting the balance; burning fossil "
                "fuels adds more than Earth's natural cycles can recycle (45.4.67).",
                "Sources of the other gases: nitrous oxide from large-scale agriculture and fossil fuels; CFCs, "
                "synthetic industrial compounds that also destroy the ozone layer; methane from livestock, "
                "landfills and agriculture (45.4.67).",
                "Destroying rain forests contributes too (45.4.68).",
            ]),
            {"fig": (45, 68), "caption": "A rain forest after cutting and burning: destroying rain forests adds to climate change."},
            ("What people can do", [
                "Look for ENERGY STAR products, use power-saving features, reduce, reuse and recycle, and "
                "advocate wiser energy use (45.4.69).",
                "It has worked before: choices and regulation cut ozone-depleting chemicals, and the ozone layer "
                "is repairing (45.4.69).",
                "Energy Guide labels show an appliance's yearly energy use and operating cost, so models can be "
                "compared before buying (45.4.70).",
            ]),
            {"fig": (45, 70), "caption": "An Energy Guide label: the model's yearly energy use (kWh) on a scale from least to "
                                         "most, and its estimated yearly operating cost."},
            ("Traps", [
                "Greenhouse effect (heat trapped) vs ozone depletion (UV shield destroyed by CFCs): CFCs do both.",
                "Natural CO₂ release (respiration, decay) is balanced; the extra from fossil fuels isn't.",
            ]),
            {"check": [
                ("Name three greenhouse gases and a source of each.",
                 "CO₂ (fossil fuels), methane (livestock, landfills), nitrous oxide (agriculture) (45.4.67)."),
                ("Which greenhouse gases also destroy the ozone layer?",
                 "CFCs: synthetic industrial compounds that trap heat and also destroy the ozone layer (45.4.67)."),
                ("Why does burning fossil fuels upset the carbon balance when respiration doesn't?",
                 "Respiration and decomposition release CO₂ without upsetting the balance; fossil fuels add more than Earth's natural cycles can recycle (45.4.67)."),
            ]},
        ],
    },
    "look_up": [
        "Each interaction and model in one place: the lookup tables (competition, prey defenses, symbiosis, "
        "succession models, cycles).",
        "The Florida bog biomass numbers: 45.3.50.",
    ],
}

# ======================================================================== Ch 46
QUICK_GUIDE[46] = {
    "intro": [
        "**What this chapter is about.** The big picture: why different places on Earth have different climates, "
        "and the major ecosystems that result. On land these are the **biomes** (tundra, forests, grasslands, "
        "deserts...); in water, the freshwater and saltwater ecosystems (46.1.3, 46.2.14, 46.3.38).",
        "**The chain of causes.** Sunlight and Earth's tilt set the temperature; rising and sinking air sets the "
        "rainfall; temperature and rainfall set the climate; and the climate decides which biome grows where "
        "(46.1.3, 46.2.14).",
    ],
    "sections": {
        1: [
            {"big": "Climate comes mainly from temperature and rainfall. Both depend on how much sunlight a place "
                    "gets, how air rises and sinks around the globe, the land's shape, and nearby water."},
            ("Climate and sunlight", [
                "The usual weather of a region over a long time is its **climate**; the conditions over a short "
                "time are its **weather** (46.1.3).",
                "Climate is set mainly by temperature and rainfall. These depend on how solar radiation is spread "
                "over Earth (because of its tilt), on **topography** (the physical features of the land) and on "
                "nearby bodies of water (46.1.3, 46.1.10).",
                "The equator gets direct sunlight; the poles get indirect sunlight, spread over a wider area, so "
                "they are colder (46.1.4, 46.1.8).",
                "The warm band around the equator is the **tropics**. The cooler zones north of 23.5° N and south "
                "of 23.5° S are the **temperate regions** (46.1.4).",
                "Why there are seasons: Earth is tilted, so as it orbits the sun, first one hemisphere and then "
                "the other tilts toward the sun. There are seasons everywhere except at the equator (46.1.4, "
                "46.1.8).",
            ]),
            {"fig": (46, 8), "caption": "Earth's orbit through the year: see which hemisphere tilts toward the sun in "
                                        "June and December."},
            ("Rising and sinking air", [
                "Warm, moist air rises at the equator, moves toward the poles, cools and sinks. Rising air makes "
                "zones of low air pressure (46.1.4, 46.1.5).",
                "Earth's rotation breaks this flow into three large **circulation cells** in each hemisphere "
                "(46.1.4).",
                "The air sinks at about 30° N and S. As it sinks it warms and stays dry, making high-pressure "
                "zones of low rainfall: the deserts of Africa, Australia and the Americas lie there (46.1.5).",
                "At about 60° N and S, air rises and cools again: a low-pressure zone with high rainfall, which "
                "supports the great temperate forests (46.1.5).",
                "The poles are high-pressure areas with little precipitation (46.1.5).",
                "Chain: the sun heats the equator most → warm, moist air rises → it cools and drops its rain → "
                "the dry air moves toward the poles and sinks near 30° → it warms and takes up moisture: deserts "
                "(46.1.4–5, 46.1.9).",
            ]),
            ("Global winds", [
                "Because Earth rotates, winds bend: clockwise in the Northern Hemisphere, counterclockwise in the "
                "Southern (46.1.6).",
                "At the equator are the **doldrums**, a region of calm winds (46.1.7).",
                "Between the doldrums and 30° blow the **trade winds**, from the east-northeast (north) and "
                "east-southeast (south). The east coasts of continents at these latitudes are wet (46.1.6, "
                "46.1.7, 46.1.9).",
                "Between 30° and 60°, the strong **prevailing westerlies** blow from west to east. They make west "
                "coasts wet, e.g. the evergreen forests of the Pacific Northwest (46.1.7).",
                "Nearer the poles, the weaker **polar easterlies** blow from east to west (46.1.7).",
            ]),
            {"fig": (46, 9), "caption": "Global wind circulation: match each wind belt (doldrums, trade winds, "
                                        "westerlies) to its latitudes, and see where air rises and sinks."},
            ("Mountains and water", [
                "At a coastal mountain range: wind from the sea rises up the **windward side** → it "
                "cools and drops its rain → the air descends the far, interior **leeward side** → it absorbs "
                "moisture → dry, clear weather with little rain. That dry area is the **rain shadow** (46.1.10, "
                "46.1.11).",
                "Analogy: the rising air is wrung out like a sponge on the windward side, so little water is left "
                "for the leeward side. It breaks down because the descending air also warms and takes up "
                "moisture, which a sponge can't do.",
                "The ocean's temperature is more stable than the land's, because water gains and loses heat more "
                "slowly (46.1.12).",
                "By day the land warms faster, its air rises, and a cool **sea breeze** blows in; at night the "
                "breeze blows from the land toward the sea (46.1.12).",
                "**Monsoon climate** (India, southern Asia): the land heats faster than the ocean → warm air "
                "rises over the land → cooler, wet ocean air flows in to replace it → that air rises and drops "
                "its moisture as the monsoon rains (46.1.13).",
                "The **lake effect** is similar: cold winter winds warm up and pick up moisture over the Great "
                "Lakes, then drop it as heavy snow, as in Buffalo, New York (46.1.13).",
            ]),
            {"fig": (46, 11), "caption": "A rain shadow: follow the moist air up the windward side (rain) and down "
                                         "the leeward side (dry)."},
            ("Traps", [
                "Climate = long-term; weather = short-term.",
                "Windward = wet side; leeward = dry side (the rain shadow).",
                "Rising air = low pressure, rain (equator, 60°); sinking air = high pressure, dry (30°, poles).",
                "Trade winds: between the equator and 30°, from the east. Westerlies: 30–60°, from the west.",
            ]),
            {"check": [
                ("Why are the major deserts near 30° N and S?",
                 "Dry air sinks and warms there: high pressure, low rainfall (46.1.5)."),
                ("Which side of a coastal mountain range is in the rain shadow?",
                 "The leeward side: the air dropped its rain on the windward side, and as it descends it absorbs "
                 "moisture (46.1.10)."),
                ("What causes the seasons?",
                 "The tilt of Earth's axis: as Earth orbits the sun, first one hemisphere, then the other, tilts "
                 "toward the sun (46.1.4, 46.1.8)."),
                ("Calm winds at the equator are the ...?", "Doldrums (46.1.7)."),
                ("Why does the Pacific Northwest have wet evergreen forests?",
                 "The prevailing westerlies bring moist air to the west coast (46.1.7)."),
                ("What causes India's monsoon rains?",
                 "The land heats faster than the ocean; warm air rises over the land and wet ocean air replaces it, dropping its moisture as it rises (46.1.13)."),
                ("You move to Buffalo, New York, and the winters bury you in snow. Why?",
                 "The lake effect: cold winds pick up moisture over the Great Lakes and drop it as snow (46.1.13)."),
            ]},
        ],
        2: [
            {"big": "A biome is a major land ecosystem set mainly by climate. Moving from the equator toward the "
                    "pole, or up a mountain, the biomes change in the same order, because the temperature drops."},
            ("Biomes and the pattern", [
                "A major land ecosystem with its own climate, geography and mix of plants and animals is a "
                "**biome** (46.2.14).",
                "Biomes are spread in a clear pattern, set mainly by climate (temperature and rainfall). Latitude "
                "(distance from the equator) and altitude (height) change the temperature (46.2.14, 46.2.15).",
                "From the equator to the North Pole the order is generally: tropical rain forest, temperate deciduous forest, coniferous "
                "forest, tundra (46.2.14).",
                "The same sequence appears going up a mountain. There the coniferous forest is a **montane "
                "coniferous forest**, and the tundra near the peak is **alpine tundra** (46.2.14, 46.2.17).",
                "Rainfall matters too, which is one reason grasslands, not forests, sometimes grow at the base of "
                "mountains (46.2.17).",
                "Pattern: temperature sets the band (tropical, temperate, cold); within a band, rainfall decides "
                "forest, grassland or desert, with desert where the rain is least (46.2.15; p. 881).",
            ]),
            {"fig": (46, 16), "caption": "World map of the biomes: find the deserts in bands near 30° N and S and the tropical "
                                         "rain forests around the equator."},
            {"fig": (46, 17), "caption": "Biomes by latitude (left to right) and by altitude (up the mountain): line "
                                         "up the two sequences and see that they match."},
            {"fig": (46, 15), "caption": "Each biome by its yearly temperature (vertical) and rainfall (horizontal): "
                                         "find the cold top (tundra), the dry left strip (desert) and the warm, wet "
                                         "corner (tropical rain forest)."},
            ("The cold biomes: tundra and coniferous forest", [
                "**Arctic tundra** circles the Northern Hemisphere just south of the ice-covered polar seas: cold "
                "and dark much of the year, with long winters, short summers and only about 20 cm of rain a year "
                "(46.2.18).",
                "Only the top, nutrient-poor layer of soil thaws. Below it, the **permafrost** stays frozen, so "
                "roots can't get through, and with the short growing season there are no trees (46.2.18).",
                "Tundra plants are mostly lichens, mosses, grasses and low shrubs; caribou feed on them in summer "
                "and migrate south for the winter. Few animals live there year-round (46.2.18, 46.2.19).",
                "**Coniferous forests** have long, cold, snowy winters and warm, humid summers, with cone-bearing "
                "trees. They grow in three places: the taiga, near mountaintops (montane), and along the Pacific "
                "coast of North America (46.2.20).",
                "The **taiga** circles the far north of North America and Eurasia: spruce, pine and fir, about 11% "
                "of Earth's land (46.2.20, 46.2.21).",
                "Why the trees cope: thick coverings on leaves and bark, and needles that hold up under heavy snow "
                "(46.2.21).",
                "Taiga animals: birds, bears, deer, moose, beavers, muskrats, wolves. There is no taiga in the "
                "Southern Hemisphere: no large landmasses lie at that latitude (46.2.21).",
                "The **temperate rain forest** of the Pacific Northwest is an evergreen coniferous forest with "
                "plentiful rain (moist Pacific winds hit the coastal mountains) and some of the tallest conifers, "
                "coastal redwoods. It is an old-growth forest: some trees are 800 years old. The endangered "
                "northern spotted owl lives there (46.2.23).",
            ]),
            {"fig": (46, 19), "caption": "Tundra: its map across the far north (a), the treeless land (b) and a bull caribou (c)."},
            {"fig": (46, 22), "caption": "Taiga: its map, a band across northern North America and Eurasia (a), spruce trees (b) "
                                         "and a bull moose (c)."},
            ("Temperate deciduous forest", [
                "It lies south of the taiga in eastern North America, eastern Asia and much of Europe: a moderate "
                "climate, 75–150 cm of rain a year, clear seasons and a growing season of 140–300 days (46.2.24).",
                "Its broad-leaved trees (oak, beech, sycamore, maple) are **deciduous**: they drop their leaves in "
                "the fall and regrow them in the spring (46.2.24).",
                "The forest is layered (**stratification**): the tallest trees form the **canopy**, shorter trees "
                "the **understory**, then shrubs and herbaceous plants, with mosses, lichens and ferns on the "
                "floor. The layers give insects and birds many habitats (46.2.25).",
                "Fallen leaves form **humus**, which makes the soil fertile (46.2.25).",
            ]),
            {"fig": (46, 26), "caption": "Temperate deciduous forest: its map (a), the forest in its fall colors (b) and a bobcat "
                                         "(c)."},
            ("Tropical rain forest", [
                "It grows near the equator: warm, over 190 cm of rain a year and 12 hours of sunlight a day. It is "
                "the richest land biome, with about half of Earth's biodiversity (46.2.27).",
                "Three levels (forest floor, understory, canopy); most animals live in the trees, and insects "
                "abound (46.2.27, 46.2.29).",
                "**Epiphytes** grow on other plants but usually have their own roots, which take moisture and minerals "
                "from the air: bromeliads, orchids, ferns. **Lianas** are woody vines that climb into the canopy "
                "(46.2.27, 46.2.29).",
                "Paradox: the forest is lush, yet its soil is poor, because nutrients are recycled so fast (46.2.28).",
                "**Slash-and-burn agriculture**: cutting and burning trees so the ash feeds crops for a few years; "
                "it works only on a small scale (46.2.28).",
                "Iron and aluminum oxides leave a reddish soil, **laterite**. Once the trees are cleared, it bakes "
                "brick-hard in the sun and can't support crops (46.2.28).",
            ]),
            {"fig": (46, 29), "caption": "The levels of a tropical rain forest: find the forest floor, the "
                                         "understory with its lianas and epiphytes, and the canopy."},
            {"fig": (46, 30), "caption": "Tropical rain forest: its map around the equator (a), an epiphyte growing on a broadleaf "
                                         "evergreen (b) and a jaguar (c)."},
            ("Shrubland, grassland and desert", [
                "**Shrubland** tends to have dry summers and wet winters. Shrubs are woody but shorter than trees, with no "
                "large central trunk; their small, thick, waxy evergreen leaves hold moisture (46.2.31).",
                "California's dense shrubland is the **chaparral**. It burns easily: many seeds need fire's heat "
                "to germinate, and other shrubs sprout from the roots after a fire. Animals: mule deer, rodents, "
                "lizards, the greater roadrunner (46.2.31, 46.2.32).",
                "**Grasslands** get over 25 cm of rain a year, usually too little for trees. Grasses tolerate "
                "grazing, flooding, drought and fire; their seasonal growth means animals migrate or hibernate "
                "(46.2.33).",
                "**Temperate grasslands (prairies)** have very cold winters and hot, dry summers; their fertile "
                "soil has mostly been turned into farmland. American bison are being reintroduced into some areas "
                "(46.2.33, 46.2.34).",
                "**Savannas** have a cool dry season and a hot rainy season: wide grasslands with few trees, such "
                "as acacias, and many large mammals (46.2.33, 46.2.35).",
                "**Deserts** lie near 30° N and S and cover nearly 30% of the land: under 25 cm of rain a year, "
                "hot days (no clouds) and cold nights (heat escapes) (46.2.36).",
                "Desert plants: thick epidermis, water-storing **succulent** stems and leaves, and fast seed "
                "setting in spring. Animals (reptiles, insects) are nocturnal or burrowing, with a protective "
                "covering; others include snakes, rodents, hawks and the kit fox (46.2.36, 46.2.37).",
            ]),
            {"fig": (46, 32), "caption": "Shrubland: its map, narrow strips on several continents (a), shrubland on hills (b) and "
                                         "a greater roadrunner (c)."},
            {"fig": (46, 34), "caption": "Temperate grassland: its map (a), a tallgrass prairie (b) and an American bison (c)."},
            {"fig": (46, 35), "caption": "Savanna: its map (a), acacia trees (b) and large mammals at a water hole (c)."},
            {"fig": (46, 37), "caption": "Desert: its map near 30° N and S (a), desert plants (b) and a kit fox (c)."},
            ("Traps", [
                "Arctic tundra (far north) vs alpine tundra (mountaintops); taiga vs montane coniferous forest: "
                "the same biome type by latitude or by altitude.",
                "Temperate rain forest (coniferous, Pacific Northwest) vs tropical rain forest (broadleaf, "
                "equator).",
                "Rich forest, poor soil: tropical rain forest soil is nutrient-poor (46.2.28).",
                "Canopy = top layer; understory = below it.",
                "Common mistake: thinking the tundra has no plants. It has lichens, mosses, grasses and low "
                "shrubs; it lacks trees (46.2.18).",
                "Prairie (temperate grassland) vs savanna (tropical grassland with scattered trees).",
                "Myth: a desert is hot day and night. Fact: its nights are cold, because heat escapes without cloud "
                "cover (46.2.36).",
            ]),
            {"check": [
                ("Name the biomes from the equator to the North Pole.",
                 "Tropical rain forest, temperate deciduous forest, coniferous forest, tundra (46.2.14)."),
                ("Why are there no trees in the tundra?",
                 "Short growing season, and roots can't get through the permafrost (46.2.18)."),
                ("Why is tropical rain forest soil poor?",
                 "Nutrients are recycled so fast into the plants that little stays in the soil (46.2.28)."),
                ("Plants that grow on trees but take water from the air?",
                 "Epiphytes: they grow on other plants without parasitizing them, and their roots take moisture "
                 "and minerals from the air (46.2.27, 46.2.29)."),
                ("Going up a mountain, what takes the place of the taiga and of the arctic tundra?",
                 "Montane coniferous forest and alpine tundra (46.2.14, 46.2.17)."),
                ("Which biome burns easily, with seeds that need fire's heat to germinate?",
                 "Shrubland, such as California's chaparral (46.2.31)."),
                ("Prairie or savanna: which has scattered trees such as acacias and a hot rainy season?",
                 "Savanna: a grassland with few trees and a hot rainy season; a prairie has cold winters and hot, "
                 "dry summers (46.2.33, 46.2.35)."),
                ("What is laterite, and why does it matter?",
                 "Reddish rain-forest soil with iron and aluminum oxides; once the trees are cleared it bakes brick-hard and can't support crops (46.2.28)."),
            ]},
        ],
        3: [
            {"big": "Water moves from the mountains to the sea, through streams, lakes, wetlands and estuaries into "
                    "the ocean. Each stop has its own conditions and life: lakes are layered by temperature, "
                    "estuaries are nurseries, and the ocean is zoned by depth and light."},
            ("Fresh water on its way to the sea", [
                "Aquatic ecosystems are fresh water (inland) or salt water (46.3.38).",
                "Seawater evaporates, leaving its salts behind; the fresh water falls as rain (46.3.38).",
                "Some rainwater **percolates**, sinks into the ground, and saturates it: that layer is the "
                "**groundwater table (water table)**. Underground rivers are **aquifers** (46.3.38).",
                "Gravity returns fresh water to the sea through streams, rivers, lakes and ponds (46.3.38, "
                "46.3.39).",
                "Along the way it picks up nutrients and pollutants and drops them in the estuary, which may "
                "damage coral reefs (46.3.39).",
                "Mountain streams form from melting snow and ice: cold, low in nutrients and biodiversity "
                "(mayflies, trout). The water warms and gains nutrients as it flows downhill (46.3.40).",
            ]),
            {"fig": (46, 39), "caption": "Water's path from a mountain stream to the open ocean: name each ecosystem "
                                         "it passes through."},
            ("Lakes", [
                "Lakes are classed by their nutrients. An **oligotrophic** lake has little organic matter and low "
                "productivity: clear water. A **eutrophic** lake has plentiful organic matter and high "
                "productivity: lots of algae (46.3.41, 46.3.42).",
                "A body of water getting a large input of nutrients in a short time undergoes **eutrophication** "
                "(46.3.41).",
                "Why eutrophic lakes suffocate fish: many nutrients → many algae and plants → many decomposers → "
                "the oxygen is used up → little is left for fishes (46.3.42).",
                "In summer a deep temperate lake has three layers: the warm surface **epilimnion** (with oxygen-"
                "releasing phytoplankton), the cooler middle **thermocline**, and the cold bottom **hypolimnion**, "
                "where detritus collects and decomposition uses up oxygen but releases nutrients (46.3.43).",
                "Why the layers stay put: warmer, less dense water floats on colder, denser water (46.3.43).",
                "Analogy: the layers stay apart like oil floating on vinegar. It breaks down because here it is "
                "the same water, separated by temperature, so the layers mix once the temperatures even out (the "
                "overturns).",
                "By late summer the epilimnion runs short of nutrients and the hypolimnion of oxygen (46.3.43).",
                "**Fall overturn**: the surface water cools below the bottom water's temperature → being denser "
                "now, it sinks and the deep water rises → the lake mixes until it is one temperature "
                "(46.3.43–44).",
                "**Spring overturn**: as the ice melts, the cool surface water sinks below the warmer bottom water "
                "(46.3.44).",
                "Why overturn matters: the water circulates through the whole lake, carrying oxygen down to the deep "
                "water and nutrients up to the surface (46.3.45; textbook p. 876).",
            ]),
            {"fig": (46, 42), "caption": "An oligotrophic lake (a), with clear water, and a eutrophic lake (b), covered by a green "
                                         "layer of algae and plants."},
            {"fig": (46, 45), "caption": "A temperate lake's year: summer layers, fall overturn, winter under ice, "
                                         "spring overturn. Compare the summer surface and bottom temperatures."},
            ("Life zones of a lake", [
                "Free-drifting microscopic organisms are **plankton** (Gk. planktos, “wandering”): "
                "**phytoplankton** (Gk. phyton, “plant”), photosynthetic algae, the producers; **zooplankton** (Gk. "
                "zoon, “animal”), tiny animals that eat them (46.3.46; p. 876–877).",
                "The **littoral zone**, near the shore: protozoans, invertebrates, fishes, some reptiles, and "
                "the water strider on the surface (46.3.46, 46.3.47).",
                "The **limnetic zone**, the sunlit open water: small fishes eat plankton and are eaten by larger "
                "fish such as the northern pike (46.3.46, 46.3.47).",
                "The **profundal zone**, below the reach of light: animals feed on debris from above (46.3.46).",
                "The **benthic zone**, the bottom sediment: decomposers break detritus down into nutrients for "
                "the producers (46.3.46).",
            ]),
            {"fig": (46, 47), "caption": "The zones of a lake: locate the littoral (shore), limnetic (sunlit open "
                                         "water), profundal (dark) and benthic (bottom) zones."},
            ("Wetlands, estuaries and shores", [
                "**Wetlands** hold water for part of the year and are classed by their plants (46.3.48).",
                "**Marshes** are often flooded and full of rushes, reeds and grasses: habitat for waterfowl and "
                "small mammals, among the most productive ecosystems. **Swamps** are dominated by woody plants or "
                "shrubs (the American alligator is a top predator). **Bogs** have acidic, nutrient-poor water, "
                "peat and sphagnum moss (46.3.48).",
                "Why wetlands are worth saving: they filter water, break down toxic wastes and extra nutrients, "
                "and soak up floodwaters (46.3.49).",
                "An **estuary** is where fresh water and seawater meet and mix (mudflats, mangrove swamps, rocky "
                "shores). Its organisms must handle changing **salinity** (saltiness) (46.3.50).",
                "Why it is so rich: the sea keeps the river's nutrients from escaping quickly. Nearly two-thirds "
                "of marine fishes and shellfish develop there: the “nursery of the sea” (46.3.50).",
                "The shore between the high- and low-tide marks is the **intertidal zone**. On rocky shores, "
                "barnacles mark the upper zone and brown algae the middle; seaweeds grow below (46.3.51).",
                "On sandy shores, organisms can't attach to the shifting sand, so nearly all the permanent residents "
                "live underground in burrows and tubes: ghost crabs, sandworms, clams (46.3.51; p. 878).",
            ]),
            {"fig": (46, 52), "caption": "Estuary habitats: a mudflat with a flock of birds (a), a mangrove swamp (b) and a rocky "
                                         "shore with sea stars (c)."},
            ("The ocean", [
                "**Coral reefs** are found mostly in shallow, warm, tropical water, built by stony corals with limestone "
                "skeletons (46.3.53).",
                "Corals host microscopic algae, **zooxanthellae**: the corals feed at night and the algae "
                "photosynthesize by day, a mutualism. The algae need sunlight, which is why reefs typically develop in shallow, sunlit water (46.3.53).",
                "The open-ocean waters are the **pelagic zones**, most of the ocean's volume (46.3.54).",
                "The sunlit **epipelagic zone** lacks the inorganic nutrients of coastal waters, so it has less "
                "phytoplankton than they do, but it supports the most life of the three pelagic zones (46.3.54; "
                "p. 879, 882).",
                "The **mesopelagic zone** is darker, with many carnivores; zooplankton and fish migrate up to feed "
                "at night. The **bathypelagic zone** is completely dark except for **bioluminescence**, light made "
                "by living things (46.3.54).",
                "The **abyssal zone**, the deep sea floor: high pressure, extreme cold, and life that depends on "
                "debris sinking from above (46.3.55).",
                "At **hydrothermal vents**, seawater heated to about 350 °C makes hydrogen sulfide, the energy "
                "source of chemoautotrophs. Life can exist there without light because **chemosynthesis** doesn't "
                "need it (46.3.55).",
                "Pollutants become more concentrated at each trophic level of a food web: **biomagnification** "
                "(46.3.55).",
            ]),
            {"fig": (46, 56), "caption": "The ocean zones by depth: match each animal to its zone, from the sunlit "
                                         "epipelagic down to the abyssal floor."},
            ("Ocean currents", [
                "Major currents carry warm water and heat from the equator to cooler places (46.3.57).",
                "The warm **Gulf Stream** brings Caribbean water to the U.S. East Coast and western Europe "
                "(46.3.57).",
                "The cold **Humboldt Current** flows north along South America's west coast (46.3.57).",
                "**Upwelling**: cold offshore winds make cold, nutrient-rich water rise and replace the warm, "
                "nutrient-poor surface water (46.3.57; p. 880–881).",
                "**El Niño–Southern Oscillation**: the Humboldt Current is warmer than usual → upwelling stops → "
                "fisheries decline, and climate changes around the world (46.3.57).",
            ]),
            {"fig": (46, 58), "caption": "Ocean currents: warm ones in red, cold in blue. Find the Gulf Stream and "
                                         "the Humboldt Current."},
            ("Traps", [
                "Oligotrophic = few nutrients, clear; eutrophic = many nutrients, green.",
                "Epilimnion (top, warm) / thermocline (middle) / hypolimnion (bottom, cold).",
                "Littoral (shore) / limnetic (sunlit open water) / profundal (dark) / benthic (bottom).",
                "Marsh (grasses) vs swamp (woody plants) vs bog (acidic, peat, sphagnum).",
                "Estuary = fresh water meets salt water; intertidal zone = between the tides.",
                "Epipelagic (sunlit) / mesopelagic / bathypelagic (dark) / abyssal (the deep floor).",
                "Upwelling brings nutrients up; El Niño stops it.",
            ]),
            {"check": [
                ("What does a lake's fall overturn do?",
                 "The water circulates through the whole lake, so oxygen goes down and nutrients come up (46.3.44–45; "
                 "textbook p. 876)."),
                ("Why are estuaries called the nursery of the sea?",
                 "The sea keeps the river's nutrients from escaping quickly, so the water is rich, and nearly "
                 "two-thirds of marine fishes and shellfish develop there (46.3.50)."),
                ("What do corals and zooxanthellae trade?",
                 "The corals give the algae a home; the algae photosynthesize by day while the corals feed at night "
                 "(mutualism) (46.3.53)."),
                ("How can life exist at hydrothermal vents without light?",
                 "Chemoautotrophs use hydrogen sulfide's energy (chemosynthesis) (46.3.55)."),
                ("You visit a clear lake with little organic matter and few algae. What kind of lake is it?",
                 "Oligotrophic: few nutrients, so low productivity and clear water (46.3.41–42)."),
                ("In which lake zone do plankton and small fishes live?",
                 "The limnetic zone, the sunlit open water, where the phytoplankton can photosynthesize "
                 "(46.3.46–47)."),
                ("What is upwelling, and what stops it?",
                 "Cold, nutrient-rich water rising to replace warm, nutrient-poor surface water; it stops when the Humboldt Current is warmer than usual (El Niño) (46.3.57)."),
            ]},
        ],
    },
    "look_up": [
        "Each biome's rainfall, temperature, plants and animals side by side: the Land biomes table.",
        "Lake layers, lake zones and ocean zones: their lookup tables.",
    ],
}

# ======================================================================== Ch 47
QUICK_GUIDE[47] = {
    "intro": [
        "**What this chapter is about.** Earth is losing species fast, and **conservation biology** studies "
        "biodiversity in order to save it (47.1.5). The chapter asks four questions in order: what biodiversity "
        "is, why it is worth keeping, what is destroying it, and how to protect it.",
        "**The opening example.** Lionfish, top predators on their native reefs, were dumped from aquariums into "
        "the Atlantic around 1985. With no predators there, they spread through the Caribbean by 2000, eat over 50 "
        "kinds of fish, and have reduced coral reef biodiversity (47.1.3, 47.1.4). Keep this story in mind: it "
        "shows an invasive species, one of the causes of extinction in section 3.",
        {"fig": (47, 4), "caption": "The lionfish, an invasive top predator on Atlantic and Caribbean reefs."},
    ],
    "sections": {
        1: [
            {"big": "Biodiversity is the variety of life, counted at three levels: genes, communities and "
                    "landscapes. It is not spread evenly: the tropics and a few hotspots hold far more than their "
                    "share."},
            ("Conservation biology", [
                "Word root: conservation is from Latin conservatio, “keep, save” (textbook p. 884).",
                "The field that studies **biodiversity**, the variety of life on Earth, in order to conserve "
                "natural resources for this and future generations is **conservation biology**. It arose in "
                "response to the extinction crisis (47.1.5).",
                "Its primary goal is managing biodiversity, both by developing scientific concepts and by "
                "applying them to the everyday world (47.1.5).",
                "It joins many fields: basic biology (genetics, ecology, evolutionary biology...) and applied "
                "biology (forestry, fisheries, wildlife management...) (47.1.5, 47.1.8).",
                "Conservation biologists find the source of a problem and plan how to fix it, working with "
                "officials from the local to the federal level and educating the public (47.1.6).",
                "Why keep biodiversity high: it makes ecosystems more stable, which helps human health. Less "
                "biodiversity means less stable ecosystems, often with bad effects for people (47.1.6).",
                "The stakes: 10–20% of living species will most likely go extinct in the next 20 to 50 years "
                "(47.1.7).",
                "Citizens need to understand what biodiversity is and why it matters, what causes extinctions "
                "today, how to prevent them, and what losing biodiversity would mean (47.1.7).",
                "**Bioinformatics**, collecting and analyzing biological information with computers, makes the "
                "data readily available (47.1.7).",
            ]),
            {"fig": (47, 8), "caption": "Conservation biology draws on basic biology (top: genetics, ecology, evolutionary "
                                        "biology...) and applied biology (bottom: forestry, fisheries biology, wildlife "
                                        "management...)."},
            ("Counting biodiversity", [
                "About 8.7 million species are estimated to exist, not counting bacteria and viruses; over "
                "2.1 million have been described, more than half of them insects (47.1.9, 47.1.10; p. 884).",
                "A species in peril of immediate extinction in most or all of its range is **endangered**; one "
                "likely to become endangered soon is **threatened** (47.1.9).",
                "Over 41,000 species worldwide are in danger of extinction (47.1.9; p. 884).",
            ]),
            {"fig": (47, 10), "caption": "Described species by group: animals fill most of the pie, and insects alone are over "
                                         "half of all described species. The slide's counts are older; the textbook's: animals "
                                         "1.56 million, plants 403,800, fungi 148,000, bacteria and archaea 30,000."},
            ("Three levels of biodiversity", [
                "**Genetic diversity**: the genetic variation among members of a population (47.1.11, 47.1.12).",
                "Why it matters: with more of it, some individuals are more likely to survive a change. A small, "
                "isolated population, with little genetic diversity, is more likely to go extinct (47.1.12).",
                "Analogy: genetic diversity is like a spare-parts kit: the more different variants a population "
                "carries, the likelier it is that some individuals fit a new condition. It breaks down because "
                "individuals can't choose their variants; the change itself sorts out who survives.",
                "**Community diversity** depends on how the species of a community interact. An effective "
                "approach is to conserve the species that play a critical role; saving an entire community can "
                "save many species (47.1.13).",
                "Example, at Flathead Lake, Montana: opossum shrimp were added as food for the salmon → instead "
                "the shrimp competed with the salmon for zooplankton → the salmon declined → so did the bald "
                "eagles and bears that eat them (47.1.15).",
                "A group of interacting ecosystems (mountains, rivers, grasslands) is a **landscape**; "
                "**landscape diversity** is biodiversity at that level (47.1.14).",
                "Breaking a landscape into separate patches is **fragmentation**. It cuts reproduction and food "
                "and can disrupt seasonal behaviors; some ecosystems end up linked only by small patches of "
                "undeveloped land (47.1.14).",
                "Common mistake: thinking biodiversity just means the number of species. That is its simplest "
                "level; ecologists count it at three levels: genes, communities and landscapes (47.1.9, 47.1.11).",
            ]),
            {"fig": (47, 15), "caption": "Flathead Lake: follow the opossum shrimp line up after 1981 and the salmon "
                                         "and eagle bars down after 1985."},
            ("Where biodiversity is", [
                "Biodiversity is highest in the tropics and declines toward the poles (47.1.16).",
                "**Biodiversity hotspots** hold a large share of species on a small area: about 44% of higher "
                "plant species and 35% of land vertebrates on about 1.4% of the land. Examples: Madagascar, the "
                "Cape region of South Africa, Indonesia, the California coast, the Great Barrier Reef (47.1.16).",
            ]),
            ("Traps", [
                "Endangered = in peril now; threatened = likely to become endangered.",
                "Genetic diversity (within a population) vs community diversity (species interacting) vs "
                "landscape diversity (several ecosystems).",
                "Described species (about 2 million) vs estimated species (about 8.7 million).",
            ]),
            {"check": [
                ("What are the three levels of biodiversity?",
                 "Genetic, community and landscape diversity (47.1.11)."),
                ("Why is a small, isolated population at risk?",
                 "Its limited genetic diversity makes it less likely that some individuals can survive a change "
                 "(47.1.12)."),
                ("What went wrong at Flathead Lake?",
                 "The introduced opossum shrimp competed with the salmon; salmon, eagles and bears declined "
                 "(47.1.15)."),
                ("A species likely to become endangered in the near future is ...?",
                 "Threatened; an endangered species is in peril of immediate extinction now (47.1.9)."),
                ("Where is biodiversity highest?",
                 "In the tropics; it declines toward the poles (47.1.16)."),
            ]},
        ],
        2: [
            {"big": "Biodiversity is worth money (direct value: medicines, crops, harvests) and services we "
                    "can't easily price (indirect value: clean water, soil, climate, recycling)."},
            ("Direct value", [
                "Species whose products and services have an economic value to humans have **direct value**: "
                "medicinal, agricultural and consumptive use value (47.2.17).",
                "**Medicinal value**: most U.S. prescription drugs came from living organisms, worth over "
                "$350 billion in the textbook. The rosy periwinkle's chemicals treat leukemia and Hodgkin's "
                "disease and have greatly raised children's survival rates. Hundreds of drugs may still be found "
                "in tropical rain forests (47.2.18; p. 886).",
                "The nine-banded armadillo is used in medical research (47.2.19).",
                "**Agricultural value**: wheat, corn and rice came from wild plants, and wild genes still improve "
                "crops (47.2.20).",
                "Animals are the main pollinators of flowering plants. Honeybee pollination supports about "
                "$15 billion of U.S. crops a year, but colony collapse disorder has wiped out over 30% of "
                "commercial honeybees; researchers look to wild bees for mite resistance (47.2.20).",
                "The lesser long-nosed bat pollinates crops (47.2.21).",
                "Natural predators of pests, such as ladybugs eating aphids, are **biological control** (47.2.20, "
                "47.2.21).",
                "**Consumptive use value**: what we harvest from the wild. Most fish and seafood are still caught "
                "rather than farmed by **aquaculture**; wild fruits, skins, fibers, beeswax and seaweed are sold "
                "too (47.2.22).",
            ]),
            {"fig": (47, 19), "caption": "Medicinal value: the rosy periwinkle, a source of medicine (left), and the nine-banded "
                                         "armadillo, used in medical research (right)."},
            {"fig": (47, 21), "caption": "Agricultural value: the lesser long-nosed bat pollinates plants (left); ladybugs control "
                                         "pests such as aphids (right)."},
            {"fig": (47, 23), "caption": "Consumptive use value: a fisherman unloading a net full of wild-caught fish."},
            ("Indirect value", [
                "Services that ecosystems provide without a measurable price have **indirect value** (47.2.24):",
                "Biogeochemical cycles: they supply fresh water, remove CO₂ from the air, take up extra soil "
                "nitrogen and provide phosphate (47.2.25).",
                "Waste recycling: decomposers break dead matter and wastes down into inorganic nutrients for the "
                "producers. Without decomposition, waste would soon cover Earth's surface (47.2.26).",
                "It is cheaper and more efficient to give partially treated wastewater to plants and trees and "
                "let soil bacteria finish cleaning it; communities can even break down or lock up pollutants such "
                "as heavy metals and pesticides (47.2.26).",
                "Fresh water: the water cycle keeps supplying it, and freshwater ecosystems give us many food "
                "species. Forests soak up rain and keep releasing it for days or weeks after the rain stops, "
                "which reduces flooding (47.2.27).",
                "Soil: intact ecosystems hold soil. After deforestation, silt builds up, and most coastal "
                "ecosystems are less bountiful than they once were (47.2.28).",
                "Climate: locally, shade trees cut the need for fans and air conditioning; well-placed ones can lower a "
                "home's energy bills 10–20%. Globally, forests take in CO₂ (47.2.29).",
                "Why losing forests changes the climate: fewer trees → less CO₂ taken up and less oxygen given "
                "off → the air's gases change → Earth's surface retains a different amount of solar radiation → "
                "the climate changes (47.2.29).",
                "**Ecotourism**: millions of people spend billions of dollars a year to vacation in natural "
                "settings, and many tropical countries offer “ecotours”; guided tours of a forest are more "
                "profitable than destroying it (47.2.30).",
                "Why diversity matters: ecosystems work better with more species. The rate of photosynthesis "
                "rises with the number of plant species, and diverse ecosystems withstand change and invasions "
                "better (47.2.31, 47.2.32).",
                "Common mistake: reading “indirect value” as “little value”. It means no measurable price: "
                "without the decomposers' free service, waste would soon cover Earth (47.2.24, 47.2.26).",
            ]),
            {"fig": (47, 32), "caption": "Photosynthesis rate against the number of plant species: steep at first, "
                                         "then leveling off. More species, more productivity."},
            ("Traps", [
                "Direct value has a price (drugs, crops, harvests); indirect value doesn't (cycles, clean water, "
                "soil, climate).",
                "Ecotourism counts as indirect value on the slides (47.2.24).",
                "Medicinal (rosy periwinkle) vs agricultural (pollinators, biocontrol) vs consumptive use (wild "
                "harvests).",
            ]),
            {"check": [
                ("Which plant gives drugs for childhood leukemia?",
                 "The rosy periwinkle: an example of medicinal (direct) value (47.2.18)."),
                ("Ladybugs eating aphids on a farm: what is this called, and which value is it?",
                 "Biological control; agricultural (direct) value (47.2.20–21)."),
                ("How do forests reduce flooding?",
                 "They soak up rain and keep releasing it for days or weeks after the rain stops (47.2.27)."),
                ("Why are decomposers worth protecting, although nobody pays them?",
                 "Waste recycling is an indirect value: without decomposition, waste would soon cover Earth (47.2.24, 47.2.26)."),
                ("How does the number of plant species affect a community?",
                 "The rate of photosynthesis rises as the number of plant species increases (47.2.31–32)."),
            ]},
        ],
        3: [
            {"big": "Five causes drive extinction, in this order: habitat loss, exotic species, pollution, "
                    "overexploitation and disease. Many species face more than one."},
            ("The ranking", [
                "In a study of imperiled U.S. species, habitat loss affected 85% of them, exotic species 50%, "
                "pollution 24%, overexploitation 17% and disease 3%. The percentages add up to more than 100% "
                "because most species face more than one threat (47.3.33, 47.3.35).",
            ]),
            {"fig": (47, 35), "caption": "Threats to wildlife ranked (a), then what habitat loss looks like: roads "
                                         "cutting a rain forest into patches (c)."},
            ("Habitat loss", [
                "It is occurring in all ecosystems; tropical rain forests and coral reefs worry ecologists most "
                "because they are rich in species (47.3.34).",
                "It affects land, freshwater and marine biodiversity. Coasts degrade because so many people live "
                "there; 60% of coral reefs are destroyed or near destruction, and the reefs could disappear "
                "within 40 years (47.3.34).",
                "Example: roads opened Brazil's rain forest to fragmentation; macaws are endangered for similar "
                "reasons (47.3.35).",
            ]),
            ("Exotic species", [
                "Nonnative species that migrate or are brought by humans into a new ecosystem are **exotic "
                "(introduced) species** (47.3.36). Ones that spread and do harm, like the lionfish, are called "
                "invasive species (47.1.3; p. 889).",
                "Humans introduce them through horticulture and agriculture, and by accident (47.3.36).",
                "Examples: introduced vines such as Japanese honeysuckle crowd out native plants; mongooses "
                "brought to Hawaii to control rats also eat native birds (47.3.37).",
                "Why islands suffer most: their native species are closely adapted to one another and don't "
                "compete well with newcomers. Examples: the myrtle tree in Hawaii, the brown tree snake on "
                "Pacific islands (47.3.38).",
            ]),
            {"fig": (47, 37), "caption": "Exotic species: an introduced vine overgrowing a house and the trees around it (a); a "
                                         "mongoose, brought to Hawaii to control rats, next to a bird's egg (b)."},
            ("Pollution", [
                "Any environmental contaminant that harms living things is **pollution**, the third main cause "
                "of extinction (47.3.39).",
                "**Acid deposition**: sulfur dioxide (from power plants) and nitrogen oxides (from car exhaust) → "
                "react with water in the air → acids → fall wet or dry, sometimes far away → trees weaken; small "
                "invertebrates and decomposers die → many northern U.S. lakes are lifeless (47.3.40; p. 891).",
                "**Eutrophication**: nutrient runoff (farms, lawns, sewage plants) → an **algal bloom**, a thick "
                "green layer of algae → the algae die → decomposers use up the oxygen → fish and other aquatic "
                "organisms die (47.3.41).",
                "**Ozone depletion**: CFCs (e.g. Freon from old refrigerators) release chlorine → it destroys the "
                "ozone in the stratosphere that shields Earth from UV rays → more UV reaches the surface → harm "
                "to crops, trees, plankton and the immune system (47.3.42).",
                "Synthetic organic chemicals such as nonylphenols mimic hormones: young salmon exposed to them "
                "couldn't make the switch from fresh to salt water (47.3.43).",
            ]),
            ("Climate change", [
                "Rising temperatures bring erratic weather, stronger storms and melting glaciers. Greenhouse gases "
                "such as CO₂ trap heat in the atmosphere (47.3.44).",
                "Growing seasons and migrations shift, climate zones may move toward the poles and higher "
                "elevations, and extinctions should increase as species try to move or can't (47.3.44).",
                "A rise of a few degrees makes coral reefs bleach and die (47.3.45).",
            ]),
            {"fig": (47, 45), "caption": "Projected warming (a): flat until about 1980, then the curves fan out to about 1.5 °C "
                                         "(minimum), 3.0 °C (most probable) and 4.5 °C (maximum) by 2060. A bleached coral reef "
                                         "(b)."},
            ("Overexploitation", [
                "Taking more individuals from a wild population than can be naturally replaced is "
                "**overexploitation** (47.3.46).",
                "It feeds a **positive feedback cycle**: fewer left → each is worth more → a stronger push to "
                "catch the last ones → even fewer left. Poaching becomes very profitable (47.3.46).",
                "**CITES** (1973) is the international agreement that keeps trade from threatening species' "
                "survival (47.3.46).",
                "Examples: poached tigers (a Siberian tiger is worth over $500,000); 11 of 15 major ocean fishing "
                "areas overexploited (47.3.47).",
                "Fish are a renewable resource if the harvest doesn't exceed their ability to reproduce "
                "(47.3.47).",
                "Larger, more efficient modern fishing fleets decimate fish stocks (47.3.47).",
                "**Purse-seine fishing** surrounds a school of fish, such as tuna, with a huge net that also kills "
                "dolphins (what a “dolphin-safe” label means depends on who licenses it). **Trawling** drags nets along the "
                "seafloor and devastates the bottom (47.3.47, "
                "47.3.48).",
            ]),
            {"fig": (47, 48), "caption": "Trawling: a drag net packed with fish (a), and the bare, scraped seafloor it leaves "
                                         "behind (b)."},
            ("Traps", [
                "The order: habitat loss > exotic species > pollution > overexploitation > disease.",
                "Acid deposition (acids from SO₂, NOx) vs eutrophication (too many nutrients) vs ozone depletion "
                "(CFCs destroy the UV shield).",
                "Ozone depletion is not the greenhouse effect.",
                "Islands are hit hardest by exotic species.",
                "Exotic (introduced) = nonnative; invasive = an exotic species that spreads and does harm, like "
                "the lionfish (p. 889).",
                "Acid deposition: sulfur dioxide comes from power plants and nitrogen oxides from car exhaust "
                "(the slide 47.3.40 puts both in exhaust).",
            ]),
            {"check": [
                ("What is the leading cause of extinction?",
                 "Habitat loss: it affects about 85% of imperiled U.S. species (47.3.33)."),
                ("Why do exotic species do so much harm on islands?",
                 "Island species are closely adapted to one another and compete poorly with newcomers (47.3.38)."),
                ("You see a thick green layer on a lake after heavy fertilizer runoff. What is happening, and why "
                 "do the fish die?",
                 "Eutrophication: the extra nutrients feed an algal bloom; when the algae die, decomposers use up "
                 "the oxygen, and the fish die (47.3.41)."),
                ("What is the positive feedback cycle of overexploitation?",
                 "The rarer a species, the more valuable it is, so the more it is hunted (47.3.46)."),
                ("Where do the gases behind acid deposition come from?",
                 "Sulfur dioxide from power plants, nitrogen oxides from automobile exhaust (47.3.40; p. 891)."),
                ("How do nonylphenols harm young salmon?",
                 "They mimic hormones; exposed young salmon couldn't make the switch from fresh to salt water (47.3.43)."),
            ]},
        ],
        4: [
            {"big": "The best protection is saving whole habitats and landscapes: hotspots, key species, linked "
                    "populations, and large areas with little edge. Where damage is done, restoration ecology "
                    "repairs it."},
            ("Saving habitats and key species", [
                "Habitat preservation and restoration are important; preserving biodiversity hotspots would save "
                "many organisms (47.4.49).",
                "A species that influences the viability of its community, so that its loss can bring more "
                "extinctions, is a **keystone species**: the grizzly bear in "
                "the northwestern U.S. and Canada. Textbook examples: beavers in wetlands, bison in grasslands, "
                "alligators in swamps, elephants (47.4.49; p. 894).",
                "Analogy: a keystone is the top stone of an arch; pull it out and the stones around it fall. "
                "Where it breaks down: in a community the losses come as a chain of further extinctions "
                "(47.4.49).",
                "A charismatic species that moves people to protect biodiversity is a **flagship species** (the "
                "slide misprints it as “flagstone”): monarch butterflies, lions, tigers, dolphins, pandas. The "
                "grizzly is both (47.4.49; p. 894).",
                "Protecting one species protects others: the Greater Yellowstone Ecosystem was drawn to save "
                "grizzlies, and old-growth forests of the Pacific Northwest are spared for the northern spotted "
                "owl (47.4.51, 47.4.52).",
                "Pattern: these techniques protect many species at once by protecting habitat: hotspots, a "
                "keystone species' range, whole landscapes, large patches with little edge (47.4.49, 47.4.52–53).",
            ]),
            {"fig": (47, 51), "caption": "Protecting one species protects others: a grizzly bear with its cub (a); the old-growth "
                                         "forest of the northern spotted owl (b)."},
            ("Metapopulations", [
                "Word root: meta, Greek “higher-order” (textbook p. 894).",
                "A large population split into several small, isolated ones by habitat fragmentation is a "
                "**metapopulation**, e.g. the grizzly bears (47.4.50; p. 894).",
                "Saving it may mean finding which populations are sources and which are sinks (47.4.50).",
                "A **source population** is stable or growing, with births likely above deaths. A **sink "
                "population** is made up of individuals that moved to a less favorable place; its births equal "
                "or fall below its deaths (47.4.50).",
            ]),
            ("Landscapes and edges", [
                "Large animals like the grizzly need the connected ecosystems of their whole range: a landscape. "
                "Protecting it is often good for the other wildlife there too (47.4.52).",
                "An **edge** is the transition from one habitat to another, e.g. where a forest meets farm fields "
                "(47.4.53).",
                "Edge habitat differs from the interior: forest edges are brighter, warmer, drier and windier, "
                "with more vines, shrubs and weeds. That is the **edge effect** (47.4.53).",
                "Edges cut down the habitat typical of the ecosystem, and creating them can harm wildlife through "
                "habitat fragmentation and its serious impact on population sizes (47.4.53).",
                "Why smaller patches suffer more: the edge is a strip of the same depth all around the border, so "
                "the smaller the patch, the bigger the share that is edge: about 31% to 89% in the figure "
                "(47.4.54).",
                "Example: brown-headed cowbirds feed in open farmland and lay their eggs in songbirds' nests at the "
                "forest edge; the bigger cowbird chick gets most of the food. Cowbirds gain, songbirds lose "
                "(47.4.54; p. 895).",
            ]),
            {"fig": (47, 54), "caption": "The edge effect: as the habitat patch shrinks, the share that is edge "
                                         "(shaded) grows. Compare the four patches."},
            ("Restoration", [
                "**Restoration ecology**, a subdiscipline of conservation biology, seeks scientific ways to "
                "return ecosystems to their natural state (47.4.55).",
                "Its three principles: begin as soon as possible, before the last fragments are lost; once the "
                "natural history is understood, use biological techniques that mimic natural processes; aim for "
                "**sustainable development**, an ecosystem that sustains itself while still serving people "
                "(47.4.55).",
            ]),
            ("Traps", [
                "Keystone species = key ecological role (grizzly); flagship species = public appeal (panda). The "
                "slide's “flagstone” is a misprint.",
                "Source population (stable or growing; births likely above deaths) vs sink population (individuals "
                "that moved from a source; births equal to or below deaths).",
                "A smaller patch has more edge, not less.",
            ]),
            {"check": [
                ("A species whose extinction would cause more extinctions is a ...?",
                 "Keystone species: it influences the viability of its community, like the grizzly bear "
                 "(47.4.49)."),
                ("Charismatic species, such as pandas, that move the public to protect biodiversity are ... species?",
                 "Flagship species; the slide misprints it as “flagstone” (47.4.49)."),
                ("What is a metapopulation?",
                 "A large population split by habitat fragmentation into small, isolated populations, like the "
                 "grizzly bears (47.4.50)."),
                ("You walk from a farm field into a forest. How is the forest's edge different from its interior?",
                 "The edge is brighter, warmer, drier and windier, with more vines, shrubs and weeds: the edge "
                 "effect (47.4.53)."),
                ("Give the three principles of restoration ecology.",
                 "Start soon; mimic natural processes; aim for sustainable development (47.4.55)."),
            ]},
        ],
    },
    "look_up": [
        "Species counts and dollar values, with the textbook's newer numbers: 47.1.9–10, 47.2.18, 47.3.46.",
        "The causes of extinction, values of biodiversity and conservation terms side by side: the lookup tables.",
    ],
}
