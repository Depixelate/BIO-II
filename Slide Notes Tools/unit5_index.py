"""Index-file data for Unit 5 (Ch 44-47): glossary and term index, in the format described in index_data.py,
which merges this file in."""

GLOSSARY, TERM_INDEX = {}, {}

# ======================================================================== Ch 44
GLOSSARY[44] = [
    ("Ecology", "the study of how organisms interact with other organisms and with their physical environment", 3),
    ("Habitat", "the place where an organism lives", 3),
    ("Population / community", "all the individuals of one species in one place at one time / all the populations "
     "of different species interacting there (a coral reef)", 3),
    ("Ecosystem / biosphere", "a community together with its physical environment / all the zones of soil, water "
     "and air where organisms live", 3),
    ("Demography", "the statistical study of a population: its density, distribution and growth rate", 5),
    ("Population density / population distribution", "number of individuals per unit area / the pattern in which they are "
     "spread over the area", 6),
    ("Limiting factors", "environmental features that decide where an organism can live (oxygen for trout and "
     "carp); they also stop growth", 6),
    ("Clumped / random / uniform distribution", "in groups (an elephant family) / with no pattern (daisies from "
     "windblown seeds) / evenly spaced (nesting birds defending sites)", 8),
    ("Rate of natural increase (r)", "births minus deaths per year", 9),
    ("Biotic potential", "the maximum rate of natural increase of a population (high in mice, low in the "
     "rhinoceros)", 9),
    ("Cohort / life table", "all the members of a population born at the same time / a table of how many are "
     "still alive after each interval", 11),
    ("Survivorship / survivorship curve", "the chance that a newborn survives to a given age / a plot of the number "
     "surviving at each age", 11),
    ("Type I / II / III survivorship", "most live past the midpoint and die near the end / deaths steady over time "
     "/ most die very young", 13),
    ("Age distribution (age structure)", "the share of the population in each age group: prereproductive, "
     "reproductive, postreproductive", 15),
    ("Semelparity / iteroparity", "one reproductive event in a lifetime (insects; unstable places) / many events "
     "(most vertebrates, shrubs, trees; stable places)", 17),
    ("Exponential growth", "growth that speeds up as more females reproduce: a J-shaped curve with a lag phase "
     "and an exponential growth phase", 19),
    ("Net reproductive rate (R)", "the factor by which the population multiplies each generation (2.4 in the "
     "model)", 20),
    ("Logistic growth", "growth opposed by limiting factors: an S-shaped curve with lag, exponential growth, "
     "deceleration and stable equilibrium phases", 21),
    ("Stable equilibrium phase", "little if any growth: births and deaths about equal", 21),
    ("Carrying capacity (K)", "the largest population of a species that the community can support", 23),
    ("Density-independent / density-dependent factor", "affects the same share at any density (natural disasters) "
     "/ affects a larger share as density rises (competition, predation, parasitism)", 24),
    ("Irruptive (Malthusian) growth", "a boom followed by a crash, like the reindeer on St. Paul Island "
     "(textbook)", 25),
    ("Life history", "a population's pattern of births per reproduction, age at reproduction, life span and chance "
     "of living it", 29),
    ("r-selection / K-selection", "favors fast reproduction in unstable places, population low relative to K / "
     "favors competitive ability in stable places, population tends to be near K", 31),
    ("r-strategists (opportunistic species)", "many small offspring, early maturity, short life, little parental "
     "care; good colonizers (bacteria, insects, rodents)", 32),
    ("K-strategists (equilibrium species)", "few offspring, large body, late maturity, long life, parental care; "
     "strong competitors (birds of prey, large mammals)", 33),
    ("Doubling time", "the time a population takes to double; 35 to 60+ years for humans", 35),
    ("MDCs / LDCs", "more-developed countries: slow growth, high standard of living / less-developed: rapid growth, "
     "low standard of living", 36),
    ("Demographic transition", "the death rate falls, then the birthrate falls, so growth stabilizes", 36),
    ("Replacement reproduction", "each couple has just enough children to replace themselves; a youthful population "
     "still grows", 39),
    ("Zero population growth", "no increase in population size", 39),
    ("Overpopulation (two types)", "from population growth (obvious in LDCs) / from increased resource consumption "
     "(obvious in MDCs)", 41),
    ("Nonrenewable / renewable resources", "limited in supply (land, fossil fuels, minerals) / not limited (solar, "
     "wind energy)", 43),
    ("Acid precipitation / smog", "rain or snow made acidic by air pollutants / polluted haze over cities", 44),
    ("Sustainable society", "meets today's needs without taking from future generations: renewable energy, "
     "recycling, conserved biodiversity", 47),
    ("Detritivores", "organisms that feed on dead organic matter", 45),
    ("Hydropower", "electricity from the energy of falling water", 49),
    ("Geothermal energy", "heat from inside the Earth (radioactive decay) that makes steam and hot water", 51),
    ("Photovoltaic (solar) cell", "a cell that turns sunlight into a steady flow of electrons (electricity)", 53),
    ("Electrolysis", "splitting water with electricity, giving hydrogen fuel", 53),
    ("Aquifers / land subsidence", "underground reservoirs of water / sinking of the ground as pumped soil dries "
     "out", 56),
    ("Drip irrigation", "delivering water slowly to the plants' roots; saves about 50% more water", 57),
    ("Polyculture / crop rotation", "several crop varieties in one field / changing the crop grown in a field, "
     "which reduces nitrogen fertilizer use", 59),
    ("Organic farming / integrated pest management", "farming without synthetic pesticides and herbicides / "
     "pest control with beneficial insects and natural predators (biocontrol)", 59),
    ("Contour / terrace farming", "plowing along the land's contours / cutting steps into slopes; both reduce "
     "erosion and topsoil loss (textbook)", 59),
    ("Impervious surfaces", "pavement and roofs that water can't soak into, so pollutants run off", 60),
    ("Green roofs / urban sprawl", "roofs covered with plants / cities spreading outward over the land", 61),
]

TERM_INDEX[44] = [
    # ---- key terms
    ("Ecology", r"ecolog", None, "3 def. | 6 models | 24 regulation"),
    ("Habitat", r"\bhabitat", None, "3 def. | 32 colonizers"),
    ("Population", r"population", None, "3 def. | 9 growth | 15 age groups | 35 human"),
    ("Community", r"communit", None, "3 def. | 23 carrying capacity | 52 wind power"),
    ("Ecosystem", r"ecosystem", None, "3 def. | 45 sustainability model"),
    ("Biosphere", r"biosphere", None, "3 def."),
    ("Ecological levels", r"organism|species", None, "4 figure"),
    ("Demography", r"demograph", None, "5 def. | 36 transition"),
    ("Population density", r"density", None, "6 def. | 24 regulation | 28 predation | 32 r-selection"),
    ("Population distribution", r"distribution", None, "6-8 def., patterns | 15 age"),
    ("Clumped, random, uniform distribution", r"clumped|random|uniform", None, "7-8 def., desert shrubs"),
    ("Limiting factors", r"limiting factor", None, "6 def. | 9 biotic potential | 19 exponential growth"),
    ("Rate of natural increase (r)", r"natural increase", None, "9 def. | 22 logistic formula | 31 r-selection"),
    ("Biotic potential", r"biotic potential", None, "9 def. | 19 exponential growth"),
    ("Cohort", r"cohort", None, "11 def."),
    ("Life table", r"life table", None, "11 def."),
    ("Survivorship, survivorship curves", r"survivorship", None, "11-14 def., three types"),
    ("Type I, II, III survivorship", r"type i", None, "13-14 def., graphs"),
    ("Mortality", r"mortality", None, "11 patterns | 26 percent | 37 child mortality"),
    ("Age distribution, age structure diagrams", r"age (structure|distribution)", None,
     "15 def. | 39 MDCs, LDCs"),
    ("Prereproductive, reproductive, postreproductive", r"reproductive", None, "15 def. | 39 human"),
    ("Pyramid, bell, urn shapes", r"pyramid|bell|urn", None, "16 def. | 40 LDC pyramid"),
    ("Semelparity, iteroparity", r"semelpar|iteropar", None, "17 def."),
    ("Exponential growth", r"exponential", None, "19 def. | 22 logistic phase | 25 reindeer | 35 humans"),
    ("Lag phase", r"lag phase", None, "19-21 def."),
    ("J-shaped curve", r"j-shaped", None, "20 model"),
    ("Net reproductive rate (R)", r"net reproductive", None, "20 formula"),
    ("Logistic growth", r"logistic", None, "21-22 def., yeast model"),
    ("S-shaped (sigmoidal) curve", r"s-shaped", None, "22 yeast"),
    ("Deceleration phase, stable equilibrium phase", r"deceleration|stable equilibrium", None, "21 def."),
    ("Carrying capacity (K)", r"carrying capacity", None, "23 def. | 31 r and K"),
    ("Density-independent factors", r"density-independent", None, "24 def. | 27 flood | 32 r-selection"),
    ("Density-dependent factors", r"density-dependent", None, "24 def. | 28 predation | 33 K-selection"),
    ("Competition", r"competition", None, "24 density-dependent | 9 biotic potential | 19 limits growth"),
    ("Predation", r"predat", None, "24 density-dependent | 28 mice and hawks | 59 biocontrol"),
    ("Parasitism", r"parasit", None, "24 density-dependent | 19 limits growth"),
    ("Natural disasters", r"natural disaster|flood", None, "24 density-independent | 27 flood"),
    ("Life history", r"life histor", None, "29-31 def. | 34 strategies"),
    ("r-selection, K-selection", r"r-selection|k-selection", None, "31 def."),
    ("r-strategists (opportunistic species)", r"opportunistic|r-strateg", None, "32-34 def., comparison"),
    ("K-strategists (equilibrium species)", r"equilibrium species|k-strateg", None, "33-34 def., comparison"),
    ("Parental care", r"parental care", None, "30 frogs, toads | 33 K-strategists"),
    ("Doubling time", r"doubling time", None, "35 humans"),
    ("Human population growth", r"human population", None, "35 def."),
    ("MDCs (more-developed countries)", r"mdc|more-developed", None, "36 def. | 39 age structure | 42 consumption"),
    ("LDCs (less-developed countries)", r"ldc|less-developed", None, "37 def. | 40-42 pyramid, consumption"),
    ("Demographic transition", r"demographic transition", None, "36 MDCs"),
    ("Standard of living", r"standard of living", None, "36-37 MDCs vs LDCs"),
    ("Family planning", r"family planning", None, "37 LDCs"),
    ("Replacement reproduction", r"replacement reproduction", None, "39 def."),
    ("Zero population growth", r"zero population growth", None, "39 def."),
    ("Overpopulation", r"overpopulation", None, "41 two types"),
    ("Resource consumption", r"resource consumption|consumption of", None, "41 environmental impact | "
                                                                           "47 sustainable society"),
    ("Nonrenewable, renewable resources", r"renewable", None, "43 def. | 48 energy | 52 wind"),
    ("Fossil fuels", r"fossil fuel", None, "43 nonrenewable | 48 61% | 58 agriculture"),
    ("Unsustainable society", r"not sustainable|unsustainable", None, "44 indicators"),
    ("Sustainability", r"sustainab", None, "45 path | 61 materials"),
    ("Biodiversity", r"biodiversity", None, "43-45 loss, conserve"),
    ("Detritivores", r"detritivore", None, "45 recycling"),
    ("Acid precipitation, smog", r"acid precipitation|smog", None, "44 fossil fuels"),
    ("Global warming, climate change", r"global warming|climate change", None, "44 fossil fuels | 48 contributors"),
    ("Nuclear power", r"nuclear", None, "48 14%"),
    ("Hydropower", r"hydro", None, "49 def. | 54 hydrogen"),
    ("Dams", r"\bdam", None, "49 hydropower | 55 consequences"),
    ("Geothermal energy", r"geothermal", None, "51 def."),
    ("Wind power", r"wind", None, "52 def. | 48 renewable"),
    ("Solar power", r"solar", None, "53 def. | 43 renewable | 48 renewable"),
    ("Photovoltaic (solar) cell", r"photovoltaic", None, "53 def."),
    ("Hydrogen fuel", r"hydrogen", None, "53 from water"),
    ("Electrolysis", r"electrolysis", None, "53 hydrogen"),
    ("Fresh water", r"fresh water|freshwater", None, "55 uses | 44 overused | 58 irrigation"),
    ("Aquifers", r"aquifer", None, "55-56 def., pumping"),
    ("Land subsidence", r"subsid", None, "56 def."),
    ("Drip irrigation", r"drip irrigation", None, "57 saves water"),
    ("Irrigation", r"irrigat", None, "55 60% | 58 uses water"),
    ("Malnourishment", r"malnourish", None, "58 1/6 of people"),
    ("Fertilizers, pesticides", r"fertilizer|pesticide", None, "58 farming | 44 pollution | 61 native plants"),
    ("Polyculture", r"polyculture", None, "59 def."),
    ("Crop rotation", r"crop rotation", None, "59 def."),
    ("Organic farming", r"organic farm", None, "59 def."),
    ("Integrated pest management, biocontrol", r"integrated pest|biocontrol", None, "59 def."),
    ("Contour farming, terrace farming", r"contour|terrace", None, "59 erosion"),
    ("Urban growth", r"urban|cities", None, "60-61 pollution, future cities"),
    ("Impervious surfaces", r"impervious", None, "60 runoff"),
    ("Green roofs", r"green roof", None, "61 def."),
    ("Urban sprawl", r"sprawl", None, "61 renovation"),
    ("Wetlands (artificial)", r"wetland", None, "61 storm water"),
    # ---- organisms and examples
    ("Coral reef", r"coral reef", "(community example)", "3 community"),
    ("Trout, carp", r"trout|carp", "(fishes)", "6 limiting factors"),
    ("Desert shrubs", r"desert shrub", None, "7 changing distribution"),
    ("Elephants", r"elephant", None, "8 clumped"),
    ("Daisies", r"dais", None, "8 random"),
    ("Nesting birds", r"nesting", None, "8 uniform"),
    ("Mice", r"\bmice|mouse", None, "10 high biotic potential | 27-28 flood, predation"),
    ("Rhinoceros", r"rhinoceros", None, "10 low biotic potential"),
    ("Bluegrass", r"bluegrass", None, "12-14 life table, type I"),
    ("Lizards", r"lizard", None, "14 type II"),
    ("Mosquitoes", r"mosquito", None, "14 type III"),
    ("Insects", r"insect", None, "17 semelparity | 32 r-strategists | 59 beneficial"),
    ("Aphids", r"aphid", None, "18 reproduction"),
    ("Annual plants", r"annual plant", None, "18 many seeds | 32 r-strategists"),
    ("Yeast", r"yeast", None, "22 logistic growth"),
    ("Reindeer", r"reindeer", "(St. Paul Island)", "25 boom and crash"),
    ("Hawk", r"hawk", None, "28 predation"),
    ("Frogs, toads", r"frog|toad", None, "29-30 parental care"),
    ("Mouth-brooding frog", r"mouth.brooding", None, "30 parental care"),
    ("Strawberry poison arrow frog", r"poison arrow", None, "30 parental care"),
    ("Midwife toad", r"midwife", None, "30 parental care"),
    ("Bacteria, fungi, rodents", r"bacteria|fung|rodent", "(r-strategists)", "32 examples"),
    ("Birds of prey, large mammals", r"birds of prey|large mammal", "(K-strategists)", "33 examples"),
    ("Dandelions, bears", r"dandelion|bear", None, "34 r vs K"),
    ("North America, Europe, Japan, Australia", r"japan", "(MDCs)", "36 examples"),
    ("Latin America, Africa, Asia", r"latin america", "(LDCs)", "37 examples"),
    ("United States, Canada, Mexico, China, India", r"china|india", None, "42 resource use"),
    ("Brazil, New Zealand, Switzerland", r"brazil", "(hydropower)", "49 75% of energy"),
    ("California Geysers Project", r"geysers", "(geothermal)", "51 example"),
    ("San Joaquin valley", r"san joaquin", "(California)", "56 subsidence"),
]

# ======================================================================== Ch 45
GLOSSARY[45] = [
    ("Community", "the populations of different species that interact with one another in the same environment", 3),
    ("Species richness (species composition) / species diversity", "the list of the species in a community / "
     "the richness plus how evenly the individuals are spread among the species", 3),
    ("Habitat / ecological niche", "the area where an organism lives and reproduces / the role a species plays in "
     "its community: how it meets its energy, nutrient and survival needs", 6),
    ("Fundamental niche / realized niche", "the abiotic conditions in which a species could survive with no harmful "
     "biotic conditions (competitors, predators) / the smaller set where it lives in nature, with them present", 6),
    ("Competitive exclusion principle", "no two species can occupy the same niche at the same time indefinitely: "
     "one outcompetes the other (Gause's Paramecium)", 8),
    ("Resource partitioning", "dividing up the resources so species compete less, e.g. owls and hawks eat the same "
     "rodents, owls by night and hawks by day (textbook)", 8),
    ("Niche specialization / niche overlap", "a species using a narrower part of the resources / the part of the "
     "resources two species both use", 8),
    ("Character displacement", "species' traits are more different where they live in the same community than "
     "where each lives alone (Galápagos finch beaks)", 8),
    ("Predation (predator / prey)", "one organism, the predator, feeding on another, the prey; parasitism counts as "
     "a type of predation", 12),
    ("Parasitoid", "an organism that lays its eggs inside a host; the larvae feed on the host and sometimes kill it "
     "(textbook)", 12),
    ("Prey defenses", "ways prey avoid being eaten: keen senses, speed, armor, spines, tails that break off, "
     "chemicals, camouflage, warning colors, startling structures, flocking", 15),
    ("Camouflage / warning coloration", "colors that hide the prey from predators (a flounder on sand) / bright "
     "colors that warn that it is dangerous (a poison arrow frog)", 15),
    ("Startle response", "a predator's fright at a sudden or odd structure, such as the lantern fly's large false "
     "head", 15),
    ("Mimicry", "one species looks like another that has an obvious antipredator defense", 17),
    ("Batesian / Müllerian mimicry", "the mimic lacks the defense (kingsnake looks like the venomous coral snake) / "
     "the look-alikes share the defense (bumblebee and yellow jacket wasp both sting)", 17),
    ("Symbiosis", "a close association between two different species over long periods of time", 19),
    ("Parasitism / commensalism / mutualism", "one benefits, the other is harmed / one benefits, the other is not "
     "affected / both benefit", 20),
    ("Endoparasite / ectoparasite", "lives inside its host; usually small (heartworms) / lives on the outside; "
     "usually larger (leeches)", 21),
    ("Cleaning symbiosis", "small fish, shrimp or birds eating the parasites of larger animals (a cleaner wrasse in "
     "a sweetlip's mouth); it may or may not be mutualism", 25),
    ("Coevolution", "two species changing over time in response to each other (plants and their pollinators) "
     "(textbook)", 25),
    ("Ecological succession", "a change in a community through a series of species replacements", 28),
    ("Primary / secondary succession", "starts on bare rock, where soil first forms (Glacier Bay) / starts after a "
     "disturbance on existing soil: grasses, then shrubs, then shrubs and trees", 28),
    ("Pioneer species", "the first producers to live in an area (lichens and mosses on bare rock)", 28),
    ("Climax community", "the mature, stable community succession leads to in the climax model; climate and soil "
     "decide whether it is desert, grassland or forest", 31),
    ("Facilitation model", "each stage of succession makes it easier for the next stage's organisms to move in and "
     "replace it", 31),
    ("Inhibition model / tolerance model", "the first colonists hold others back until they are damaged or die / "
     "different plants colonize at the same time, and chance decides which seeds arrive first", 32),
    ("Biotic / abiotic components", "the living parts of an ecosystem (autotrophs, heterotrophs) / the nonliving "
     "parts: atmosphere, water, soil", 33),
    ("Autotrophs (producers)", "make organic nutrients from inorganic ones with an outside energy source; they "
     "feed themselves and the rest of the community", 34),
    ("Photoautotrophs / chemoautotrophs", "use sunlight: land plants and algae / some bacteria that get energy by "
     "oxidizing inorganic compounds (hydrothermal vents)", 34),
    ("Hydrothermal vent", "a crack in the deep-sea floor that releases hot, mineral-rich water; chemoautotrophic "
     "bacteria there feed whole communities (textbook)", 34),
    ("Heterotrophs (consumers)", "need preformed organic nutrients made by producers", 36),
    ("Herbivores / carnivores / omnivores", "eat plants and algae (caterpillars, rabbits) / eat other animals "
     "(snakes, hawks) / eat both (chipmunks, mice)", 36),
    ("Detritus", "decomposing particles of dead organic matter", 36),
    ("Detritivores / decomposers", "animals that eat detritus (earthworms) / bacteria and fungi that break it down "
     "and release inorganic substances that plants take up", 36),
    ("Energy flow / chemical cycling", "energy passes one way through an ecosystem and ends as heat / chemicals go "
     "round between the living and nonliving parts", 40),
    ("Food web", "the interconnecting paths of energy flow in an ecosystem: who eats whom", 44),
    ("Grazing / detrital food web", "starts with a producer (an oak tree) / starts with detritus (eaten by "
     "earthworms); the two are joined", 44),
    ("Food chain", "a single path of energy flow in an ecosystem", 48),
    ("Trophic level", "a feeding level: all the organisms that feed at the same step of a food chain", 48),
    ("Ecological pyramid", "a diagram of the energy, numbers or biomass at each trophic level; about 10% of the "
     "energy passes up each level", 49),
    ("Biomass", "the number of organisms × the dry weight of the organic matter in one organism", 51),
    ("Inverted pyramid of biomass", "wider at the top: in water, the zooplankton (herbivores) can outweigh the "
     "phytoplankton (producers) they eat so fast", 52),
    ("Biogeochemical cycles", "the pathways by which chemicals circulate through the living and nonliving "
     "(geologic) parts of ecosystems", 53),
    ("Reservoir / exchange pool", "a store of a chemical normally unavailable to producers (carbonate shells on "
     "the ocean floor) / a source organisms take it from (atmosphere, soil)", 54),
    ("Transfer rate", "the amount of a substance that moves from one part of the environment to another in a set "
     "time", 56),
    ("Evaporation / condensation / precipitation", "water becoming vapor / vapor cooling into droplets / water "
     "falling as rain or snow", 56),
    ("Fossil fuels", "coal, oil and natural gas, formed from ancient organisms; burning them adds CO₂ (textbook)",
     58),
    ("Greenhouse effect", "gases (CO₂, nitrous oxide, methane) let sunlight through but slow the escape of heat "
     "(infrared) from Earth, warming it", 60),
    ("Global warming / climate change", "the rise in Earth's average temperature / the changes in climate that "
     "come with it", 60),
    ("Eutrophication", "overenrichment of waterways with nutrients such as phosphorus", 61),
    ("Nitrogen fixation", "bacteria turning nitrogen gas (N₂) into ammonium (NH₄⁺) that plants can use", 63),
    ("Nitrification / denitrification", "making nitrates, which plants use / turning nitrate back into nitrogen "
     "gas", 63),
    ("Assimilation", "plants taking up ammonium and nitrates to make proteins and nucleic acids", 63),
    ("Root nodules", "swellings on the roots of legumes (peas, beans) that house nitrogen-fixing bacteria", 63),
    ("Acid deposition", "nitrogen oxides and sulfur dioxide from burning fossil fuels turn into acids with water "
     "vapor and fall back to Earth", 65),
    ("CFCs (chlorofluorocarbons) / ozone layer", "synthetic industrial gases that add to the greenhouse effect "
     "and destroy the ozone layer / the ozone high in the atmosphere that shields life from UV rays", 67),
]

TERM_INDEX[45] = [
    # ---- key terms
    ("Community", r"communit", None, "3 def. | 28 succession | 31 climax | 54 biotic community"),
    ("Species richness, species composition", r"richness|composition", None, "3-5 def., forests compared"),
    ("Species diversity", r"species diversity", None, "3-5 def., evenness"),
    ("Habitat", r"\bhabitat", None, "6 def."),
    ("Ecological niche", r"niche", None, "6 def. | 10 warblers"),
    ("Fundamental niche, realized niche", r"fundamental|realized", None, "6 def."),
    ("Population density", r"density", "(Ch 44)", "7 Paramecium | 12 predator and prey"),
    ("Competition", r"competiti", None, "7-8 def., Paramecium | 11 barnacles"),
    ("Competitive exclusion principle", r"exclusion", None, "7-8 def., Paramecium"),
    ("Resource partitioning", r"partition|speciali", None, "8-10 def., finches, warblers"),
    ("Niche specialization, niche overlap", r"speciali|overlap", None, "8-10 def., warblers"),
    ("Character displacement", r"character displacement", None, "8-9 def., finches"),
    ("Predation", r"predat", None, "12 def. | 15 prey defenses | 25 mutualism"),
    ("Predator, prey", r"predator|prey", None, "12-14 def., cycles"),
    ("Predator–prey cycles", r"fluctuate|peaks|cycles", None, "13-14 lynx and hare"),
    ("Carrying capacity", r"carrying capacity", "(Ch 44)", "12 moth"),
    ("Parasitoids", r"parasitoid", None, "12 def."),
    ("Prey defenses (antipredator defenses)", r"defens", None, "15-16 def., examples"),
    ("Camouflage", r"camouflage", None, "15-16 def., flounder"),
    ("Warning coloration", r"warning colo", None, "15-16 def., poison arrow frog"),
    ("Startle response", r"startle", None, "15-16 def., lantern fly"),
    ("Flocking", r"flock", None, "15 springboks"),
    ("Mimicry", r"mimic", None, "17-18 def., insects"),
    ("Batesian mimicry", r"batesian", None, "17-18 def., kingsnake, flies"),
    ("Müllerian mimicry", r"m.llerian", None, "17-18 def., bumblebee, wasp"),
    ("Symbiosis", r"symbio", None, "19-20 def., three types | 23 egrets | 27 cleaning"),
    ("Parasitism", r"parasitism", None, "21 def. | 12 type of predation"),
    ("Host", r"\bhost", None, "21 parasites | 12 parasitoids"),
    ("Endoparasites, ectoparasites", r"endoparasit|ectoparasit", None, "21 def., heartworms, leeches"),
    ("Commensalism", r"commensal", None, "23 def. | 19 types"),
    ("Mutualism", r"mutualis", None, "25-26 def., nutcrackers | 20 both benefited"),
    ("Cleaning symbiosis", r"cleaning", None, "25-27 def., wrasse"),
    ("Coevolution", r"coevolution", None, "25 pollinators"),
    ("Ecological succession", r"succession", None, "28 def. | 31-32 models"),
    ("Primary succession", r"primary succession", None, "28-29 def., Glacier Bay"),
    ("Secondary succession", r"secondary succession", None, "28-30 def., forest"),
    ("Pioneer species", r"pioneer|lichen", None, "28-29 def., lichens"),
    ("Climax community", r"climax", None, "30-31 def., model"),
    ("Facilitation model", r"facilitation", None, "31 def."),
    ("Inhibition model, tolerance model", r"inhibition|tolerance", None, "32 def."),
    ("Abiotic, biotic components", r"abiotic|biotic comp", None, "33 def. | 6 niches | 28 soil formation"),
    ("Autotrophs, producers", r"autotroph|producer", None, "34-35 def., diatom, tree | 40 energy flow | 45 oak tree"),
    ("Photoautotrophs, chemoautotrophs", r"photoautotroph|chemoautotroph", None, "34 def."),
    ("Hydrothermal vents", r"hydrothermal", None, "34 chemoautotrophs"),
    ("Heterotrophs, consumers", r"heterotroph|consumer", None, "36 def. | 33 food source | 40 energy passed"),
    ("Herbivores", r"herbivor", None, "36-37 def., caterpillar, rabbit | 51 biomass"),
    ("Carnivores", r"carnivor", None, "36-38 def., snake, hawk | 49 few top carnivores"),
    ("Omnivores", r"omnivor", None, "36 def. | 45 birds, mice"),
    ("Detritus", r"detritus|detrital", None, "36 def. | 46 detrital food web"),
    ("Detritivores", r"detritivor|earthworm", None, "36 def. | 46 earthworms"),
    ("Decomposers", r"decompos", None, "36 def. | 39 bacteria, mushroom | 55 model"),
    ("Energy flow", r"energy flow", None, "40-42 def., losses | 48 food chain"),
    ("Chemical cycling", r"chemical cycling", None, "53-55 def., model | 40 two phenomena"),
    ("Heat", r"\bheat", None, "40 energy lost | 43 balances | 60 greenhouse"),
    ("Photosynthesis", r"photosynth", None, "40 energy flow | 59 carbon cycle"),
    ("Cellular respiration", r"respiration", None, "43 energy balance | 59 carbon cycle | 67 natural CO₂"),
    ("Food web", r"food web", None, "44 def. | 47 grazing and detrital"),
    ("Grazing food web", r"grazing", None, "44-45 def., oak tree"),
    ("Detrital food web", r"detrital", None, "46 def., earthworms | 50 pyramid"),
    ("Food chain", r"food chain", None, "48 def. | 54 biotic community"),
    ("Trophic levels", r"\btrophic", None, "48 def. | 44 feeding relationships"),
    ("Ecological pyramids", r"pyramid", None, "49 def., 10% | 52 inverted"),
    ("Biomass", r"biomass", None, "50-51 def., pyramid"),
    ("Inverted pyramid of biomass", r"inverted|aquatic", None, "51-52 def., zooplankton"),
    ("Biogeochemical cycles", r"biogeochemical", None, "53 def."),
    ("Reservoir", r"reservoir", None, "54-55 def., model"),
    ("Exchange pool", r"exchange pool", None, "54-55 def., model | 58 atmospheric CO₂"),
    ("Transfer rate", r"transfer rate", None, "56 def."),
    ("Water cycle (hydrologic cycle)", r"hydrologic|water cycle", None, "56-57 def., figure | 53 four cycles"),
    ("Evaporation, condensation, precipitation", r"evaporat|condens|precipitat", None, "56-57 def., figure"),
    ("Aquifers", r"aquifer", "(Ch 44)", "56-57 groundwater"),
    ("Carbon cycle", r"carbon cycle", None, "58-59 def., figure | 53 four cycles"),
    ("Carbon dioxide (CO₂)", r"carbon dioxide|co₂", None, "58 exchange pool | 66 greenhouse gas"),
    ("Bicarbonate ions", r"bicarbonate", None, "58 ocean exchange"),
    ("Fossil fuels", r"fossil fuel", None, "55 model | 58 rising CO₂ | 65 acid deposition"),
    ("Greenhouse effect", r"greenhouse", None, "60 def. | 67 other gases"),
    ("Global warming, climate change", r"global warming|climate change", None, "60 def., effects | 66 human-induced"),
    ("Methane", r"methane", None, "60 greenhouse gas | 67 livestock, landfills"),
    ("Nitrous oxide", r"nitrous", None, "60 greenhouse gas | 67 agriculture, fuels"),
    ("CFCs (chlorofluorocarbons)", r"cfc|chlorofluoro", None, "66-67 ozone layer"),
    ("Ozone layer", r"ozone", None, "67-69 CFCs, repair"),
    ("Phosphorus cycle", r"phosphor", None, "61-62 def., figure | 53 four cycles"),
    ("Eutrophication", r"eutrophication", None, "61 def."),
    ("Nitrogen cycle", r"nitrogen", None, "63-64 def., figure | 53 four cycles"),
    ("Nitrogen fixation", r"fixation|fixed", None, "63-64 def., figure"),
    ("Nitrification, denitrification", r"nitrification", None, "63-64 def., figure"),
    ("Assimilation", r"assimilation", None, "63 def."),
    ("Ammonium, nitrates", r"ammonium|nitrate", None, "63 forms plants use"),
    ("Root nodules, legumes", r"nodule|legume", None, "63-64 nitrogen-fixing bacteria"),
    ("Acid deposition", r"acid deposition|acids", None, "65 def."),
    ("Nitrogen oxides, sulfur dioxide", r"sulfur dioxide", None, "65 acid deposition"),
    ("Deforestation", r"deforest", None, "68 rain forest"),
    ("ENERGY STAR", r"energy star", None, "69 products"),
    ("Reduce, reuse, recycle", r"recycle", None, "69 everyday changes"),
    ("Energy Guide label", r"energy guide", None, "70 appliance label"),
    # ---- organisms and examples
    ("Coniferous forest", r"conifer", None, "4-5 mammals, composition"),
    ("Tropical rain forest", r"rain forest", None, "4-5 more species | 68 deforestation"),
    ("Moose, squirrel, bear, red fox, wolf", r"moose|squirrel|wolf", "(coniferous forest mammals)", "4 composition"),
    ("Kinkajou, sloth, monkey, jaguar, tapir", r"kinkajou|sloth", "(rain-forest mammals)", "4 composition"),
    ("Snowshoe hare", r"snowshoe", None, "13-14 lynx cycles | 4 coniferous forest"),
    ("Canada lynx", r"lynx", None, "13-14 hare cycles"),
    ("Paramecium aurelia, P. caudatum", r"paramecium|aurelia|caudatum", None, "7 Gause's experiment"),
    ("Gause, G. F.", r"gause", None, "7 Paramecium"),
    ("Owls and hawks", r"\bowl|hawk", None, "8 resource partitioning | 38 hawk carnivore | 47 food web"),
    ("Galápagos ground finches (Geospiza)", r"finch", None, "8-9 character displacement"),
    ("Warblers (five species)", r"warbler", None, "10 spruce tree"),
    ("Spruce", r"spruce", None, "10 warblers | 29 succession"),
    ("Barnacles (Chthamalus, Balanus)", r"barnacle|chthamalus|balanus", None, "8 Scottish coast | 11 tide zones"),
    ("Prickly-pear cactus and moth", r"cactus|moth", None, "12 predator and prey"),
    ("Flounder", r"flounder", None, "16 camouflage"),
    ("Poison arrow frog", r"poison arrow", None, "16 warning coloration"),
    ("Lantern fly", r"lantern", None, "15-16 false head"),
    ("Springboks", r"springbok", None, "15 flocking"),
    ("Scarlet kingsnake, coral snake", r"kingsnake|coral snake", None, "17 Batesian mimicry"),
    ("Flower fly, longhorn beetle", r"flower fly|beetle", None, "18 Batesian mimics"),
    ("Bumblebee, yellow jacket wasp", r"bumblebee|yellow jacket", None, "17-18 Müllerian mimicry"),
    ("Heartworms", r"heartworm", None, "21-22 endoparasite"),
    ("Leeches", r"leech", None, "21 ectoparasite"),
    ("Clownfish, sea anemones", r"clownfish|anemone", None, "23 commensalism"),
    ("Cattle egrets", r"egret", None, "23-24 commensalism or mutualism"),
    ("Cape buffalo", r"buffalo", None, "24 egret"),
    ("Intestinal bacteria", r"intestinal", None, "25 mutualism"),
    ("Pollinators", r"pollinator", None, "25 coevolution"),
    ("Clark’s nutcracker, whitebark pine", r"nutcracker|whitebark", None, "26 mutualism"),
    ("Grizzly bears", r"grizzly", None, "26 eat stored seeds"),
    ("Cleaner wrasse, sweetlip", r"wrasse|sweetlip", None, "27 cleaning symbiosis"),
    ("Glacier Bay, Alaska", r"glacier bay", None, "29 primary succession"),
    ("Lichens, mosses", r"lichen|moss", None, "29 pioneers on rock"),
    ("Dryas", r"dryas", None, "29 shrub stage"),
    ("Alder", r"alder", None, "29 enriches soil"),
    ("Diatoms", r"diatom", None, "35 producer"),
    ("Caterpillars, rabbits", r"caterpillar|rabbit", None, "37 herbivores | 10 warblers eat | 45 grazing food web"),
    ("Snakes", r"snake", None, "38 carnivores | 17 mimicry | 47 food web"),
    ("Bacteria, mushrooms (fungi)", r"bacteria|mushroom|fung", None,
     "39 decomposers | 34 chemoautotrophs | 63 nitrogen fixation"),
    ("Oak tree", r"\boak", None, "45 grazing food web"),
    ("Chipmunks, mice, birds", r"chipmunk|mice", "(omnivores)", "45 fruits, nuts, caterpillars"),
    ("Deer", r"\bdeer", None, "45 leaves"),
    ("Earthworms", r"earthworm", None, "46 detrital food web"),
    ("Shrews, salamanders", r"shrew|salamander", None, "46 detrital food web"),
    ("Phytoplankton, zooplankton", r"plankton", None, "52 inverted pyramid"),
    ("Calcium carbonate shells", r"calcium carbonate", None, "54 carbon reservoir"),
    ("Atmosphere", r"atmospher", None, "54 exchange pool | 33 abiotic | 58 CO₂"),
]

# ======================================================================== Ch 46
GLOSSARY[46] = [
    ("Climate / weather", "the usual weather of a region over a long time, set mainly by temperature and rainfall / "
     "conditions over a short time", 3),
    ("Tropics / temperate regions", "the warm zone on either side of the equator / the cooler zones north of 23.5° N "
     "and south of 23.5° S, with distinct seasons", 4),
    ("Circulation cells", "the three large loops of rising and sinking air in each hemisphere, shaped by Earth's "
     "rotation", 4),
    ("Low-pressure / high-pressure zones", "where warm, moist air rises and cools: high rainfall (equator, 60°) / "
     "where dry air sinks and warms: low rainfall (30°, the poles; deserts)", 5),
    ("Doldrums", "the region of calm winds at the equator", 7),
    ("Trade winds / prevailing westerlies / polar easterlies", "winds between the doldrums and 30°, from the "
     "east-northeast (north) or east-southeast (south) / strong winds at 30–60° blowing west to east / weaker winds "
     "nearer the poles blowing east to west", 7),
    ("Topography", "the physical features of the land, such as mountains", 10),
    ("Windward / leeward side", "the side of a mountain facing the wind: rising air cools and drops its rain / the "
     "far (interior) side: dry", 10),
    ("Rain shadow", "the dry land on the leeward side of a mountain range, where descending air takes up moisture", 10),
    ("Sea breeze", "by day, air over the faster-warming land rises and cool air blows in from the sea; at night the "
     "breeze reverses", 12),
    ("Monsoon climate", "ocean winds blow onshore for almost half the year; rising warm air over the land drops its "
     "moisture as heavy seasonal rain (India)", 13),
    ("Lake effect", "cold winter winds pick up warmth and moisture over the Great Lakes, then drop it as heavy snow "
     "(Buffalo, New York)", 13),
    ("Biome", "a major land ecosystem with a typical climate, geography and mix of plants and animals", 14),
    ("Latitude / altitude", "distance north or south of the equator, in degrees / height above sea level; both "
     "change temperature, so biomes change with each", 14),
    ("Montane coniferous forest / alpine tundra", "the coniferous forest on a mountain / the tundra near a "
     "mountain's peak", 14),
    ("Arctic tundra", "the cold, treeless biome just south of the ice-covered polar seas: low rainfall, a short "
     "summer, mosses and lichens, caribou", 18),
    ("Permafrost", "the layer of soil under the tundra that stays frozen; roots can't get through it", 18),
    ("Coniferous forest", "forest dominated by cone-bearing trees, with long, cold, snowy winters and warm, humid "
     "summers", 20),
    ("Taiga", "the coniferous forest that circles the far north of North America and Eurasia (spruce, pine, fir; "
     "moose); none in the Southern Hemisphere", 21),
    ("Temperate rain forest (old-growth forest)", "the wet evergreen coniferous forest of the Pacific Northwest "
     "coast, with redwoods; old-growth because some trees are 800 years old", 23),
    ("Temperate deciduous forest", "forest south of the taiga with moderate rainfall and clear seasons; its "
     "broad-leaved trees (oak, maple) drop their leaves in the fall", 24),
    ("Canopy / understory", "the top layer of a forest, formed by the tallest trees / the shorter trees below it", 25),
    ("Stratification", "layering: of a forest into canopy, understory, shrubs and floor, giving many habitats; of a "
     "lake into warm and cold layers", 25),
    ("Humus", "the organic matter from decaying fallen leaves that makes the soil fertile", 25),
    ("Tropical rain forest", "the warm, very wet biome near the equator: the richest land biome, with about half of "
     "Earth's biodiversity", 27),
    ("Epiphytes", "plants that grow on other plants (bromeliads, orchids, ferns) but usually have their own roots, which "
     "take moisture and minerals from the air", 27),
    ("Lianas", "woody vines that climb tropical trees into the canopy", 29),
    ("Slash-and-burn agriculture", "cutting and burning rain forest so the ash fertilizes crops for a few years; it "
     "works on a small scale", 28),
    ("Laterite", "the reddish iron and aluminum oxide residue of rain-forest soil; once cleared, it bakes "
     "brick-hard and can't support crops", 28),
    ("Shrubland / chaparral", "land that tends to have dry summers and wet winters, covered by shrubs (woody plants shorter than "
     "trees, with no large trunk) / the dense, fire-prone shrubland of California", 31),
    ("Temperate grassland (prairie) / savanna", "grassland with very cold winters, hot dry summers and fertile "
     "soil / tropical grassland with a cool dry and a hot rainy season and a few trees", 33),
    ("Desert", "the biome at about 30° N and S with under 25 cm of rain a year and hot days and cold nights", 36),
    ("Succulents", "plants with thick, water-storing stems or leaves", 36),
    ("Percolate", "to sink slowly down through the ground", 38),
    ("Groundwater table (water table) / aquifer", "the layer of water saturating the ground / an underground river "
     "or store of water", 38),
    ("Oligotrophic / eutrophic lake", "little organic matter, low productivity, clear water / plentiful organic "
     "matter, high productivity, much algae", 41),
    ("Eutrophication", "a body of water receiving a large input of nutrients in a short time", 41),
    ("Epilimnion / thermocline / hypolimnion", "the warm surface layer of a lake in summer / the cooler middle layer "
     "/ the cold bottom layer, where detritus builds up and oxygen runs low", 43),
    ("Lake overturn (fall, spring)", "the mixing of a temperate lake when its surface water cools (fall) or warms "
     "(spring) to the deep water's temperature, so surface and deep water trade places", 44),
    ("Plankton (phytoplankton / zooplankton)", "free-drifting microscopic organisms: photosynthetic algae, the "
     "producers / tiny animals that eat the phytoplankton", 46),
    ("Littoral / limnetic / profundal / benthic zone", "near the shore / the sunlit open water / below the reach of "
     "light / the sediment at the bottom", 46),
    ("Wetlands", "areas that hold water during part of the year, classified by their plants", 48),
    ("Marsh / swamp / bog", "wetland frequently or continually flooded, with rushes, reeds and grasses / wetland dominated by "
     "woody plants or shrubs / wetland with acidic, nutrient-poor water, peat and sphagnum moss", 48),
    ("Estuary", "where fresh river water and seawater meet and mix: nutrient-rich, highly productive, the "
     "\"nursery of the sea\"", 50),
    ("Salinity", "the saltiness of water", 50),
    ("Mudflats / mangrove swamps", "muddy coastal flats exposed at low tide, used by migrant birds / tropical coastal "
     "swamps of salt-tolerant mangrove trees (textbook)", 50),
    ("Intertidal zone", "the shore between the high-tide and low-tide marks", 51),
    ("Coral reef", "a community found mostly in shallow, warm, tropical water, built by stony corals with limestone skeletons", 53),
    ("Zooxanthellae", "microscopic algae living in corals; the algae photosynthesize by day and the corals feed by "
     "night (mutualism)", 53),
    ("Filter feeders / scavengers", "animals that strain food particles from the water / animals that eat dead "
     "remains", 53),
    ("Pelagic zones (epipelagic / mesopelagic / bathypelagic)", "the open-ocean water layers: the sunlit top / the "
     "dark middle with many carnivores / the deepest dark water", 54),
    ("Bioluminescence", "light made by living things", 54),
    ("Abyssal zone", "the deepest, coldest part of the ocean floor, under high pressure; life depends on debris "
     "sinking from above", 55),
    ("Chemosynthesis", "making food from the energy of chemicals (hydrogen sulfide at vents) instead of light", 55),
    ("Biomagnification", "pollutants becoming more concentrated at each higher trophic level of a food web", 55),
    ("Gulf Stream / Humboldt Current", "the warm current from the Caribbean that warms the U.S. East Coast and "
     "western Europe / the cold current flowing north along the west coast of South America", 57),
    ("Upwelling", "cold offshore winds make cold, nutrient-rich water rise and replace warm, nutrient-poor surface "
     "water", 57),
    ("El Niño–Southern Oscillation", "the Humboldt Current is warmer than usual, upwelling stops, fisheries decline "
     "and climate changes around the world", 57),
]

TERM_INDEX[46] = [
    # ---- key terms
    ("Climate", r"climate", None, "3 def. | 12 oceans | 17 biomes"),
    ("Weather", r"weather", None, "3 def. | 10 rain shadow"),
    ("Solar radiation, sunlight", r"solar radiation|sunlight", None, "4 def., tilt | 8 figure | 43 lakes"),
    ("Tilt of Earth, seasons", r"tilt", None, "4 seasons | 8 figure"),
    ("Topography", r"topograph", None, "10 def. | 3 climate factor"),
    ("Equator", r"equator", None, "4 direct sunlight | 7 doldrums | 14 biome order"),
    ("Tropics", r"tropics", None, "4 def."),
    ("Temperate regions", r"temperate regions", None, "4 def."),
    ("Circulation cells", r"circulation cell", None, "4 def. | 9 figure"),
    ("Low-pressure, high-pressure zones", r"pressure", None, "4-5 def., rainfall | 55 ocean depths"),
    ("Global winds", r"wind", None, "6-7 def., rotation | 10 mountains | 13 monsoon"),
    ("Rotation of Earth", r"rotat", None, "6 winds bend"),
    ("Doldrums", r"doldrums", None, "7-9 def., figure"),
    ("Trade winds", r"trade wind", None, "7-9 def., figure"),
    ("Prevailing westerlies", r"westerlies", None, "7-9 def., Pacific Northwest"),
    ("Polar easterlies", r"easterlies", None, "7 def."),
    ("Windward, leeward side", r"windward|leeward", None, "10-11 def., rain shadow"),
    ("Rain shadow", r"rain shadow", None, "10-11 def., figure"),
    ("Sea breeze", r"breeze", None, "12 day and night"),
    ("Oceans and climate", r"ocean", None, "12 stable temperature | 57 currents"),
    ("Monsoon climate", r"monsoon", None, "13 def., India"),
    ("Lake effect", r"lake effect", None, "13 Great Lakes snow"),
    ("Biome", r"biome", None, "14 def. | 17 latitude, altitude | 21 none in south | 27 richest"),
    ("Latitude", r"latitude", None, "14 biome order | 5 pressure zones | 17 figure"),
    ("Altitude", r"altitude", None, "14 mountain biomes | 17 figure"),
    ("Montane coniferous forest", r"montane", None, "14 def. | 17 figure | 20-21 taiga"),
    ("Alpine tundra", r"alpine", None, "14 def. | 17 figure"),
    ("Tundra, arctic tundra", r"tundra", None, "18-19 def., caribou | 14 biome order"),
    ("Permafrost", r"permafrost", None, "18 def."),
    ("Coniferous forests", r"coniferous", None, "20 def. | 14 biome order | 23 temperate rain forest"),
    ("Taiga", r"taiga", None, "20-22 def., spruce, moose | 15 climograph"),
    ("Temperate rain forest", r"temperate rain forest|old.growth", None, "23 def. | 16 map"),
    ("Old-growth forest", r"old.growth", None, "23 Pacific Northwest"),
    ("Temperate deciduous forest", r"deciduous", None, "24-26 def., layers | 14 biome order | 17 figure"),
    ("Canopy, understory", r"canopy|understory", None, "25 deciduous forest | 29 rain forest"),
    ("Stratification", r"stratification", None, "25 forest layers | 44-45 lakes"),
    ("Humus", r"humus", None, "25 def."),
    ("Tropical rain forest", r"tropical rain forest", None, "27 def. | 14 biome order | 30 world map"),
    ("Epiphytes", r"epiphyte", None, "27 def. | 30 red epiphyte"),
    ("Bromeliads, orchids, ferns", r"bromeliad|orchid", "(epiphytes)", "27 examples"),
    ("Lianas", r"liana", None, "29 rain-forest vines"),
    ("Slash-and-burn agriculture", r"slash.and.burn", None, "28 def."),
    ("Laterite", r"laterite", None, "28 def."),
    ("Shrubland", r"shrubland", None, "31-32 def., chaparral | 15 climograph"),
    ("Chaparral", r"chaparral", None, "31-32 def., fire"),
    ("Grasslands", r"grassland", None, "33-35 def., prairie, savanna | 17 figure"),
    ("Temperate grassland, prairie", r"temperate grassland|prairie", None, "33-34 def., bison"),
    ("Savanna", r"savanna", None, "33-35 def., acacia"),
    ("Desert", r"desert", None, "36-37 def., kit fox | 5 30° high pressure"),
    ("Succulents", r"succulent", None, "36-37 water-storing"),
    ("Aquatic ecosystems", r"aquatic|freshwater|saltwater", None, "38-39 def., figure"),
    ("Water cycle", r"water cycle|evaporat", "(Ch 45)", "38 freshwater route"),
    ("Percolation", r"percolat", None, "38 rainwater | 55 vents"),
    ("Groundwater, water table", r"groundwater|water table", None, "38 def."),
    ("Aquifers", r"aquifer", None, "38 def."),
    ("Mountain streams and rivers", r"stream|river", None, "40 def., trout | 49 channeled rivers"),
    ("Lakes", r"\blake", None, "41-42 def., types | 45 stratification"),
    ("Oligotrophic lake", r"oligotrophic", None, "41-42 def., clear water | 45 figure"),
    ("Eutrophic lake", r"eutrophic", None, "41-42 def., algae"),
    ("Eutrophication", r"eutrophication", "(Ch 45)", "41 def."),
    ("Lake overturn (fall, spring)", r"overturn", None, "43-45 def., figure"),
    ("Epilimnion", r"epilimnion", None, "43-45 def., surface layer"),
    ("Thermocline", r"thermocline", None, "43-45 def., middle layer"),
    ("Hypolimnion", r"hypolimnion", None, "43-45 def., bottom layer"),
    ("Plankton", r"plankton", None, "46 def."),
    ("Phytoplankton", r"phytoplankton", None, "46 def. | 43 epilimnion | 54 epipelagic"),
    ("Zooplankton", r"zooplankton", None, "46 def. | 54 migrate at night"),
    ("Littoral zone", r"littoral", None, "46-47 def., water strider"),
    ("Limnetic zone", r"limnetic", None, "46-47 def., pike"),
    ("Profundal zone", r"profundal", None, "46-47 def., below the light"),
    ("Benthic zone", r"benthic", None, "46-47 def., sediment | 56 ocean floor"),
    ("Wetlands", r"wetland", None, "48-49 def., benefits"),
    ("Marshes", r"marsh", None, "48 def."),
    ("Swamps", r"swamp", None, "48 def. | 52 mangrove | 22 taiga meaning"),
    ("Bogs", r"\bbog", None, "48 def."),
    ("Peat, sphagnum moss", r"peat|sphagnum", None, "48 bogs"),
    ("Estuaries", r"estuar", None, "50 def. | 39 figure"),
    ("Salinity", r"salinity", None, "50 estuaries"),
    ("Mudflats", r"mudflat", None, "50-52 estuaries, birds"),
    ("Mangrove swamps", r"mangrove", None, "50-52 estuaries, coasts | 39 figure"),
    ("Intertidal zone", r"intertidal", None, "51 def."),
    ("Rocky shores, sandy shores", r"rocky|sandy", None, "51 def. | 39 figure"),
    ("Coral reefs", r"coral reef", None, "53 def. | 39 pollutants"),
    ("Zooxanthellae", r"zooxanthellae", None, "53 coral mutualism"),
    ("Filter feeders, scavengers", r"filter feeder|scavenger", None, "53 reef shelters"),
    ("Pelagic zones", r"pelagic", None, "54-56 def., inhabitants"),
    ("Epipelagic zone", r"epipelagic", None, "54-56 def., inhabitants"),
    ("Mesopelagic zone", r"mesopelagic", None, "54-56 def., inhabitants"),
    ("Bathypelagic zone", r"bathypelagic", None, "54-56 def., inhabitants"),
    ("Bioluminescence", r"bioluminescen", None, "54 bathypelagic"),
    ("Abyssal zone", r"abyssal", None, "55-56 def., inhabitants"),
    ("Hydrothermal vents", r"hydrothermal", "(Ch 45)", "55 chemoautotrophs"),
    ("Chemosynthesis, chemoautotrophs", r"chemoautotroph|chemosynth", None, "55 vents"),
    ("Hydrogen sulfide", r"hydrogen sulfide", None, "55 vents"),
    ("Biomagnification", r"biomagnification", None, "55 def."),
    ("Pollutants", r"pollutant", None, "39 estuary | 55 biomagnification"),
    ("Ocean currents", r"current", None, "57-58 def., map | 6 winds"),
    ("Gulf Stream", r"gulf stream", None, "57-58 warms Europe"),
    ("Humboldt Current", r"humboldt", None, "57-58 cold, upwelling"),
    ("Upwelling", r"upwelling", None, "57 def."),
    ("El Niño–Southern Oscillation", r"el ni", None, "57 def."),
    # ---- places, organisms and examples
    ("Pacific Northwest", r"pacific northwest", None, "7 westerlies | 23 temperate rain forest"),
    ("India, southern Asia", r"india", None, "13 monsoon"),
    ("Great Lakes, Buffalo (New York)", r"great lakes|buffalo", None, "13 lake effect"),
    ("California", r"california", None, "20 coniferous coast | 31-32 chaparral"),
    ("Caribou", r"caribou", None, "19 tundra"),
    ("Lichens, mosses", r"lichen|moss", None, "19 tundra | 25 forest floor | 48 sphagnum"),
    ("Spruce, pine, fir", r"spruce|pine|\bfir\b", None, "21-22 taiga | 34 prairie pines"),
    ("Moose", r"moose", None, "21-22 taiga | 48 bogs"),
    ("Bears, deer, beavers, muskrats, wolves", r"beaver|muskrat|wolves", "(taiga)", "21 taiga | 25 lakes and streams"),
    ("Wolverine, mountain lion", r"wolverine|mountain lion", None, "21 montane forest"),
    ("Coastal redwoods", r"redwood", None, "23 tallest conifers"),
    ("Northern spotted owl (Strix occidentalis caurina)", r"spotted owl", None, "23 endangered"),
    ("Squirrels, lynxes", r"squirrel|lynx", None, "23 temperate rain forest"),
    ("Oak, beech, sycamore, maple", r"\boak|beech|sycamore|maple", None, "24 broad leaves"),
    ("Woodchucks, chipmunks, turkeys, pheasants, grouse", r"woodchuck|chipmunk|turkey", "(deciduous forest)",
     "25 ground animals"),
    ("Bobcat", r"bobcat", None, "26 deciduous forest"),
    ("Jaguar", r"jaguar", None, "30 rain forest"),
    ("Mule deer", r"mule deer", None, "31 shrubland"),
    ("Greater roadrunner", r"roadrunner", None, "31-32 chaparral"),
    ("Lizards, snakes", r"lizard|snake", None, "31 shrubland | 36 desert"),
    ("American bison", r"bison", None, "34 prairie"),
    ("Acacia trees", r"acacia", None, "35 savanna"),
    ("Kit fox", r"kit fox", None, "36-37 desert"),
    ("Mayflies, trout", r"mayfl|trout", None, "40 mountain streams"),
    ("Water strider (Gerris)", r"water strider", None, "47 littoral zone"),
    ("Northern pike (Esox lucius)", r"\bpike", None, "47 limnetic zone"),
    ("Crayfishes, mollusks", r"crayfish", None, "47 profundal zone"),
    ("American alligator", r"alligator", None, "48 swamps"),
    ("Rushes, reeds", r"rushes|reeds", None, "48 marshes"),
    ("Turtle grass", r"turtle grass", None, "39 estuary"),
    ("Barnacles, brown algae, seaweeds", r"barnacle|brown alga|seaweed", None, "51 intertidal zone"),
    ("Ghost crabs, sandworms, clams, sand dollars", r"ghost crab|sandworm", "(sandy shores)", "51 burrows"),
    ("Sea stars", r"sea star", None, "52 rocky shores"),
    ("Stony corals", r"stony coral", None, "53 limestone skeleton"),
    ("Jellyfish, squid, whales, sharks, dolphins", r"jellyfish|squid|whale", "(open ocean)", "56 inhabitants"),
    ("Lantern fish, anglerfish, viperfish, gulper", r"lantern fish|anglerfish|viperfish|gulper", "(deep zones)",
     "56 inhabitants"),
    ("Tripod fish, brittle stars, sea cucumbers", r"tripod|brittle star|sea cucumber", "(abyssal zone)",
     "56 inhabitants"),
]

# ======================================================================== Ch 47
GLOSSARY[47] = [
    ("Invasive species", "a nonnative species that spreads and harms its new ecosystem, like the lionfish in the "
     "Atlantic", 3),
    ("Conservation biology", "the field that studies biodiversity in order to conserve natural resources for now "
     "and the future; it emerged in response to the extinction crisis", 5),
    ("Biodiversity", "the variety of life on Earth", 5),
    ("Ecosystem stability", "an ecosystem's ability to keep working and withstand change; high biodiversity "
     "raises it, which benefits human health", 6),
    ("Basic / applied biology", "fields that build knowledge (genetics, ecology, evolutionary biology) / fields that "
     "put it to use (forestry, fisheries biology, wildlife management)", 8),
    ("Bioinformatics", "collecting and analyzing biological information with computers so it is readily "
     "available", 7),
    ("Endangered / threatened species", "in peril of immediate extinction in most or all of its range / likely to "
     "become endangered in the near future", 9),
    ("Genetic diversity", "the genetic variation among the members of a population; with more of it, some "
     "individuals are more likely to survive a change", 12),
    ("Community diversity", "biodiversity from the interactions of the species in a community; saving key species "
     "can save the whole community", 13),
    ("Landscape / landscape diversity", "a group of interacting ecosystems (mountains, rivers, grasslands) / "
     "biodiversity at the level of whole landscapes", 14),
    ("Fragmentation (habitat fragmentation)", "breaking a habitat into small, separate patches (by roads, farms); it cuts "
     "reproduction and food and can disrupt seasonal behaviors", 14),
    ("Biodiversity hotspots", "small regions with a large concentration of species (Madagascar, the Great Barrier "
     "Reef)", 16),
    ("Direct value", "the economic value to humans of species' products and services: medicinal, agricultural, "
     "consumptive use", 17),
    ("Medicinal / agricultural / consumptive use value", "medicines from organisms (rosy periwinkle) / crops, "
     "pollinators and pest control / wild foods and products people harvest (fish, fibers)", 17),
    ("Leukemia / Hodgkin's disease", "a cancer of the white blood cells / a cancer of the lymph nodes; both are "
     "treated with drugs from the rosy periwinkle", 18),
    ("Colony collapse disorder", "the die-off that has wiped out over 30% of U.S. commercial honeybees", 20),
    ("Biological control", "using a pest's natural predators to reduce the damage it does (ladybugs eating "
     "aphids)", 21),
    ("Aquaculture", "the growing of fish and shellfish for human food", 22),
    ("Indirect value", "the value of ecosystem services with no measurable price: chemical cycling, waste "
     "recycling, fresh water, soil, climate, ecotourism", 24),
    ("Heavy metals / pesticides", "toxic metals such as lead and mercury / chemicals that kill pests; biological "
     "communities can break them down or lock them up", 26),
    ("Soil erosion / silt", "soil washing or blowing away, as after deforestation / fine soil that rivers carry and "
     "deposit", 28),
    ("Ecotourism", "travel to enjoy natural settings and local biodiversity, which can earn more than destroying "
     "them", 30),
    ("Habitat loss", "the destruction of the places species live; the leading cause of extinction (85%)", 34),
    ("Exotic species (introduced species)", "nonnative species that migrate, or are brought by humans, into a new "
     "ecosystem", 36),
    ("Horticulture", "growing garden and ornamental plants, one way exotic species are introduced", 36),
    ("Pollution", "any environmental contaminant that harms the lives and health of organisms", 39),
    ("Acid deposition", "sulfur dioxide and nitrogen oxides form acids in the air that fall wet or dry; they weaken "
     "trees and kill lake life", 40),
    ("Wet and dry deposition", "acids falling in rain or snow / acids settling as dry particles and gases", 40),
    ("Eutrophication / algal bloom", "excess nutrient runoff makes algae grow abundantly in lakes / the thick green "
     "layer of algae on the surface; decomposing it uses up the oxygen and fish die", 41),
    ("Ozone depletion / stratosphere", "the destruction of the ozone (O₃) that protects Earth from UV rays, by "
     "chlorine from CFCs / the layer of the atmosphere, about 50 km up, that holds the ozone shield", 42),
    ("Synthetic organic chemicals", "human-made chemicals; some, like nonylphenols, mimic hormones and harm "
     "wildlife", 39),
    ("Coral bleaching", "corals turning white and lifeless when the water warms a few degrees (textbook)", 45),
    ("Freon", "a CFC once used in refrigerators", 42),
    ("Overexploitation", "taking more individuals from a wild population than can be naturally replaced", 46),
    ("Positive feedback cycle (in overexploitation)", "the rarer a species gets, the more valuable each one is, so "
     "the more people hunt the few left", 46),
    ("Poaching", "illegal hunting or capture of wildlife", 46),
    ("CITES", "the 1973 international agreement that keeps trade in wild species from threatening their survival", 46),
    ("Purse-seine fishing / trawling", "a very large net surrounds a school of fish (tuna; dolphins die too) / a net "
     "is dragged along the seafloor, devastating the bottom", 47),
    ("Fishing stocks", "the fish populations available to be harvested", 47),
    ("Keystone / flagship species", "a species whose loss would bring more extinctions (grizzly bear) / a "
     "charismatic species that moves people to protect biodiversity (panda, monarch butterfly)", 49),
    ("Metapopulation", "a large population split into several small isolated ones by habitat fragmentation", 50),
    ("Source / sink population", "stable or growing; births likely exceed deaths / made up of individuals that moved "
     "to a less favorable place; births equal to or below deaths", 50),
    ("Edge / edge effect", "the transition from one habitat to another / edge habitat differs from the patch's "
     "interior (brighter, warmer, drier, windier)", 53),
    ("Restoration ecology", "the subdiscipline of conservation biology that seeks scientific ways to return "
     "ecosystems to their natural state", 55),
    ("Natural history", "how a species or ecosystem lives and works in nature, learned by observing it", 55),
    ("Sustainable development", "an ecosystem that sustains itself while still providing services to humans", 55),
]

TERM_INDEX[47] = [
    # ---- key terms
    ("Invasive species", r"invasive", None, "3 lionfish"),
    ("Exotic species, introduced species", r"exotic|introduced", None,
     "36-38 def., islands | 15 opossum shrimp | 33 50%"),
    ("Native species", r"\bnative", None, "37-38 crowded out, islands"),
    ("Conservation biology", r"conservation biology", None, "5 def. | 8 subdisciplines | 55 restoration"),
    ("Biodiversity", r"biodiversity", None, "5 def. | 9 species count | 16 distribution | 31 ecosystems"),
    ("Extinction", r"extinct", None, "5 crisis | 9 endangered | 33 causes"),
    ("Bioinformatics", r"bioinformatic", None, "7 def."),
    ("Ecosystem stability", r"stabilit|withstand", None, "6 def. | 31 withstand changes"),
    ("Endangered species", r"endangered", None, "9 def. | 35 macaws | 46 CITES"),
    ("Threatened species", r"threatened", None, "9 def."),
    ("Described species", r"described", None, "10 numbers"),
    ("Levels of biodiversity", r"levels", None, "11 three levels"),
    ("Genetic diversity", r"genetic diversity", None, "11-12 def., small populations"),
    ("Community diversity", r"community diversity", None, "13-15 def., Flathead Lake"),
    ("Landscape, landscape diversity", r"landscape", None, "14 def. | 11 three levels | 52 preservation"),
    ("Fragmentation, habitat fragmentation", r"fragment", None, "14 def. | 35 roads | 50 metapopulations | 53 edges"),
    ("Biodiversity hotspots", r"hotspot", None, "16 def., examples | 49 preservation"),
    ("Direct value", r"direct value", None, "17-19 def., wildlife"),
    ("Medicinal value", r"medicin", None, "17-19 def., periwinkle"),
    ("Agricultural value", r"agricultur", None, "20-21 def., pollinators | 17 direct value"),
    ("Consumptive use value", r"consumptive", None, "22-23 def., fish | 17 direct value"),
    ("Pollinators", r"pollinat", None, "20-21 honeybees, bats"),
    ("Leukemia, Hodgkin's disease", r"leukemia|hodgkin", None, "18 rosy periwinkle"),
    ("Colony collapse disorder", r"colony collapse", None, "20 honeybees"),
    ("Biological control", r"biological control|predators of plant pests", None, "20-21 def., ladybugs"),
    ("Aquaculture", r"aquaculture", None, "22 def."),
    ("Indirect value", r"indirect value", None, "24 def."),
    ("Biogeochemical cycles", r"biogeochemical", "(Ch 45)", "24-25 indirect value"),
    ("Waste recycling", r"waste", None, "24-26 decomposers"),
    ("Decomposers", r"decompos", "(Ch 45)", "26 waste recycling | 40-41 acid, eutrophication"),
    ("Provision of fresh water", r"fresh water|freshwater", None, "27 def. | 24 indirect value"),
    ("Heavy metals, pesticides", r"heavy metal|pesticide", None, "26 broken down"),
    ("Flooding", r"flood", None, "27 forests reduce"),
    ("Soil erosion", r"erosion", None, "28 def. | 24 indirect value"),
    ("Silt", r"\bsilt", None, "28 deforestation"),
    ("Regulation of climate", r"climate", None, "29 def., shade trees | 24 indirect value | 44 climate change"),
    ("Shade trees", r"shade", None, "29 energy bills"),
    ("Ecotourism, ecotours", r"ecotour", None, "30 def. | 24 indirect value"),
    ("Productivity, rate of photosynthesis", r"photosynth|productivity", None, "31-32 rises with biodiversity"),
    ("Causes of extinction", r"extinction|habitat loss", None, "33-35 percentages, figure"),
    ("Habitat loss", r"habitat loss", None, "33-35 def., 85%"),
    ("Coral reefs", r"coral reef", None, "34 habitat loss | 3 lionfish | 45 warming"),
    ("Islands", r"island", None, "38 exotics"),
    ("Horticulture", r"horticultur", None, "36 exotic species"),
    ("Pollution", r"pollution", None, "39 def. | 33 24%"),
    ("Acid deposition", r"acid deposition", None, "39-40 def., lakes"),
    ("Wet and dry deposition", r"wet or dry", None, "40 acids"),
    ("Eutrophication", r"eutrophication", None, "41 def., algal bloom"),
    ("Algal bloom", r"algal bloom", None, "41 def."),
    ("Ozone depletion, ozone layer", r"ozone", None, "42 def., CFCs | 39 list"),
    ("Stratosphere", r"stratosphere", None, "42 ozone"),
    ("CFCs (chlorofluorocarbons), Freon", r"cfc|chlorofluoro|freon", None, "42 chlorine atoms"),
    ("Synthetic organic chemicals, nonylphenols", r"organic chemical|nonylphenol", None, "43 def., salmon | 39 list"),
    ("Hormones", r"hormone", None, "43 mimicked"),
    ("Climate change", r"climate change", None, "44-45 def., coral reefs"),
    ("Coral bleaching", r"bleach", None, "45 warming"),
    ("Greenhouse gases", r"greenhouse", "(Ch 45)", "44-45 trap heat"),
    ("Overexploitation", r"overexploit", None, "46-47 def., examples | 33 17%"),
    ("Positive feedback cycle", r"positive feedback", None, "46 def."),
    ("Poaching", r"poach", None, "46-47 tigers"),
    ("CITES", r"cites|convention", None, "46 def."),
    ("Purse-seine fishing", r"purse-seine", None, "47 tuna, dolphins"),
    ("Trawling", r"trawl", None, "47-48 seafloor"),
    ("Renewable resource", r"renewable", "(Ch 44)", "47 fish"),
    ("Fishing stocks, fishing fleets", r"fishing (stocks|fleets|areas)", None, "47 overexploited"),
    ("Conservation techniques", r"preserv|conservation", None, "49 def. | 52 landscape | 55 restoration"),
    ("Habitat preservation", r"preserv", None, "49-51 def., grizzly, owl"),
    ("Keystone species", r"keystone", None, "49 def., grizzly bear"),
    ("Flagship species", r"flagship|flagstone", None, "49 def., charismatic"),
    ("Metapopulation", r"metapopulation", None, "50 def."),
    ("Source population, sink population", r"source|sink", None, "50 def."),
    ("Landscape preservation", r"landscape", None, "52 def., grizzly"),
    ("Edge, edge effect", r"\bedge", None, "53-54 def., cowbirds"),
    ("Restoration ecology", r"restoration", None, "55 def."),
    ("Natural history", r"natural history", None, "55 restoration principle"),
    ("Sustainable development", r"sustainab", None, "55 def."),
    ("Basic biology, applied biology", r"applied|basic biology", None, "8 subdisciplines"),
    # ---- organisms, places and examples
    ("Lionfish", r"lionfish", None, "3-4 invasive, Caribbean"),
    ("Flathead Lake (Montana)", r"flathead", None, "15 opossum shrimp"),
    ("Opossum shrimp (Mysis relicta)", r"opossum shrimp", None, "15 community diversity"),
    ("Kokanee salmon, bald eagles", r"kokanee|bald eagle", None, "15 crash"),
    ("Grizzly bear", r"grizzly", None, "49 keystone | 15 food web | 52 landscape"),
    ("Madagascar, Cape region, Indonesia, Great Barrier Reef", r"madagascar", "(hotspots)", "16 examples"),
    ("Rosy periwinkle", r"periwinkle", None, "18-19 leukemia, Hodgkin's"),
    ("Nine-banded armadillo", r"armadillo", None, "19 medical research"),
    ("Wheat, corn, rice", r"wheat|corn|rice", None, "20 from wild plants"),
    ("Honeybees", r"honeybee", None, "20 $15 billion, mites"),
    ("Lesser long-nosed bat", r"long-nosed bat", None, "21 pollinator"),
    ("Ladybugs, aphids", r"ladybug|aphid", None, "21 biological control"),
    ("Florida", r"florida", None, "30 beach tourism"),
    ("Macaws", r"macaw", None, "35 endangered"),
    ("Brazil", r"brazil", None, "35 roads"),
    ("Japanese honeysuckle", r"honeysuckle", None, "37 introduced vine"),
    ("Mongoose", r"mongoose", None, "37 Hawaii"),
    ("Hawaii (Hawaiian Islands)", r"hawai", None, "37-38 mongoose, myrtle"),
    ("Myrtle tree", r"myrtle", None, "38 Hawaiian Islands"),
    ("Brown tree snake", r"brown tree snake", None, "38 Pacific islands"),
    ("Salmon", r"salmon", None, "43 nonylphenols | 15 kokanee"),
    ("Siberian tiger, Bengal tiger", r"tiger", None, "47 poaching"),
    ("Tuna, dolphins", r"tuna|dolphin", None, "47 purse-seine"),
    ("Dolphin-safe label", r"dolphin-safe", None, "47 meaning varies"),
    ("Alaskan pollock", r"pollock", None, "48 trawling"),
    ("Monarch butterflies, lions, pandas", r"monarch|panda", "(flagship species)", "49 examples"),
    ("Greater Yellowstone Ecosystem", r"yellowstone", None, "51 grizzly bears"),
    ("Northern spotted owl", r"spotted owl", None, "51 old-growth forest"),
    ("Brown-headed cowbird, yellow warbler", r"cowbird|warbler", None, "54 edge effect"),
]
