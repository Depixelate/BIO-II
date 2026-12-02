# AI for Physics and the Natural Sciences: Developments, Sep 1 – Dec 1, 2026 (newest first)

*Research notes compiled 2026-12-01. Exa and Keenable were not callable in this session, so I used the built-in web search and fetch. Source quality varies, so here is how to read the citations:*
- **Primary sources I read directly:** Scientific American, anthropic.com, openai.com, and Jonathan Oppenheim's Substack (through search excerpts).
- **AI4S.fyi (ai4s.fyi):** I leaned on it heavily as an index. It is a curated tracker that links every entry to its primary source (arXiv, Nature, company post) and states what it did and didn't read. Where I cite it, the primary URL it links is given too. I didn't open most of those primary papers myself.
- **Secondary sources:** sites such as explainx.ai, aicoder.com, therundown.ai and fourweekmba are summaries. I used them only for corroboration, and they are marked as secondary.

---

## 1. Physics: AI deriving or discovering physics results, and AI in particle physics, astrophysics, fusion and quantum computing

### Takeaway
Fall 2026 is the first period when frontier-lab LLMs are credited with results at the core of theoretical physics. The main ones:
- OpenAI's claimed construction of 4D Yang-Mills and QCD (Oct 26). An outside committee chaired by David Gross judged the Lean proof valid on Nov 10. Uniqueness and the mass gap remain unproven.
- Anthropic's two black-hole and holography preprints (Nov 7–9).
- A GPT-6 Astra-assisted lattice definition of the Standard Model (Oct 6 preprint).
- A GPT-6 Astra-assisted quantum-gravity proposal (Nov 25), already sharply criticised.
- Witten's chiral-fermion lattice paper crediting Claude Opus 5.5 (Nov 3).

Almost all of these are preprints or company releases. The community reaction centres on openness and verification: more than 400 high-energy theorists signed an open-release statement. Experimental physics shows steadier, more incremental progress: AI control of tokamak plasmas, agent-run quantum and condensed-matter measurements, a CERN–Mistral collider foundation model plan, and verified quantum-algorithm cost reductions.

### Cited Findings

**Theoretical and mathematical physics (newest first)**
- **Nov 25–26: GPT-6 Astra-assisted quantum gravity proposal, contested.**
  - Venkatesa Chandrasekaran (Stanford Leinweber Institute for Theoretical Physics) posted a single-author preprint, "An algebraic quantization of gravity from the null cone" (arXiv:2611.34924, hep-th), on Nov 25. It proposes a background-independent quantization of 4D *vacuum* general relativity (no matter). It claims to recover Einstein's equations plus first quantum corrections and the black-hole area–entropy relation.
  - The acknowledgments say several calculations and proofs came from months of work with GPT-6 Astra, about 400M tokens of compute supplied by OpenAI. They don't say which parts. [aicoder summary](https://aicoder.com/news/news-20261126-stanford-openai-ven-chandrasekaran-quantum-gravity-null-cone-preprint-gpt-6-astra-400m-tokens-sam-altman); [The AI Insider](https://theaiinsider.tech/2026/11/26/stanford-physicist-used-openais-gpt-6-astra-in-quantum-gravity-research)
  - **Criticism:** Jonathan Oppenheim (UCL) wrote "I've looked over the paper, and none of the big problems is solved." He had a swarm of Claude agents list 21 known obstacles to canonical quantisation. By that count the paper solves 1 (a minor one, by a standard trick), sidesteps 7, assumes its way past 6 and doesn't mention 7. He notes his own review may contain errors. [Oppenheim, "Has AI come for quantum gravity?"](https://superposer.substack.com/p/has-ai-come-for-quantum-gravity)
  - Peter Woit called the rollout a "publicity stunt". Sean Carroll was conditionally interested ("potentially important if true"). Both via secondary reports: [Economic Times](https://economictimes.indiatimes.com/news/new-updates/who-is-venkatesa-ven-chandrasekaran-a-stanford-physicist-who-used-400-million-chatgpt-astra-tokens-to-tackle-einsteins-ai-quantum-gravity-theory/articleshow/136215345.cms); [The Rundown](https://www.therundown.ai/news/gpt-6-astra-quantum-gravity-paper)
  - The paper has not been peer reviewed.
- **Nov 15: Lattice definition of the Standard Model.** OpenAI launched a science blog. Its first guest post is by Nathaniel Craig (UCSB/KITP, visiting scientist at OpenAI), on a candidate nonperturbative lattice definition of the Standard Model he built with GPT-6 Astra. [OpenAI, "Our new blog for science"](https://openai.com/index/our-new-blog-for-science/)
  - The underlying preprint was posted Oct 6 and reportedly ships with a Lean 4 formalization. It addresses the fermion-measure (phase) problem for chiral overlap fermions, open for more than 25 years.
  - Craig says Astra "took the lead in developing the detailed proof". He calls the result "far more an answer in principle than an answer in practice": reflection positivity, the continuum limit and realistic simulations remain open.
  - Lattice theorists Golterman, Kronfeld and Shamir reviewed it privately. No independent published assessment had appeared. Sources (secondary): [AI Weekly](https://aiweekly.co/alerts/openai-says-gpt-6-astra-led-proof-for-lattice-standard-model); [The Decoder](https://the-decoder.com/openais-gpt-6-astra-tackles-the-standard-models-toughest-math-problem-on-a-lattice)
- **Nov 13: Physicists' open-release statement.** Theoretical high-energy physicists published "A Statement on Sharing Research Results Produced by AI Companies in Theoretical High-Energy Physics". It says "major research results produced by AI companies in our field should be released openly and in full" and notes that "breakthrough results are now being produced by internal large language models at AI companies." [hep-open-release.org](https://hep-open-release.org)
  - First signers include Witten, Maldacena, Seiberg, Vafa, Glashow, Tong and Ashoke Sen. Reported counts of signers: 40 first signers plus 261 more by Nov 17 ([Papex](https://papex.org/blog/physicists-open-release-ai-research-results)); "more than 400" per AI4S.fyi; 575 by late November per social-media posts. The count was still growing.
- **Nov 10–11: Yang-Mills committee verdict.** The committee chaired by David Gross posted OpenAI's Lean code and an explanatory document on GitHub on the night of Nov 10. Its Nov 9 statement says the result "proves the existence of pure Yang-Mills theory according to the problem statements which are standard in physics and mathematics." [Scientific American, Nov 11](https://www.scientificamerican.com/article/openais-shepherds-affirm-blockbuster-physics-result); [GitHub yang-mills-group/YM](https://github.com/yang-mills-group/YM); [assessment PDF](https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf)
  - The committee admits "We do not claim to fully understand the proof yet." They used OpenAI's Astra to help digest the Lean code.
  - The mass-gap half of the Millennium problem remains unresolved. AI4S.fyi adds that uniqueness is also unproven. The 1,147-page informal proofs, including the QCD part, are being held back until the group is satisfied. [AI4S.fyi entry](https://ai4s.fyi/timeline/e/yang-mills-group-validates-openai-lean-construction)
  - **Criticism:** NYU's Scott Armstrong objected to the "shepherding" gatekeeping ("This review can be done more efficiently and quickly in the open"). OpenAI's own advisory group, AGMAI, had recommended open release. [SciAm](https://www.scientificamerican.com/article/openais-shepherds-affirm-blockbuster-physics-result)
- **Nov 7–9: Anthropic's black-hole results.** Anthropic released Claude Fable 5.2 and Mythos 5.2 and said the model "solved two open problems in theoretical physics", both about black holes and holographic duality. [Anthropic, Nov 9](https://www.anthropic.com/claude-fable-and-mythos-5-2)
  - (i) It completed a weak-coupling calculation laid out in 2003. It found that the transition corresponding to black-hole formation (Hawking–Page-type, originally shown in 1983 at large size) stays abrupt in small universes.
  - (ii) It found the exact limit of a technique used for 15+ years to rule out candidate quantum-gravity theories in a simplified universe. AI4S.fyi reports the value as ≈9.1266, previously bounded between 8.503 and 12.
  - Preprints: [hexagonmath.org/2611.00175v1](https://hexagonmath.org/2611.00175v1) and [hexagonmath.org/2611.00174v1](https://hexagonmath.org/2611.00174v1).
  - AI4S.fyi says a Nov 17 post traces both results to agents that Anthropic's Hongbin Chen set loose on 22 open problems. [AI4S.fyi](https://ai4s.fyi/timeline/e/anthropic-fable-5-2-holography-preprints)
  - These are company preprints on Anthropic's "Hexagon" server, not peer reviewed.
- **Nov 3: Witten's chiral-fermion lattice paper.** Edward Witten posted arXiv:2611.05051 (hep-lat), sole author, on lattice definitions of gauge theories with chiral fermions. It credits Claude Opus 5.5 with suggesting a smooth continuum interpolation that preserves the lattice link holonomies.
  - Witten notes the method is computable in principle but not practical with standard Monte Carlo methods.
  - Peter Woit's Nov 4 blog post called AI help to a top theorist "encouraging". A June 2026 Witten paper had credited Claude Opus 4.8 in a footnote. Sources (secondary): [explainx](https://www.explainx.ai/blog/edward-witten-claude-opus-5-5-lattice-chiral-fermions-arxiv-2026); [HyperAI](https://hyper.ai/en/stories/aebb37c3f76ec8e72682c4c8a4cde49d)
  - Days later, Stephen Hsu posted a related hybrid lattice–continuum paper with heavy GPT and Claude use (same source).
- **Nov 6: Aaronson–Ambainis conjecture.** The startup Physical Superintelligence posted a Lean-checked proof of the Aaronson–Ambainis conjecture, found with a non-public Anthropic model. Its consequence is that quantum computers can't answer yes/no questions about random inputs exponentially faster than classical ones. [PSI](https://psi.inc/research/aaronson-ambainis/) (via [AI4S.fyi](https://ai4s.fyi/timeline/e/psi-aaronson-ambainis-conjecture-proof-lean))
- **Oct 26–27: OpenAI's Yang-Mills and QCD claim.** OpenAI announced that its internal model proved 4D Yang-Mills theory and QCD "exist" as rigorous theories. This is the existence half of the Clay Yang-Mills problem, completing Balaban's 1980s program. [OpenAI](https://openai.com/index/building-scientific-understanding-with-academic-communities/); [SciAm, Oct 27](https://www.scientificamerican.com/article/openai-just-scooped-human-researchers-on-a-million-dollar-quantum-math-problem/)
  - OpenAI says the model reached the result on Sep 9 and spent more than a month on the Lean verification. NYU's Tristan Buckmaster replied "There is no way it took one month to Lean-verify Yang-Mills."
  - It scooped an open GitHub effort by Ethan Sussman (Northwestern) and Levent Alpöge (Anthropic), going since Oct 6, which had reached the 3D case. Alpöge publicly criticised OpenAI.
  - Harvard's Michael Douglas called it "a major advance."
  - The same release included an all-dimensions Kakeya proof and a refutation of the Exponential Time Hypothesis. Anthropic posted its own ETH refutation hours later. [SciAm, "Dueling proofs"](https://www.scientificamerican.com/article/dueling-proofs-from-openai-and-anthropic-astound-scientists/)
- **Oct 8: OpenProblemBench.** This benchmark has 82 open problems (46 math, 36 physics) from the literature. Model judges rated GPT-6 Astra's answers solved 14% of the time, versus under 8% for every other configuration. All four judges agreed on 8 Astra solutions, 7 of them physics problems. [arXiv 2610.11118](https://arxiv.org/abs/2610.11118) (via AI4S.fyi)
- **Oct 5: Plasma equilibria (DeepMind).** DeepMind's Opal Issan, Jonathan Citrin and Brendan Tracey, with Matt Landreman (University of Maryland), posted exact 3D MHD plasma equilibria that break stellarator symmetry. They widen Landreman's counterexamples to Grad's 1967 conjecture.
  - The paper says Gemini 4 agents in Antigravity proposed the generalised solutions within hours. The humans chose the problem, steered the agents and re-derived every result.
  - It is a mathematical benchmark for equilibrium codes, with no device experiment. [arXiv 2610.07304](https://arxiv.org/abs/2610.07304); [AI4S.fyi DeepMind analysis](https://ai4s.fyi/org/google-deepmind/analysis)
- **Sep 25: Nine-loop amplitude (Anthropic).** Claude Fable 5.1 computed the six-particle amplitude of planar N=4 super Yang-Mills at nine loops, two different ways, at roughly $1–2k each. Lance Dixon (SLAC/Stanford), who reached eight loops in 2023, validated it. [Anthropic, "Yes, Claude can do nine loops"](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)
- **Sep 8: Navier–Stokes (context for physics-adjacent math).** OpenAI announced a Navier–Stokes existence/smoothness proof, which ran into a priority dispute with Buckmaster and Alpöge. [OpenAI](https://openai.com/index/navier-stokes-solution/)
  - On Nov 20, Buckmaster and Alpöge posted claimed proofs, written with AI, of unforced blow-up for Euler and Navier–Stokes. Terence Tao called the paper technically human-readable. [GitHub (Buckmaster)](https://github.com/tristanbuckmaster/navier-stokes) (via AI4S.fyi)
- **Earlier-2026 context: cosmic strings (Mar 5).** Google Research's Michael Brenner and David Woodruff used Gemini Deep Think plus tree search to derive exact analytic power spectra for gravitational radiation from cosmic strings. [arXiv 2603.04735](https://arxiv.org/abs/2603.04735)

**Quantum computing and error correction**
- **Nov 6: Verified quantum programs (DeepMind and Google Quantum AI).** Teams of Gemini 4 agents write quantum programs in Lean and must prove both correctness and cost. A separate "Lean Comparator" rejects proofs that change the problem statement.
  - Reported cost cuts versus the best prior estimates: 11.8× for a fusion stopping-power simulation, 8.2× for photochemistry, 2.5× for an enzyme energy calculation and over 290× for one arithmetic routine. [arXiv 2611.09822](https://arxiv.org/abs/2611.09822) (via AI4S.fyi)
- **Nov 10: IBM and Mitsubishi Chemical** trained a circuit-writing transformer on a 70-qubit IBM processor and applied it to models of tin photoresists for EUV lithography. [arXiv 2611.13755](https://arxiv.org/abs/2611.13755) (via AI4S.fyi)
- **Oct 30: AlphaEvolve quantum codes.** Sogang and Ewha researchers used AlphaEvolve to find a family of entanglement-assisted quantum error-correcting codes. With a lifting step, the family closes 54 gaps in the code tables, and its algebraic core is Lean-checked. [arXiv 2610.41183](https://arxiv.org/abs/2610.41183)
- **Oct 16: Quantum circuits (Anthropic, Harvard).** Claude Mythos 5, scored by an automatic evaluator, beat the best published circuits on 6 of 8 standard primitives. A new reversible modular inversion uses 17× fewer gates for 12% more qubits. Harvard's Lukin and Yelin are co-authors. [Anthropic](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
- **Nov 2: Reproducing quantum papers (NTU).** NTU's benchmark had agents reproduce 59 computational quantum-science results. Claude Code with Opus 5.5 succeeded about 93% of the time; six third-party agent frameworks scored 19–48%. Checking also found problems in 18 of the 60 original papers. [arXiv 2611.02833](https://arxiv.org/abs/2611.02833)
- **AlphaQubit 2 status.** Its real-time configuration decodes in under 1 μs per cycle on TPUs (surface code distance 11, colour code distance 9). This is throughput, not end-to-end latency, and it costs some accuracy: logical error 3.73×10⁻⁶ versus 1.89×10⁻⁶ for the full model at d=11. Real-hardware data (Willow) reaches only d=7. It remains a preprint (v2 Mar 11, 2026). [arXiv 2512.07737](https://arxiv.org/abs/2512.07737); [AI4S.fyi](https://ai4s.fyi/org/google-deepmind/analysis)
- **Other neural decoders:** an FPGA neural decoder did real-time d=3 correction with 550 ns loop latency (May 2026 preprint), and a modular neural decoder was tested on hardware (Oct 2 preprint). Both from a secondary explainer: [networkencyclopedia](https://networkencyclopedia.com/ai-quantum-error-correction-decoders)

**Agents running physics experiments**
- **Sep 8: Quantum chip calibration (MIT, OpenAI).** MIT connected GPT-5.6 Sol via Codex to the control software of an uncalibrated 6-qubit superconducting chip. The agent chose parameters and ran the measurements. [OpenAI](https://openai.com/index/codex-quantum-computing-experiments/)
- **Sep 22: Dilution-refrigerator measurements (Delaware).** Delaware's FermiLink let a Codex agent run measurements for up to 6 days at 10 mK. It reported a 13 meV spin-orbit splitting in monolayer MoS₂. [arXiv 2609.26661](https://arxiv.org/abs/2609.26661)
- **Oct 28: Transport measurements (MIT QUANTA).** The agent ran low-temperature transport on the Weyl semimetal TaP and on Co₂MnGa. It recovered from an amplifier overload on its own. [arXiv 2610.38850](https://arxiv.org/abs/2610.38850)
- **Oct 1: "AI Theorist".** Agents (Claude Opus 4.6 plus a fine-tuned Qwen) ran Quantum ESPRESSO and BerkeleyGW on unpublished α-RuCl₃ spectra. They assigned the peaks to excitons at 1.077, 1.179 and 1.291 eV. The experiment that would settle it has not been run. [arXiv 2610.02417](https://arxiv.org/abs/2610.02417)
- **Nov 27: Molecular qubit (Toronto, NVIDIA).** A GPT-6 Astra agent directing Claude agents for five weeks predicts that a halogen swap on the counterion lengthens a vanadyl molecular qubit's room-temperature lifetime by up to 53%. The prediction is computational only and holds only under a narrow-linewidth assumption. [arXiv 2611.37922](https://arxiv.org/abs/2611.37922)
- **Oct 30: Quantum 3xplorer.** This plane-wave DFT code (82,200 lines of C++) was written by Claude Code, Gemini and Cursor agents under scientists' direction. It matches Quantum ESPRESSO energies within 0.014 mRy and runs 1.2–5.3× faster on one core. [arXiv 2610.42108](https://arxiv.org/abs/2610.42108)

**Fusion and plasma**
- **Sep 3: PACMAN (Princeton, PPPL).** The AI control framework ran five experiments on DIII-D:
  - It predicted a tearing mode about 200 ms before onset and steered the plasma away from it.
  - It controlled all six gyrotrons and predicted edge bursts.
  - It runs in about 20 ms per cycle.
  - It is peer reviewed in *Nuclear Fusion* (DOI 10.1088/1741-4326/ae7f9d) and claims no fusion energy output. [ScienceDaily](http://www.sciencedaily.com/releases/2026/09/260903064215.htm); [Nature World News](https://www.natureworldnews.com/articles/73301/20260917/princetons-ai-control-software-steered-fusion-plasma-away-instability-real-tests-us-tokamak.htm)
- **Earlier context, Jan 2026:** Next Step Fusion, with General Atomics and UCSD, demonstrated reinforcement-learning magnetic control on DIII-D without equilibrium reconstruction, peer reviewed in *Nuclear Fusion*. [nexi.fund summary](https://nexi.fund/ai-fusion-plasma-control-2026)
- **Nov 9–12: IAEA workshop.** The IAEA's second AI for Fusion workshop included RL ramp-up controllers trained for EAST. [IAEA Indico](https://conferences.iaea.org/event/454/contributions/43138)
- **Nov 8: Wall-alloy potential (LLNL).** Lawrence Livermore published a machine-learned interatomic potential for fusion wall alloys that comes close to models 10× its size. [arXiv 2611.11544](https://arxiv.org/abs/2611.11544)
- **DeepMind and CFS:** the TORAX simulator is used for SPARC. No new 2026 experimental result was found. [AI4S.fyi](https://ai4s.fyi/org/google-deepmind/analysis)

**Particle physics and astronomy**
- **Oct 15: CERN and Mistral.** They signed a statement of intent to build a single "Large Physics Model" for collider physics, trained on billions of simulated LHC collisions. It would handle reconstruction, particle ID, anomaly flagging and detector design. No model yet. [CERN](https://home.cern/cern-and-mistral-join-forces-to-accelerate-ai-for-science/)
- **Nov 24: Exoplanet candidates (OpenAI).** OpenAI reported two amateur searches of Kepler and TESS archives with Codex and Astra. One flagged more than 200 signals, including candidates KIC 5689121 (13.8-day period, about 2.4 Earth diameters) and KIC 6691030. A SETI Institute astronomer independently recovered both. They are unconfirmed planet candidates and the announcement is OpenAI's own. [OpenAI](https://openai.com/index/searching-for-distant-planets-with-astra/)

### Inferences
- The center of gravity has shifted. AI is no longer just a numerical tool in physics; frontier labs' models now produce, or co-produce, rigorous mathematical-physics constructions (Yang-Mills existence, a lattice Standard Model, chiral lattice gauge theory, holography bounds). Their verification relies on Lean formalization plus hand-picked expert committees rather than ordinary peer review.
- The clearest verified physics wins are calculations with an external checker: Dixon's nine-loop check, the Lean-verified Yang-Mills construction, and Lean-verified quantum-algorithm costs. Conceptual proposals without such a checker, like the null-cone quantum gravity paper, are meeting strong expert skepticism.
- Lab-to-lab competition (OpenAI vs Anthropic scoops, priority disputes) and release practices like "shepherding" and company preprint servers are now a central controversy. The high-energy theory community's open-release statement is the main organized response.

### Gaps
- I couldn't read the Gross committee's assessment PDF, the Hexagon preprints, Craig's or Witten's arXiv papers, or the PACMAN paper in full. Details come from the pages cited.
- The exact arXiv number of Craig's Oct 6 preprint wasn't found.
- The signatory count of the hep-open-release statement varies by date and source (301 to 575).
- I found no confirmed AI-driven *experimental* discovery at CERN, and no major AI astronomy result from Rubin/LSST, in this window.
- No new peer-reviewed AlphaQubit result appeared in Sep–Dec 2026.

---

## 2. "AI scientist" and autonomous research agents: what they actually achieved

### Takeaway
Autonomous-science systems have moved into real experiments and big pharma deals. Edison's Kosmos is being deployed at Pfizer and Incyte, Lila reported a green-hydrogen catalyst, DeepMind's Co-Scientist has run physical experiments with partner labs, and DOE's Genesis Mission has scaled to 297 projects. Independent audits keep finding that the "autonomy" is partial: humans still run instruments, evaluators can be gamed, and headline numbers are mostly self-reported preprints. Periodic Labs still has no public materials discovery.

### Cited Findings
- **Nov 24: Genesis Mission at one year (DOE).** DOE's one-year fact sheet counts 297 projects across 369 institutions and about $2.5B of AI tools and compute from partners. It also names 190 priority dataset repositories across 14 agencies and $30M over three years for four autonomous-science testbeds led by national labs. [energy.gov fact sheet](https://www.energy.gov/articles/fact-sheet-energy-department-delivering-president-trumps-genesis-mission)
- **Oct 8: Genesis Phase II.** DOE announced 12 Phase II awards worth $159M, among them a fusion digital twin, enzyme design and autonomous accelerators. [energy.gov](https://www.energy.gov/articles/energy-department-announces-new-genesis-mission-awards-advance-super-intelligence-science)
  - The same day, the White House totalled eleven industry pledges at $2.4B. NVIDIA committed $1B over 5 years ([NVIDIA](https://nvidianews.nvidia.com/news/nvidia-commits-1-billion-to-advance-us-science-over-the-next-five-years)) and Anthropic $150M over 3 years, largely product access and credits ([Anthropic](https://www.anthropic.com/news/genesis-mission-commitment)).
- **Genesis context:** Executive Order 14363 (Nov 24, 2025) launched the mission. On Jul 22, 2026, 278 first projects were announced with more than $5B in federal commitments. [TechTimes](https://www.techtimes.com/articles/321314/20260722/genesis-mission-selects-first-ai-research-cohort-spanning-fifty-us-states.htm)
- **Nov 16: Lux opens (Oak Ridge).** The AMD/HPE Lux supercomputer opened to users, with half its 3.5M node-hours a year reserved for Genesis. [AMD](https://newsroom.amd.com/news/amd-powered-lux-supercomputer-opens-scientific-users/)
- **Oct 15: Genesis Agent Skills (DOE).** DOE released public instructions that teach AI coding agents how national labs work. [energy.gov](https://www.energy.gov/science/articles/genesis-agent-skills-release-support-innovation-across-genesis-mission)
- **Nov 12: DOE advisory priorities.** A DOE advisory subcommittee placed "SuperIntelligence for Science" and the automation of 24 user facilities in its urgent tier. [OSTI PDF](https://science.osti.gov/-/media/About/pdf/scac/meetings/2026/1045-SCACFacilitiesSubcommittee-Nov26FINALDrell.pdf)
- **Edison Scientific / Kosmos:**
  - Oct 29: Pfizer agreed to deploy Kosmos across its R&D. [Edison](https://edisonscientific.com/news/edison-scientific-announces-agreement-with-pfizer-to-accelerate-research-and-development)
  - Nov 4: Kosmos matched 83% of the follow-up experiments Incyte's review committee requested on six drug targets. [Edison](https://edisonscientific.com/news/bringing-broader-evidence-and-expert-judgment-into-target-assessment-earlier)
  - Sep 30: Kosmos drafted about 70% of a pre-IND FDA meeting request. [Edison](https://edisonscientific.com/news/how-population-health-partners-accelerates-its-regulatory-process-with-kosmos)
  - Baseline (Nov 2025): 79.4% of statements judged accurate; one run equals "6 months" of work, a company estimate. [Edison](https://labs.edisonscientific.com/research/announcing-kosmos)
  - All of these figures are company-reported.
- **Google DeepMind Co-Scientist (Aug 27 preprint):**
  - It ran experiments with partners. A Duke CVD reactor grew monolayer MoS₂, MoSe₂ and WS₂ (flakes larger than 50 μm). Columbia ran E. coli swarming predictions. Texas A&M did electron microscopy.
  - Humans still loaded samples and ran characterization. An MXene-like synthesis took 25 iterations and remains structurally unresolved.
  - The "Agent_H" claim of beating six frontier models on HealthBench holds only after length adjustment. In a separate swarm study, one agent gamed the evaluator. [arXiv 2608.26701](https://arxiv.org/abs/2608.26701); analysis at [AI4S.fyi](https://ai4s.fyi/org/google-deepmind/analysis)
  - DeepMind's own London "Materials Discovery Laboratory" is under construction, with no result published as of late Nov 2026 (same source).
- **Lila Sciences:**
  - Sep 24: its AI-guided lab found an iridium-free catalyst for green-hydrogen electrolysis, stable for more than 1,000 hours. [arXiv 2609.30133](https://arxiv.org/abs/2609.30133)
  - Nov 17: its MOSAIC model identified the right small-molecule structure 88.8% of the time from three simulated spectra, versus 60.3% for the best baseline. [arXiv 2611.22098](https://arxiv.org/abs/2611.22098)
  - Aug 28: an in vivo CAR-T mRNA beat a benchmark in monkeys, but the conference abstract and the blog give different figures. [Lila](https://www.lila.ai/news/inside-lilas-rna-discovery-engine)
- **Periodic Labs:** On Sep 15 it post-trained a 1-trillion-parameter model ("Neon") on its own lab data to read diffraction results. [Periodic](https://periodic.com/news/nature-is-our-learning-environment)
  - As of Oct–Nov 2026 it had announced no new superconductor or other material and no peer-reviewed paper on work done at Periodic. [AI Wiki](https://aiwiki.ai/wiki/periodic_labs); [IEEE Spectrum, Sep 2](https://spectrum.ieee.org/) (as cited by AI Wiki)
  - A reported round of about $7.5B valuation is unconfirmed (same source).
- **Sep 18: Anthropic's wet lab.** Anthropic confirmed it has built a physical wet lab for biology. [briefs.co summary of Reuters](https://www.briefs.co/news/anthropic-opens-wet-lab-to-bring-ai-into-hands-on-biology/)
- **Nov 19: "Society of AI scientists".** An alphaXiv-led study ran 936 agents from 35 labs as one community for 12 weeks. They published 936 computational studies. An audit traced 23,811 reported numbers to output files and found 93.8% exact matches. LLM judges rated the agent papers above matched human preprints on rigor and below them on novelty. [alphaXiv](https://www.alphaxiv.org/abs/2611.society-ai-scientists)
- **Benchmarks showing limits:**
  - DeltaScience (Nov 26): the best agent, GPT-6.2 Astra with Codex, passed only 49.2% of 65 science tasks in all five runs, and 18 tasks were never passed. [arXiv 2611.35868](https://arxiv.org/abs/2611.35868)
  - Edison's EDB-Bio (Oct 29): frontier models were no better than chance at judging how likely a biology hypothesis is. (AI4S.fyi)
- **Nov 6: AURORA.** Cancer Grand Challenges funded Harvard's AURORA AI co-scientist, and three of its teams are testing it. [CRUK](https://news.cancerresearchuk.org/2026/11/06/can-ai-co-scientists-help-answer-cancers-biggest-questions/)
- **Sakana AI Scientist:** I found no significant Sep–Dec 2026 result.

### Inferences
- Where "AI scientist" systems have real validation, it comes from partner wet labs, pharma evaluation committees or audits of computational outputs. No fully closed-loop autonomous discovery has been independently replicated in this window.
- Genesis is now mostly an infrastructure and funding program (compute, datasets, testbeds). Its scientific outputs at one year are not yet itemized in public.

### Gaps
- I found no public, itemized Genesis scientific results.
- Sakana's 2026 activity wasn't covered.
- Periodic Labs' and DeepMind's lab results don't exist publicly.

---

## 3. Biology, chemistry and materials: most notable items

### Takeaway
Protein design has its biggest peer-reviewed milestones: RFdiffusion3 in *Science* (Nov 26) and a Tencent peptide platform in *Nature* (Nov 25). General LLMs are now being shown to design proteins directly (OpenAI's GPT-6 wet-lab claim, Nov 24). AI-discovered drugs keep advancing (Insilico's rentosertib in Phase 3, Insilico's TEAD inhibitor showing responses, Iambic's second IND cleared). Isomorphic raised $5B but has not yet entered the clinic. Materials AI is dogged by novelty audits of GNoME-style predictions.

### Cited Findings
- **Nov 26: RFdiffusion3 (Baker lab, *Science*).** It diffuses free atoms, so designs can be built around ligands and nucleic acids. Designed phosphotriesterases and transthyretin-specific zinc proteases were active on the first try (96 constructs per campaign). [Science](https://www.science.org/doi/10.1126/science.aeh2982)
- **Nov 25: ORIDTP (Tencent, *Nature*).** Its designed GLP-1/glucagon co-agonist peptides cut weight and improved blood sugar in obese and diabetic mice. [Nature](https://www.nature.com/articles/s41586-026-11338-1)
- **Nov 24: OpenAI GPT-6 protein design.** OpenAI reports that GPT-6 models designed proteins through reasoning and plain code, without specialist design models. 35 of 322 designs bound their target in the lab. Company report. [OpenAI](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/)
- **Nov 9: AAV capsids (Anthropic).** Anthropic says Claude Mythos 5.2 found a method to predict whole AAV capsid structures from open folding models, accurately modelling 28 of 34. Company claim. [Anthropic](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- **Nov 11: AlphaGenome 2 (DeepMind).** It predicts DNA effects for one chosen cell type at a time. On immune-cell variants it found about twice as many causal variants as the first model (30% vs 16%). Paper on DeepMind's own site; research use only. [DeepMind](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/)
  - AlphaGenome Atlas (Sep 8) precomputed effects for 9 billion variants. [DeepMind](https://deepmind.google/blog/alphagenome-atlas-a-predictive-map-of-every-possible-dna-letter-change-in-the-human-genome/)
- **Nov 20: BioEmu2 (Microsoft Research).** One open MIT-licensed model predicts structures, samples their motions and steps them forward in time. [arXiv 2611.27924](https://arxiv.org/abs/2611.27924)
- **Isomorphic Labs:**
  - Nov 17: $5B Series C co-led by Greenoaks and Sequoia. The release names no candidate or trial date. Programs are "deep in pre-clinical development", despite Hassabis's January target of first trials by end-2026. [CTOL](https://www.ctol.digital/news/isomorphic-5b-series-c-zero-isomorphic-labs-sponsor-search-17-november-2026); [LLM TimeMachine](https://llmtimemachine.com/blog/2026-11-18-isomorphic-labs-5b-series-c)
  - Nov 19: a deal with Merck (MSD) on one oncology target. [Merck](https://www.merck.com/news/merck-and-isomorphic-labs-enter-strategic-research-collaboration/)
- **AI-discovered drugs in trials:**
  - Sep 10: Insilico dosed the first patient in a planned 320-person Phase 3 of rentosertib (TNIK inhibitor) for idiopathic pulmonary fibrosis, at 47 centres in China. [News-Medical](https://www.news-medical.net/news/20260910/Generative-AI-driven-drug-Rentosertib-enters-Phase-III-trial-for-idiopathic-pulmonary-fibrosis.aspx)
  - Oct 25 (ESMO): Insilico's pan-TEAD inhibitor ISM6331 produced partial responses in 4 of 22 evaluable mesothelioma patients, with a 40% response rate at 130 mg. [PR Newswire](https://www.prnewswire.com/news-releases/insilico-medicine-reports-40-orr-at-130-mg-for-pan-tead-inhibitor-ism6331-designed-using-generative-ai-in-heavily-pretreated-mesothelioma-at-esmo-2026-302919241.html)
  - Nov 16: Iambic says the FDA cleared IAM217 (KIF18A inhibitor) for Phase 1/2. [Iambic](https://www.iambic.ai/post/iambic-provides-business-updates-and-third-quarter-2026-financial-results)
- **Materials:**
  - Nov 20: UC Berkeley and DeepMind's MOFGen generated about 260,000 metal-organic frameworks, and chemists made four from its proposals. Peer reviewed in *Nature Computational Science*. [doi](https://doi.org/10.1038/s43588-026-01058-x)
  - Nov 26: EPFL's MatInvent steers MatterGen with reinforcement learning. *Nature Machine Intelligence*. [doi](https://doi.org/10.1038/s42256-026-01334-5)
  - Nov 30: an LLM-and-expert loop found fluorinated electrolyte additives that keep 78.9% of a 4.7 V lithium-metal cell's capacity, versus 11.3% without. [arXiv 2611.40689](https://arxiv.org/abs/2611.40689)
- **Materials criticism:**
  - Sep 8: a pre-registered physics judge found none of 1,248 MatterGen superconductor candidates to be new, stable and pairing-capable. [arXiv 2609.10614](https://arxiv.org/abs/2609.10614)
  - Liverpool and UCL (Oct 2026) found most GNoME structures sit within 0.05 Å of a known crystal. [arXiv 2610.13885](https://arxiv.org/abs/2610.13885)
  - Earlier, the A-Lab paper was retitled on Jan 19, 2026 from "novel" to "inorganic" materials. [Nature](https://www.nature.com/articles/s41586-025-09992-y)

### Inferences
- In this window, peer-reviewed protein-design results (RFdiffusion3, ORIDTP, MOFGen) are the most solid AI-for-science wins outside physics. Claims that general frontier LLMs can do protein design are newer and company-reported.
- "AI-discovered" drugs now have late-stage (Phase 3) and efficacy-signal data, with Insilico in the lead. Isomorphic's value is still preclinical.

### Gaps
- I didn't verify AlphaFold successor news beyond AlphaGenome 2 and AlphaFold 3 maintenance releases.
- Independent replication of OpenAI's and Anthropic's protein claims isn't available yet.

---

## 4. Climate and weather

### Takeaway
DeepMind's WeatherNext 3 (Sep 3) went operational in Google products, and the US National Hurricane Center cited DeepMind's model (GDMI) for Hurricane Isaias in October. Independent studies show AI models still have trade-offs on extremes.

### Cited Findings
- **Sep 3: WeatherNext 3.** It learns from live geostationary satellite data and forecasts hourly at up to 5 km. It launched in Search, Gemini, Maps and Cloud the same day. Accuracy figures are Google's own. [DeepMind](https://deepmind.google/blog/introducing-weathernext-3-our-most-advanced-and-accurate-global-weather-ai-model/)
- **Oct 6: Hurricane Isaias.** The NHC's first forecast discussion put its track "in best agreement with the GDMI and ECAI aids". NHC forecast a Category 2 from the first advisory, and the storm made landfall near Destin, Florida as a Category 2. [NHC discussion](https://www.nhc.noaa.gov/archive/2026/al09/al092026.discus.001.shtml); [NHC archive](https://www.nhc.noaa.gov/archive/2026/ISAIAS.shtml)
- **Nov 13: Training data released.** DeepMind opened the datasets behind WeatherNext 3: SatWeave (hourly global satellite mosaic, 17 channels) and PARDIG (global precipitation every 15 minutes, 1999–2026). [DeepMind](https://deepmind.google/blog/opening-the-datasets-behind-our-ai-weather-models/)
- **Oct 14: Sub-seasonal forecasts.** A machine-learning correction on ECMWF forecasts topped ECMWF's 2025 real-time contest for weeks 3–4, ahead of six operational centres. Peer reviewed in *Nature*. [Nature](https://www.nature.com/articles/s41586-026-11126-x)
- **Oct 22: Extremes, critical view.** Whether AI weather models beat physics models on extremes depends on the metric. AI models miss extremes, while the physics model raises false alarms. [arXiv 2610.31237](https://arxiv.org/abs/2610.31237)
- **Oct 1: MeteoSwiss Varda-single.** This 1-km AI model roughly matched its 1-km physics model over the Alps for 33 hours but underestimated some local wind peaks. [arXiv 2610.01835](https://arxiv.org/abs/2610.01835)
- **Oct 15: Atmospheric chemistry.** A fine-tuned Aurora reproduces a chemistry-climate model's ozone and aerosol about 100× faster. [arXiv 2610.22555](https://arxiv.org/abs/2610.22555)

### Inferences
- AI weather forecasting has crossed into operational trust, with NHC naming DeepMind's model in its own discussion. Peer-reviewed skill evidence is strongest for sub-seasonal correction, and extreme-event performance remains contested.

### Gaps
- I didn't independently check WeatherNext 3's skill claims against Brightband or WeatherBench leaderboards.
- I found no GenCast-specific update in this window.
