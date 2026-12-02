# Answers for the 23 "Type here." boxes, in document order, written as plain paragraphs.
# Each answer is a list of ("", text) pairs; each pair becomes one paragraph (an empty lead means no bold label).
# Source tags in parentheses match the "Sources used" list at the end.

def P(*paras):
    return [("", t) for t in paras]

ANSWERS = [
    # 1 Geographical Area
    P("The Everglades covers the southern tip of the Florida peninsula. Before it was drained, water from the Kissimmee "
      "River filled Lake Okeechobee, and in the wet season the lake overflowed and sent a slow, shallow sheet of water "
      "south to Florida Bay. That's where the nickname \"River of Grass\" comes from.",
      "Everglades National Park protects about 1.5 million acres in Miami-Dade, Monroe and Collier counties. It's the "
      "largest subtropical wilderness in the United States and has the largest mangrove ecosystem in the Western "
      "Hemisphere (NPS).",
      "It's a freshwater wetland: sawgrass marsh, cypress swamps, and mangroves and estuary where the fresh water "
      "meets Florida Bay (Mader Ch 46.3)."),
    # 2 Climate
    P("Subtropical and warm all year, with two seasons instead of four (NPS).",
      "The wet season runs from May to November. It's hot and humid, with thunderstorms most afternoons, and most of "
      "the year's rain falls then. Hurricane season overlaps it.",
      "The dry season runs from December to April. Water levels drop, and fish, birds and alligators crowd into the "
      "deeper spots that stay wet (NPS)."),
    # 3 Abiotic factors
    P("Water is the biggest factor. It moves south as a shallow, slow sheet, and the hydroperiod, meaning how many "
      "months a spot stays flooded, decides what grows there. Deeper channels called sloughs stay wet through the dry "
      "season (NPS).",
      "It's warm with strong sun all year, so plants and algae grow fast. Marshes are among the most productive "
      "ecosystems on Earth (Mader Ch 46.3).",
      "The bedrock is limestone. On top of it is peat, which is dead sawgrass that rots slowly in the low-oxygen water "
      "and builds up, and marl, a limey mud that forms where periphyton grows.",
      "The water naturally has very little phosphorus. The native plants and periphyton are adapted to that, so extra "
      "phosphorus changes the whole community (UF/IFAS; Mader Ch 45.3).",
      "Salinity goes from fresh water inland, to brackish water at the coast, to salt water in Florida Bay.",
      "Lightning fires, hurricanes, droughts and floods are natural disturbances. They're density-independent factors, "
      "which affect a population no matter how crowded it is (Mader Ch 44.4)."),
    # 4 Bacteria
    P("Cyanobacteria are a main part of periphyton, the spongy mats of microbes and algae on plants and the marsh "
      "floor. They photosynthesize, and some fix nitrogen from the air. They dominate the periphyton in summer and fall "
      "(UF/IFAS).",
      "Decomposer bacteria break down dead sawgrass, leaves and animals and return the nutrients to the water (Mader "
      "Ch 45.3). Other bacteria fix, convert and remove nitrogen.",
      "Sulfate-reducing bacteria live in the low-oxygen mud. They also turn mercury that falls from the air into "
      "methylmercury, the toxic form that builds up in food chains (SFWMD)."),
    # 5 Archaea
    P("Methanogens are archaea that live in the waterlogged, oxygen-free peat. They carry out the last step of breaking "
      "down dead plants and give off methane, so they're part of the carbon cycle (Mader Ch 45.3).",
      "Studies of Everglades soils found that many methanogens can also fix nitrogen. Their communities look different "
      "in soils that get extra phosphorus from farm runoff."),
    # 6 Protists
    P("Diatoms and green algae are single-celled algae that make up periphyton along with the cyanobacteria. Diatoms "
      "take over in winter and spring. Periphyton and sawgrass make most of the marsh's food energy, so periphyton is a "
      "base of the food web (UF/IFAS).",
      "Phytoplankton float in Florida Bay and the coastal water and feed small animals and filter feeders.",
      "Protozoans such as amoebas and ciliates live in the periphyton and mud and eat bacteria."),
    # 7 Fungal
    P("Fungi break down tough dead leaves, wood and sawgrass. In tree-island soils they do most of the decomposing, and "
      "they also help break down fallen mangrove leaves that feed the estuary.",
      "Lichens, a fungus living with an alga or cyanobacterium, grow in every land habitat in the park, on bark, rock, "
      "leaves, soil and red mangrove roots. They're most diverse where trees grow (NPS).",
      "Mycorrhizal fungi on the roots of pines and hammock trees help them take up scarce nutrients like phosphorus."),
    # 8 Plantae
    P("Sawgrass is the main marsh plant, and despite its name it's a sedge with saw-toothed edges.",
      "Bald and pond cypress form cypress domes and strands, the swamp parts of the Everglades (Mader Ch 46.3). Red, "
      "black and white mangroves line the coast, where their roots shelter young fish and protect the shore from storms.",
      "Hardwood hammocks are tree islands on slightly higher ground, with gumbo-limbo, live oak and royal palm. Pine "
      "rocklands are slash pine forests that need regular fire.",
      "Wet prairies and sloughs have water lilies, spikerush and bladderwort, which is carnivorous. Turtle grass beds in "
      "Florida Bay feed and shelter fish, shrimp and manatees, and orchids and bromeliads grow on the trees."),
    # 9 Animalia
    P("The American alligator is a keystone species (Mader Ch 47.4). In the dry season it digs gator holes that hold "
      "water, and fish, turtles and birds survive in them.",
      "The Florida panther is an endangered top predator and a K-strategist: it needs a very large range and has few "
      "young that need long care (Mader Ch 44.5). A 2017 FWC and USFWS estimate counted about 120 to 230 adults and "
      "young adults.",
      "Wood storks, roseate spoonbills, great egrets and white ibis nest here, and the park is one of North America's "
      "most important breeding areas for wading birds (NPS). The endangered snail kite eats almost nothing but apple "
      "snails, so it depends on healthy water levels.",
      "Other animals include the American crocodile, West Indian manatee, white-tailed deer, bobcat, raccoon, marsh "
      "rabbit, turtles, frogs, fish such as gar, bass and mosquitofish, crayfish, grass shrimp and insects."),
    # 10 Problems in biotic factors
    P("Most of the prokaryotes here help. Cyanobacteria make food and fix nitrogen, and decomposer bacteria and archaea "
      "recycle nutrients.",
      "Some cause problems. Sulfate-reducing bacteria turn mercury into toxic methylmercury, and when nutrients run "
      "high, cyanobacteria blooms grow in Lake Okeechobee and coastal waters.",
      "Where farm water adds phosphorus, cattails crowd out sawgrass and shade out periphyton, the base of the food web "
      "(UF/IFAS). Invasive plants like melaleuca, Brazilian pepper and Old World climbing fern replace native plants.",
      "Small mammals crashed after Burmese pythons spread (Dorcas et al., 2012). Panthers are few and inbred, and cars "
      "kill some every year (FWC). Wading birds nest less when water levels are off."),
    # 11 Problems in abiotic factors
    P("Canals send fresh water out to the ocean, so the park gets too little in the dry season, and then too much "
      "arrives at once when Lake Okeechobee is released.",
      "The water picks up phosphorus from farms and cities and mercury that falls from the air (SFWMD).",
      "Rising seas and less fresh water let salt water push inland. Salt kills sawgrass roots, and the peat collapses.",
      "Heat and drought dry the peat, so fires can burn the soil itself, and warmer water causes algae blooms."),
    # 12 Problems in invasive species
    P("The Burmese python comes from Southeast Asia and has few predators here. A female lays about 50 eggs per clutch "
      "on average, and pythons eat mammals, birds and even alligators (USGS).",
      "Melaleuca forms dense forests that replace open marsh, Brazilian pepper takes over disturbed land, and Old World "
      "climbing fern smothers tree islands and carries fire up into the treetops.",
      "Argentine black-and-white tegus eat the eggs of alligators, turtles and birds.",
      "Native species didn't evolve alongside these invaders, so they have few defenses against them (Mader Ch 47.3)."),
    # 13 Invasive Species (own answer)
    P("Burmese pythons were most likely released or escaped pets. Some scientists think Hurricane Andrew in 1992 let "
      "more escape from damaged breeding facilities, but that's debated (USGS).",
      "The warm wetlands are a lot like their home range. They have few predators here, they lay about 50 eggs at a "
      "time, and they eat almost anything. With so little holding them back, their population grew quickly, much like "
      "the exponential growth model, before limits set in (Mader Ch 44.3). Tens of thousands now live in South Florida "
      "(USGS).",
      "Since 1997, road surveys found about 99% fewer raccoons and opossums and about 88% fewer bobcats, and marsh "
      "rabbits nearly disappeared where pythons have lived longest (Dorcas et al., 2012).",
      "Pythons now compete with panthers and alligators for the same prey (Mader Ch 45.1), so losing the mid-sized "
      "mammals changes the whole food web. Nonnative species are involved in about half of U.S. endangered-species "
      "cases (Mader Ch 47.3)."),
    # 14 Climate Change
    P("Global sea level has risen about 8 inches since the 1880s and may rise 1 to 4 more feet by 2100 (Mader Ch 45.4). "
      "The Everglades is so flat and low that a small rise moves salt water far inland.",
      "The line where fresh water meets salt water has moved inland at least a kilometer in the last 50 years. Salt "
      "kills sawgrass roots, the peat collapses and the land sinks (FIU research), and mangroves move in and replace "
      "freshwater marsh.",
      "The Everglades refills the Biscayne Aquifer, South Florida's drinking water (NPS), so salt getting into it "
      "threatens water for millions of people.",
      "Warmer water holds less oxygen and feeds algae blooms. In 2015 and 2016, drought and heat led to a large "
      "seagrass die-off and algae blooms in Florida Bay (NPS).",
      "Warmer oceans mean more active hurricane seasons (Mader Ch 45.4), and droughts dry the peat so fires burn "
      "deeper."),
    # 15 Humans
    P("Starting in the early 1900s, canals drained the Everglades for farms and cities, and by the 1930s the sheet flow "
      "across the eastern side had stopped. Over 1,400 miles of canals and levees now control the water, and more than "
      "half of the original Everglades has been destroyed (Florida Museum). Habitat loss is the top cause of extinction "
      "(Mader Ch 47.3).",
      "The Everglades Agricultural Area south of Lake Okeechobee grows sugarcane and vegetables, and its fertilizer "
      "sends phosphorus downstream, where cattails crowd out sawgrass. The textbook describes how fertilizer runoff "
      "overloads the phosphorus cycle (Mader Ch 45.3).",
      "Around 1990, waste incinerators and power plants were the main sources of the mercury falling on South Florida. "
      "Bacteria turn it into methylmercury, which biomagnifies up the food chain (Mader Ch 46.3), and high levels "
      "turned up in fish, wading birds, alligators and panthers (SFWMD). Mercury in wildlife dropped after incinerator "
      "emissions were cut, so pollution rules do work.",
      "Urban sprawl paved over the eastern edge, roads split the habitat, and cars kill panthers every year (FWC). "
      "Released exotic pets became invaders, and burning fossil fuels drives climate change."),
    # 16 Problems to address and why
    P("First, the water: its quantity, quality, timing and distribution. This is the root cause, and fixing the flow "
      "brings back habitat, pushes back salt water and protects drinking water. \"Get the water right\" is also the main "
      "goal of the official restoration plan, CERP.",
      "Second, invasive species, especially the Burmese python. The damage grows every year we wait, and the textbook "
      "says restoration should start as quickly as possible (Mader Ch 47.4).",
      "Third, habitat loss and fragmentation. The panther needs a huge connected range, and as a K-strategist it can't "
      "bounce back quickly (Mader Ch 44.5, 47.4).",
      "I chose these three because they cause most of the other problems and there are already agencies that can act "
      "on them."),
    # 17 How to fix the problems
    P("I'd follow the textbook's three restoration principles (Mader Ch 47.4). Start fast, to protect what's left "
      "before more is lost. Copy natural processes: restore sheet flow, use controlled burns and biological pest "
      "control, and let wetlands clean the water (bioremediation). Aim for sustainable development, an ecosystem that "
      "keeps itself going while still giving people clean water, flood protection and jobs.",
      "In practice that means storing and cleaning water south of Lake Okeechobee and sending it south under the "
      "roads, removing invasives and stopping new ones, reconnecting habitat, and checking the results so the plan can "
      "be adjusted."),
    # 18 Actions and why
    P("Finish the EAA Reservoir and expand the Stormwater Treatment Areas. The reservoir stores Lake Okeechobee water "
      "that now gets dumped on the coasts. The treatment areas are built marshes whose plants pull phosphorus out of "
      "the water, and they've lowered it by about 80% (SFWMD). This copies the way natural wetlands clean water (Mader "
      "Ch 46.3).",
      "Raise more of the Tamiami Trail onto bridges and fill old canals, so water spreads south as sheet flow again "
      "(NPS, CERP). More fresh water pushes back salt water and protects the aquifer.",
      "Pay python hunters year-round. Over 23,000 pythons have been removed since 2000 (FWC). Add detector dogs, "
      "radio-tagged scout snakes that lead trackers to breeding females, and eDNA tests to find snakes in new areas, "
      "and keep the yearly Python Challenge, which removed 294 pythons in 2025, for public awareness. Removing breeding "
      "females lowers the birth rate, which slows population growth (Mader Ch 44).",
      "Promote FWC's Exotic Pet Amnesty program, which lets owners give up exotic pets with no penalty instead of "
      "releasing them. Prevention is cheaper than control.",
      "Keep releasing tested insects against invasive plants. The melaleuca weevil and psyllid cut melaleuca seed "
      "production by up to 90% (USDA), and the textbook names biological pest control as a restoration tool (Mader Ch "
      "47.4).",
      "Use prescribed burns in pinelands and marshes. They copy natural lightning fires, reduce fuel for wildfires and "
      "keep woody invaders down.",
      "Build more wildlife crossings with fencing, since panther road deaths dropped sharply where they were built "
      "(FWC), and protect land in a wildlife corridor. Landscape preservation helps the other species that share the "
      "range (Mader Ch 47.4).",
      "Use the panther as a flagship species to win public support (Mader Ch 47.4), teach people to use less lawn "
      "fertilizer, and ask them to report exotic animals with FWC's IveGot1 app."),
    # 19 Agencies
    P("The U.S. Army Corps of Engineers is the federal lead that designs and builds CERP projects. It built the original "
      "canals and has the engineering skill and authority to change them.",
      "The South Florida Water Management District is the state partner for CERP. It runs the treatment areas, controls "
      "water levels and pays python hunters, so it handles the water day to day.",
      "The National Park Service manages Everglades National Park, including its fire program, research and visitor "
      "education.",
      "The Florida Fish and Wildlife Conservation Commission (FWC) is the state wildlife agency. It runs python removal, "
      "the Python Challenge, Exotic Pet Amnesty, panther management and wildlife crossings.",
      "The U.S. Fish and Wildlife Service enforces the Endangered Species Act for the panther, snail kite and wood stork "
      "and runs wildlife refuges.",
      "USGS does research and monitoring on pythons, water and sea level, and the USDA finds and tests biocontrol "
      "insects. The plan needs their science.",
      "The Seminole Tribe and Miccosukee Tribe live in and depend on the Everglades and have generations of knowledge "
      "about it, so they're partners and stakeholders.",
      "Nonprofits and universities, such as the Everglades Foundation, Audubon Florida, UF and FIU, add science, "
      "volunteers, advocacy and money."),
    # 20 Sustainability
    P("Mostly sustainable, because the main actions restore natural processes. Once water flows the natural way, the "
      "wetland does much of the work itself: it cleans the water, builds peat and pushes back salt. The textbook calls "
      "this sustainable development (Mader Ch 47.4).",
      "The tools already work. The treatment areas have lowered phosphorus by about 80% (SFWMD), insects cut melaleuca "
      "seed production by up to 90% (USDA), and crossings sharply cut panther road deaths where they were built (FWC).",
      "Some of the work has to keep going. Pythons can't be wiped out, so control has to continue. The treatment areas need upkeep, "
      "and the sea keeps rising, so the plan has to be checked and adjusted over time."),
    # 21 Challenges and pushback
    P("Money and time are the biggest problems. CERP's price has grown from about $8 billion in 2000 to about $23 "
      "billion, funding delays slow it down, and the projects take decades.",
      "Farm and sugar groups may push back on giving up land for reservoirs and on stricter phosphorus limits, because "
      "they're worried about jobs and profits. Homeowners and cities worry about flooding, water supply and property "
      "rights, and developers may oppose protecting land.",
      "Airboat operators, hunters, anglers and the tribes may object if changing water levels affect their land.",
      "Pythons are camouflaged and hard to find, and there are tens of thousands of them. Sea-level rise and hurricanes "
      "may also outpace the restoration and damage new structures."),
    # 22 Community and economy
    P("It protects drinking water for millions of people and lowers flood risk. Cleaner water means fewer harmful "
      "algae blooms on the coasts, which helps health, fishing and property values.",
      "It creates jobs in construction, python removal and tourism. Everglades National Park gets about 1 million "
      "visitors a year, and their spending supports hundreds of local jobs (NPS). Florida Bay's fisheries would be "
      "healthier too.",
      "The costs are tax money, some farmland turned into reservoirs or marsh, road construction for a while, and "
      "possible limits on water use in droughts."),
    # 23 Timeline (matches the deck)
    P("Year 1: start the education campaign, expand python removal and pet amnesty, and line up partners and funding.",
      "Years 1 to 3: start a controlled-burn schedule, release biocontrol insects and set up eDNA monitoring.",
      "2029: the EAA Reservoir should be finished (SFWMD).",
      "Years 5 to 10: build more panther crossings and protect the first corridor land.",
      "Years 10 to 15: fill old canals and raise more of the Tamiami Trail, while tracking salinity, peat and "
      "wading-bird nesting.",
      "Years 15 to 30+: finish the remaining CERP projects. Peat and tree islands rebuild slowly, and invasive control "
      "and monitoring go on for good.",
      "Realistically it takes more than 30 years, because ecosystems recover much more slowly than they're damaged."),
]

SOURCES = [
    "Mader, S. S., & Windelspecht, M. (2024). Biology (2024 release). McGraw Hill. Chapters 44-47.",
    "National Park Service. (n.d.). Everglades National Park. https://www.nps.gov/ever/",
    "U.S. Geological Survey. (n.d.). How have invasive pythons impacted Florida ecosystems? "
    "https://www.usgs.gov/faqs/how-have-invasive-pythons-impacted-florida-ecosystems",
    "Dorcas, M. E., Willson, J. D., Reed, R. N., Snow, R. W., Rochford, M. R., Miller, M. A., Meshaka, W. E., Jr., "
    "Andreadis, P. T., Mazzotti, F. J., Romagosa, C. M., & Hart, K. M. (2012). Severe mammal declines coincide with "
    "proliferation of invasive Burmese pythons in Everglades National Park. Proceedings of the National Academy of "
    "Sciences, 109(7), 2418-2422. https://doi.org/10.1073/pnas.1115226109",
    "South Florida Ecosystem Restoration Task Force. (n.d.). Comprehensive Everglades Restoration Plan (CERP). "
    "https://www.evergladesrestoration.gov/comprehensive-everglades-restoration-plan",
    "South Florida Water Management District. (n.d.). Water quality improvement (Stormwater Treatment Areas). "
    "https://www.sfwmd.gov/our-work/wq-stas",
    "Florida Fish and Wildlife Conservation Commission. (n.d.). Wildlife crossings (Florida panther). "
    "https://myfwc.com/wildlifehabitats/wildlife/panther/wildlife-crossings/",
    "Florida Museum of Natural History. (2025). Threats to the Everglades. South Florida Aquatic Environments. "
    "https://www.floridamuseum.ufl.edu/southflorida/regions/everglades/threats",
    "Also used: UF/IFAS EDIS publication SS522 (Everglades periphyton); USDA ARS pages on melaleuca biological control; "
    "FIU saltwater-intrusion research (Science News, \"A freshwater, saltwater tug-of-war is eating away at the "
    "Everglades\").",
]
