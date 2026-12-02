# AI for Mathematics: latest developments (focus Sep 1 – Dec 1, 2026; newest first)

Research notes compiled 2026-12-01. Search method: the Exa and Keenable MCP tools were not available in this session (Code Mode `search("exa")` returned nothing), so I used the built-in web search and fetch tools. **Primary sources I read directly:** the Lean FRO/Mathlib RH statement, Terence Tao's blog (Nov 20 and Nov 24 posts), Anthropic's FLT post and repo, Scott Aaronson's blog, Epoch AI's benchmark pages, the DeepMind AlphaProof Code post and paper, PNAS (AlphaEvolve), Math Inc pages, Axiom's GitHub, MathArena, ByteDance Seed, the dots IMO page and the arXiv Nemotron paper. Several timelines come from **secondary aggregators** (applescoop.org, which rates itself "68% reliable"; effortlessmath.com; postcutoff.com, written by AI agents). I flag where a claim rests only on those. "Lean-checked" means a proof checker accepted the proof. It does not mean humans have read it or that the formal statement matches the informal claim.

---

## 1. Open problems solved or advanced with AI (new results vs. literature finds; expert reactions)

### Takeaway
From September to November 2026, labs (mostly OpenAI and Anthropic) went from Erdős-level results to claimed proofs of famous problems: Navier–Stokes blow-up (forced in Sep, unforced in Nov), an ETH refutation (Oct 26), the Riemann Hypothesis (Nov 20, Lean-certified Nov 21), VP ≠ VNP (Nov 23–24) and ω = 9/4 for matrix multiplication (Nov 24). The RH proof has the strongest verification: Lean/Mathlib certified it, but no human understands it yet. Most of the other November claims are unreviewed lab manuscripts. Earlier in 2026 ("Erdős era", Jan–Aug), many "solutions" turned out to be literature finds or easier variants, and experts like Tao and Bloom repeatedly warned about overclaiming.

### Cited Findings

**Newest first (Nov 30 → Sep 1)**

- **Nov 30, 2026 — Axiom (Carina Hong; Ken Ono on staff)**:
  - Released Lean code (3,874 files, more than 1.3M lines) claiming the Extended Riemann Hypothesis for Dedekind zeta functions of totally real and CM fields, plus a new proof route to a generalized Ramanujan–Petersson conjecture via the Weil conjectures.
  - The report itself notes the repos "have not been independently compiled and reproduced by external parties". One result relies on an "external axiom interface", and the preprint is pending.
  - Source: [36kr / 新智元](https://eu.36kr.com/en/p/4091546395769475). This is a secondary Chinese tech-media source; I found no primary Axiom page.
- **Nov 30, 2026 — Tao blog post "On a Physicist's Version of Proofs and Prompts"** (title only seen; content not read) — [Tao blog](https://terrytao.wordpress.com/2026/11/30/on-a-physicists-version-of-proofs-and-prompts/)
- **Nov 27, 2026 — cslib-frontier**: merged a machine-checked Lean proof of PostBQP = PP. This is Aaronson's known 2004 theorem, so the result is a formalization, not a discovery — [applescoop timeline](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes)
- **Nov 26–27, 2026 — "P = BQP" and "factoring in P" rumors (unverified)**:
  - Cryptographer Ian Miers posted "The current rumor is P = BQP" and added "Rumors are, of course, very unreliable." Google's Tarun Kathuria replied "It's not been proven at MIT."
  - No paper exists — [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes)
  - In a blog comment, Aaronson said he had heard "many, many rumors" of factoring in P ("I don't know how much to credit this") and called it "virtually certain" that labs have "one or more bombshells for cryptography" — [pasqualepillitteri.it summary](https://pasqualepillitteri.it/en/news/36835/rsa-broken-by-ai-no-proof-openai-omega-9-4)
  - Separately, on Nov 25, Google Research's "Cogentic" posted an unconditional proven factoring algorithm with a huge constant. It has no practical crypto impact — [AI Weekly](https://aiweekly.co/issues/ai-labs-hold-unpublished-crypto-bombshells-a-top-theorist)
- **Nov 25, 2026 — Scott Aaronson reacts in a post titled "HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT"**:
  - He wrote that "the even bigger shock is that the AI was able to prove any lower bound of the form ω>2. I never expected this challenge to be all that much easier than P ≠ NP."
  - He also discussed OpenAI's companion claim that the linear-gate complexity of the Fourier transform is N(log N)^{1/2+o(1)}, with a matching lower bound.
  - Source: [Shtetl-Optimized, Nov 2026 archive](https://scottaaronson.blog/?m=202611)
  - According to Latent Weekly, Aaronson's working assumption is now that "any proof that comes directly from OpenAI or Anthropic is correct barring information to the contrary" — [Latent Weekly #9](https://latentweekly.com/issues/9-vp-vs-vnp)
- **Nov 24, 2026 — OpenAI adds 9 manuscripts to github.com/openai/math**. None has been reviewed. Claims:
  - **ω = 9/4 exactly.** The lower bound is new; the upper bound ω ≤ 9/4 came in the Oct release. The Lean version covers only circuits without division, while the paper's bound also counts division gates.
  - A strongly polynomial LP algorithm, which would answer Smale's 9th problem.
  - A disproof of the polynomial Hirsch conjecture.
  - The sunflower conjecture for a fixed number of petals.
  - VP ≠ VNP over every field. OpenAI says this subsumes its Nov 23 paper.
  - Sources: [Vibe Math Lab](https://vibemathlab.com/news/openai-matrix-multiplication-exponent-2026-11); [MACCUS](https://maccus.fr/en/openai-vp-vs-vnp-proof/); [MLQ.ai](https://mlq.ai/news/openai-posts-unreviewed-proofs-claiming-answers-to-smales-ninth-problem-and-valiants-vp-vs-vnp-question); [paper PDF](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf)
  - OpenAI's Sébastien Bubeck said he had not expected such a lower bound in his lifetime. He is an interested party — [pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/36835/rsa-broken-by-ai-no-proof-openai-omega-9-4)
  - ECCC hosts an outside "Exposition of OpenAI's Matrix Multiplication in Exponent 9/4", which gives an elementary proof of the upper bound only — [Latent Weekly #9](https://latentweekly.com/issues/9-vp-vs-vnp)
- **Nov 24, 2026 — G.R.H. Polymath launched** on Tao's blog. The guest post is by Anurag Sahay, Will Sawin and Lior Silberman. Its goals:
  - extract a "human-readable and understandable proof of RH and GRH";
  - clarify the related literature;
  - generalize the argument.
  - Discussion runs on a public Zulip (rh-polymath.zulipchat.com) — [Tao blog, Nov 24](https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/)
- **Nov 23, 2026 (Anthropic possibly Nov 24) — VP ≠ VNP (Valiant 1979), proved separately by OpenAI and Anthropic**:
  - Both proofs are Lean-checked.
  - Anthropic's notes say no human mathematician has checked its proof and "This does not settle P vs NP."
  - OpenAI says its model reached the result on Nov 6, 17 days before posting.
  - Lance Fortnow called it "for now, the most important computational complexity result of the year."
  - Sources: [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes); [MACCUS](https://maccus.fr/en/openai-vp-vs-vnp-proof/); [Aaronson, Nov 24](https://scottaaronson.blog/?p=10362). The sources disagree on whether Anthropic posted on Nov 23 or Nov 24 ([AI Weekly](https://aiweekly.co/issues/ai-labs-hold-unpublished-crypto-bombshells-a-top-theorist) says Nov 24).
- **Nov 20–25, 2026 — The Riemann Hypothesis (the biggest item)**:
  - **The announcement.** Levent Alpöge (an Anthropic mathematician on leave from Harvard) posted a four-page note: "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis." It was released as a 17-million-line Lean library — [Nature, Nov 20](https://www.nature.com/articles/d41586-026-03812-7); [alpo.ge/remark.pdf](https://alpo.ge/remark.pdf)
  - **Nov 21: joint Lean FRO + Mathlib Initiative statement.** "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct… We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct." The checks they list:
    - the statement is Mathlib's vetted `RiemannHypothesis`;
    - dozens of people reproduced the compilation;
    - the theorem was compared with Mathlib's statement using `comparator` and `con-leche --compare`;
    - the export was checked by Lean's kernel plus the independent `con-leche` and `con-ron` checkers (formally proved sound relative to set theory) and third-party checkers, all run on an inert export.
    - Source: [Lean community blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/); details at [math.mit.edu/~drew/grh](https://math.mit.edu/~drew/grh/) (Andrew Sutherland)
  - **Tao (Nov 20)** describes it as "an (enormous) Lean-only proof of the Generalized Riemann Hypothesis". Initial analysis suggests it "appears to use the full power of modern developments on the Langlands program and arithmetic geometry", and "the digestion process will take some time" — [Tao blog, Nov 20](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)
  - **Scope conflict.** Effortless Math says the certification covers classical RH and a Dirichlet L-function version, "not every generalized form" — [effortlessmath](https://www.effortlessmath.com/blog/ai-math-breakthroughs-2026). Alpöge claims GRH, per [Scientific American](https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math). The Lean FRO statement explicitly certifies only Mathlib's `RiemannHypothesis`.
  - **Expert reactions:**
    - James Maynard: "If this fully checks out, it is clearly a historic milestone" — [Nature](https://www.nature.com/articles/d41586-026-03812-7)
    - Daniel Litt: "(1) The Lean-formalized proof of the Riemann hypothesis is exceedingly likely to be correct. (2) No human understands it yet." — [Monash Lens, Nov 25](https://lens.monash.edu/the-sacred-object-in-mathematics-the-riemann-hypothesis-ai-and-a-proof-no-human-can-read/)
    - Andrew Granville, as quoted secondhand from Nature: "What he released is garbled." — [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes)
    - Nature (Nov 25) says the community "has broadly accepted the claim", with reactions ranging from celebration to a Caltech PhD student urging a pause in AI development — [Nature, Nov 25](https://www.nature.com/articles/d41586-026-03835-0)
  - **Rival human-written proof.** Ravi Vakil posted Alessandro Masullo's (Stanford PhD 2020, under Brian Conrad) all-human RH preprint the same day, as a "hurried announcement". It is unverified — [Nature](https://www.nature.com/articles/d41586-026-03812-7)
  - **Shorter rewrites.** On Nov 25 shorter Lean editions appeared, but the sources give different sizes: applescoop says "300,000-line", MACCUS says about 76,000 lines, and the link is to github.com/lsernau/grh-lean. Sources: [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes); [MACCUS](https://maccus.fr/en/scott-aaronson-p-vs-np/); [Tao blog comment](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)
  - **Prize status.** The Clay Institute still lists RH as unsolved; its prize requires publication plus two years of acceptance — [effortlessmath](https://www.effortlessmath.com/blog/ai-math-breakthroughs-2026)
  - **Background.** Alpöge said he delayed the announcement because of "a constraint to respect", presumably Anthropic's IPO the week before — [Monash Lens](https://lens.monash.edu/the-sacred-object-in-mathematics-the-riemann-hypothesis-ai-and-a-proof-no-human-can-read/)
- **Nov 20, 2026 — Unforced Euler and Navier–Stokes blow-up** (Tao lists these by how "digested" they are):
  - Alpöge, Buckmaster and Coiculescu: a human-readable proof of finite-time blow-up for unforced 3D incompressible Euler, written "with heavy AI assistance" and formalized in Lean.
  - Alpöge and Buckmaster: unforced 3D Navier–Stokes blow-up with a Lean formalization. The paper is "technically human-readable" (a numerical approximate discretely self-similar solution plus rigorous perturbation theory), but "more work needs to be done to create a proper, professionally written proof." — [Tao blog](https://terrytao.wordpress.com/2026/11/20/unforced-euler-singularity-unforced-navier-stokes-singularity-and-the-generalized-riemann-hypothesis/)
  - The key data file is not public, and parts of the Lean package were not rebuilt — [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes)
- **Oct 26, 2026 — Exponential Time Hypothesis refuted (claimed)**:
  - OpenAI and Anthropic each posted faster algorithms for 3-SAT counting. The Lean code compiles.
  - A working group (Impagliazzo, Paturi, Ryan Williams) is examining OpenAI's version but says this "is not certification."
  - Emanuele Viola (Nov 17): "The AI results did not prove that P equals NP."
  - OpenAI also posted a proof of Sogge's local smoothing conjecture (which implies Kakeya).
  - Two analysts report that OpenAI's proven speed-up beats brute force only above about 10^32 variables.
  - Sources: [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes); [effortlessmath](https://www.effortlessmath.com/blog/ai-math-breakthroughs-2026); [AI Weekly](https://aiweekly.co/issues/ai-labs-hold-unpublished-crypto-bombshells-a-top-theorist)
- **Oct 2026 — "Quasi-Riemann hypothesis" proved by OpenAI** (all zeros in the strip 1/8 < Re s < 7/8) — [Quanta, Oct 19](https://www.quantamagazine.org/ai-proved-the-quasi-riemann-hypothesis-what-happens-now-20261019/) (headline seen; article not read); [effortlessmath](https://www.effortlessmath.com/blog/ai-math-breakthroughs-2026)
- **Oct 20, 2026 — Tao posts "An experimental AI-math challenge"** on tenth-discriminant bounds and Siegel zeroes (title only) — [Tao blog](https://terrytao.wordpress.com/2026/10/20/an-experimental-ai-math-challenge-using-tenth-discriminant-bounds-to-explore-arguments-ruling-out-siegel-zeroes/)
- **Oct 6, 2026 — OpenAI's "Mathocalypse" drop**:
  - 722 manuscripts from an unnamed internal model, posted to [github.com/openai/math](https://github.com/openai/math). OpenAI says about 3 hours of ChatGPT Pro compute went into each result, from about 4,000 problems posed.
  - Next day, 3 papers were withdrawn over a sign error and 14 revised.
  - As of Nov 29 the repo lists 730 manuscripts in 375 families, about 42% of top-line results formalized in Lean. OpenAI calls them "raw research data, rather than polished academic papers" and warns that unformalized results "could have issues."
  - Headline claims include a negative answer to Hilbert's 10th problem over the rationals, the rational Hodge conjecture for CM abelian varieties, and ω ≤ 9/4.
  - Sources: [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes); [Plasma AI](https://www.plasma.ai/research/erdos)
  - Plasma AI's count: results on 40 Erdős problems, with complete solutions claimed for 17 problems not previously listed as solved, 6 new proofs of solved problems and 17 partial results — [Plasma AI, Oct 8](https://www.plasma.ai/research/erdos)
  - OpenAI's own Lean catalogue lists the review status as "unchecked" — [Latent Weekly](https://latentweekly.com/issues/9-vp-vs-vnp)
- **Oct 6, 2026 — erdosproblems.com changes policy.** Thomas Bloom stopped showing open/solved labels and totals and paused new comments and proof claims after a flood of AI-generated claims. He said he had not checked OpenAI's claims and that no problem should yet be treated as closed — [effortlessmath](https://www.effortlessmath.com/blog/erdos-problems-explained)
- **Oct 8, 2026 — AlphaProof Nexus (Google DeepMind, *Science*)**:
  - Formal proof search in Lean resolved 9 of 353 formalized open Erdős problems and 44 of 492 OEIS conjectures, at a few hundred dollars per problem.
  - An expert critic quoted by SMC Spain noted that the paper's own ablation shows a basic generate-and-verify loop ("Agent A") solved the same 9 problems as the full system — [SMC Spain](https://sciencemediacentre.es/en/alphaproof-nexus-new-ai-tool-designed-tackle-mathematical-proofs); arXiv version May 21 per [MetaPrompt](https://metaprompt.ai/posts/ai-open-math-problems-claims-and-verification)
- **Sep–Nov 2026 — Tao essays** (titles seen, not read): "A Severe Misalignment of AI in Mathematics" (Sep 11), "What mathematicians should know about the Lean Theorem Prover: questions of reliability and AI" (Oct 9), "Math 2.0" (Oct 10), "Why are we even doing all this?" (Oct 15), "Mathematics has changed. Let's act like it" (Nov 1), "Lean Grimoire" (Nov 11) — [Tao blog sidebar](https://terrytao.wordpress.com/2026/11/24/g-r-h-polymath/)
- **Sep 8, 2026 — Navier–Stokes blow-up with a smooth external force (OpenAI)**:
  - About 10,000 coordinating agents, with a Lean formalization. OpenAI's own figures are 88 hours and about $15M.
  - The forcing is allowed by Clay's official statement, and Clay said the problem "appears to have been settled" (Sep 11). Many experts called it a loophole, and OpenAI said it will not claim the prize.
  - NPR's headline: "AI solved one of math's hardest problems. Humanity learned nothing (so far)."
  - Sources: [effortlessmath](https://www.effortlessmath.com/blog/ai-math-breakthroughs-2026); [Clay statement](https://www.claymath.org/news/navier-stokes-announcement/); [NPR](https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little); [jamesm.blog](https://jamesm.blog/ai/ai-maths-breakthroughs-2026/)

**Earlier 2026 context (brief)**
- **Aug 10** — An Anthropic research model raised the proven share of zeta zeros on the critical line from 41.6% to 67.2% (Alpöge and Furman, with a Lean formalization). Youness Lamzouri gave an independent proof of a similar bound — [applescoop](https://applescoop.org/story/every-ai-math-science-breakthrough-2026-riemann-p-vs-np-erdos-navier-stokes); [Anthropic](https://www.anthropic.com/research/riemann-zeta)
- **Aug** — OpenAI's internal "Astra" model solved Erdős problems 146, 180 and 183, with human help on the manuscripts — [effortlessmath](https://www.effortlessmath.com/blog/how-ai-solved-erdos-problems)
- **Jul** — Cycle double cover conjecture proved by OpenAI's GPT-5.6 Sol, with a human exposition by Jim Geelen and others ([arXiv 2607.16356](https://arxiv.org/abs/2607.16356)). The Jacobian conjecture was disproved in 3 variables with a counterexample credited to Claude — [effortlessmath](https://www.effortlessmath.com/blog/ai-math-breakthroughs-2026)
- **May 20** — An OpenAI internal model disproved Erdős's unit distance conjecture.
  - Nine mathematicians, including Alon, Bloom and Gowers, wrote a companion paper.
  - Gowers: "if a human had written the paper and submitted it to the Annals… I would have recommended acceptance without any hesitation. No previous AI-generated proof has come close to that."
  - Source: [Quanta, Aug 3](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803)
- **May** — Erdős #1196 (primitive sets) was proved by GPT-5.4 Pro, prompted by amateur Liam Price. The paper was co-authored with Tao and Lichtman — [Quanta](https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803)
- **Jan–Feb**:
  - Erdős #728: GPT-5.2 Pro plus Harmonic's Aristotle. Tao called it close to autonomous.
  - DeepMind's 700-problem Gemini study addressed 13 problems: 5 seemingly novel, 8 found in the literature. The authors flag a risk of "subconscious plagiarism."
  - DeepMind's Aletheia agent (Feb 11).
  - Sources: [MetaPrompt](https://metaprompt.ai/posts/ai-open-math-problems-claims-and-verification); [Cairn Commons](https://cairn-commons.com/guides/erdos-problems-solved-by-ai)
- **Cautionary precedents**:
  - Oct 2025: Kevin Weil's "10 Erdős problems" claim, which Bloom called "a dramatic misrepresentation". They were literature finds.
  - Problem #124 (Aristotle): solved only an easier mis-stated version, per Tao.
  - #333 matched a 1977 Erdős–Newman paper.
  - Sources: [Augmented Educator](https://www.theaugmentededucator.com/p/math-is-solved-or-is-it); [effortlessmath](https://www.effortlessmath.com/blog/how-ai-solved-erdos-problems)
  - Tao (Mar 20 interview): "Fifty-odd problems have been solved with AI assistance… but there's like six hundred to go." His AI-contributions wiki was frozen on Jun 30, with about 13 full AI-standalone resolutions — [tecunningham ai-discovery-data](https://tecunningham.github.io/ai-discovery-data/math-erdos.html)
  - Bloom on category theory: AI "didn't do anything interesting" — [Hayadan](https://hayadan.com/ai-erdos-problems-2026)

### Inferences
- The kind of AI result has shifted. Until mid-2026 most "solutions" were obscure Erdős problems, with frequent literature rediscoveries. Since September, labs have been claiming solutions to central named conjectures in bulk, and verification capacity (human reading, working groups, polymath projects) is now the bottleneck.
- Verification quality varies widely: RH has formal certification from the community, Navier–Stokes, VP ≠ VNP and ETH are Lean-checked by the labs but under review, and ω = 9/4, Smale's 9th problem and polynomial Hirsch are unreviewed and only partly formalized. Any report should keep these tiers apart.
- Human understanding lags far behind: no one can yet explain the RH proof. The G.R.H. Polymath is the main structured effort to fix that.

### Gaps
- I could not read the full Nature Nov 25 article, so the Granville quote is secondhand via applescoop. I did not locate Gowers's, Buzzard's or Litt's full reactions to RH beyond Litt's two-line quote.
- I found no independent expert verification of ω = 9/4, Smale's 9th problem, polynomial Hirsch or the Axiom ERH claim.
- The exact line count of the Nov 25 RH rewrite conflicts between sources (300k vs. about 76k).
- I did not read the content of Tao's "A Severe Misalignment of AI in Mathematics" (Sep 11).
- I found no specific Sep–Nov 2026 math-discovery results from Meta, xAI, DeepSeek or Qwen.

---

## 2. Formal proof / Lean milestones (autoformalization, provers, Mathlib)

### Takeaway
Autoformalization reached an industrial scale. Claude agents formalized Fermat's Last Theorem end-to-end in 11 days (13M lines, Sep 4), and 1,000 Fable 5.2 agents reproduced it in 28.7 hours (Nov 9). The RH proof arrived as a 17M-line Lean artifact. DeepMind's AlphaProof Code verified Signal's libsignal at machine-code level (6.5M lines, Nov 10). Math Inc (Gauss/OpenGauss) and Harmonic (Aristotle, now aimed at software and hardware verification) moved toward commercial verification. Expert critiques note that the AI-generated Lean is bloated and has "little ongoing value" as reusable library code.

### Cited Findings
- **Nov 21, 2026 — Lean FRO and Mathlib Initiative certify the RH Lean proof**, using an inert export and multiple independent kernels/checkers (`con-leche` and `con-ron` carry formal soundness proofs). They cite Buzzard's four criteria in the Xena post "And the proof is checked in Lean" (Nov 12) — [Lean blog](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- **Nov 10, 2026 — DeepMind AlphaProof Code**:
  - Human-plus-agent formal verification of libsignal (PQXDH handshake, Triple Ratchet) at the machine-code level.
  - Gemini 4 Carbon agents, in teams of 40–80, wrote about 6.5M lines of Lean in 4 weeks with 5 researchers. About 1% was flagged for human review.
  - It covers one-to-one chats only, not group messaging or key generation, and assumes the primitives are correct.
  - DeepMind called it the first verification of a widely deployed protocol implementation "by any method."
  - Sources: [DeepMind blog](https://deepmind.google/blog/introducing-alphaproof-code); [paper](https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf); [TNW](https://thenextweb.com/news/google-deepmind-alphaproof-code-signal-encryption-formal-verification)
- **Nov 9, 2026 — Anthropic re-runs FLT with 1,000 agents on an early Claude Fable 5.2**:
  - No Prove2Me and no researcher steering. It took 28.7 hours, one-third of the output tokens, and produced a proof one-seventh the length.
  - The agents were given 60 statements, a one-sentence route sketch and 47 proved lemmas.
  - Anthropic calls it a "toy experiment", and no repo is published for the Nov proof.
  - Sources: [claude.dev blog](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/); [Sulat summary](https://news.sulat.com/2026/11/27/anthropic-lance-martin-talk)
- **Oct 27, 2026 — Harmonic expands Aristotle to formal verification of C and Verilog** (Rust also listed):
  - Case studies: bugs up to 110,000 cycles deep at Tensordyne; three LibTomMath bugs fixed.
  - Harmonic's homepage now leads with software and hardware verification rather than math.
  - Sources: [Harmonic news](https://www.harmonic.fun/news/aristotle-software-hardware-verification/); [harmonic.fun](https://www.harmonic.fun/)
- **Oct 16, 2026 — Xena-blog guest post**: the AI-generated FLT code "probably has little ongoing value"; the value lies in what people can build on formalizations — [Sulat](https://news.sulat.com/2026/11/27/anthropic-lance-martin-talk)
- **Sep 4, 2026 — Anthropic: first complete computer-checked proof of Fermat's Last Theorem**:
  - Claude, a model "roughly comparable to Claude Fable 5.1", ran largely autonomously from Aug 7 to Aug 17 on the Prove2Me platform (Columbia DAPLab, Tianyi Peng).
  - 13M lines of Lean, 29,500 theorems used out of about 30,300 proved, about 6B output tokens.
  - Only Lean's three standard axioms; the comparator matched the statement to Mathlib's.
  - It follows the Darmon–Diamond–Taylor exposition.
  - Sources: [Anthropic](https://www.anthropic.com/news/formalizing-fermats-last-theorem); [GitHub](https://github.com/anthropics/fermats-last-theorem); [timeline PDF](https://www-cdn.anthropic.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf)
  - **Buzzard's reactions:**
    - In Anthropic's post: "AI autoformalization artefacts are now robust enough to be built upon."
    - His blog post was titled "FLT: Anthropic has beaten me to it." He compiled the code himself (13.4M lines, nearly 20× Mathlib's compile time on 96 cores) and audited about 100 non-definition and non-proof lines for exploits. He found none.
    - He continues his own, more modern, human-readable formalization (EPSRC-funded to 2029).
    - Sources: [TNW](https://thenextweb.com/news/anthropic-claude-fermat-last-theorem-lean-buzzard); [Xena blog](https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/); [New Scientist](https://www.newscientist.com/article/2587839-fermats-last-theorem-formalised-by-ai-agents-in-just-11-days/)
  - This closes Freek Wiedijk's "100 theorems" list, on which FLT was the last item — [ZeroSharp](https://www.zerosharp.com/fermats-last-theorem-in-lean)
- **Math Inc (Gauss)**:
  - Gauss completed the Tao–Kontorovich strong PNT challenge in 3 weeks (Sep 2025): about 25,000 lines and more than 1,000 theorems — [math.inc/gauss](https://www.math.inc/gauss)
  - It finished the sphere-packing formalization in dimensions 8 and 24 (Feb 2026, about 200k lines). For dim 8, Gauss did the final stage in 5 days, taking it from 20k to 80k lines, later compressed to 60k. The human authors note "the next frontier… is… writing high-quality reusable code" — [arXiv 2604.23468](https://arxiv.org/html/2604.23468)
  - Released the open-source OpenGauss harness and the FormalQualBench benchmark (23 graduate theorems). OpenGauss solved 8/23 vs. 6/23 for Aristotle (unvalidated) and 4–5 for Claude Code and Codex — [math.inc/formalqualbench](https://www.math.inc/formalqualbench)
  - Veritas Fellows: Tao, Viazovska, Buzzard. Gauss acknowledges DARPA expMath support — [math.inc](https://www.math.inc/)
- **Axiom**: AxiomProver solved all 12 Putnam 2025 problems in Lean (8 within exam time) — [GitHub](https://github.com/AxiomMath/Putnam2025). For its Nov 30 ERH Lean claim, see §1.
- **ByteDance Seed-Prover 1.5** (Dec 2025): 88% of PutnamBench, 80% of Fate-H, 33% of Fate-X, and 11/12 Putnam 2025 problems in 9 hours — [arXiv 2512.17260](https://arxiv.org/html/2512.17260)
- **DeepSeek-Math-V2** (Nov 2025, natural-language self-verification): 118/120 on Putnam 2024 and gold-level on IMO 2025 — [GitHub](https://github.com/deepseek-ai/DeepSeek-Math-V2/)
- **The Erdős catalog is increasingly formalized**: 786 Lean-formalized problems vs. 579 solved statuses at the Sep 28 snapshot — [ai-discovery-data](https://tecunningham.github.io/ai-discovery-data/math-erdos.html)

### Inferences
- Formalization cost has collapsed, from years of person-work to days of agent work. That is why the RH proof could be certified in about 24 hours, and Lean certification is becoming the de facto acceptance standard for AI claims.
- The bottlenecks now are statement fidelity (does the Lean statement say what the mathematicians mean?), code quality and reusability, and human understanding. Tools like comparator, inert exports and independent kernels have emerged to address trust.
- Formal-methods startups such as Harmonic are pivoting toward software and hardware verification, a commercially larger market.

### Gaps
- I found no current figures for Mathlib's size or growth in late 2026.
- I found no Sep–Nov 2026 releases of DeepSeek-Prover, Kimina-Prover, Seed-Prover 2.x or Goedel-Prover. Those searches weren't run within the tool budget, so these are not confirmed absences.
- I couldn't access the Lean Zulip threads directly.

---

## 3. Competition results (IMO 2026, Putnam, others)

### Takeaway
Olympiad math is saturated. At IMO 2026 (Shanghai, Jul 15–16), RedNote's dots-note-3.0 and Huawei's Celia reported perfect 42/42 scores under committee-organized grading. Several US labs reportedly also hit 42/42 in unofficial runs, and NVIDIA's open Nemotron recipe reached gold (30/42). On Putnam 2025, DeepSeek's open agent led the officially graded natural-language evaluation (85.8%), and AxiomProver solved 12/12 in Lean. The Putnam 2026 exam (early Dec 2026) had not yet happened as of these notes.

### Cited Findings
- **IMO 2026 (Shanghai, Jul 15–16; 666 contestants from 117 countries; 7 human perfect scores; gold cutoff 29)**:
  - **RedNote dots-note-3.0**: 42/42 "following official marking organized by the committee". It received the original LaTeX problems, used natural language plus Python execution and self-critique, and no human intervention was allowed — [dots IMO page](https://studio.dots.ai/dots/imo-en.html); [China Daily](https://www.chinadaily.com.cn/a/202607/24/WS6a62d204a310986e2b4671e1.html); [SCMP](https://www.scmp.com/tech/article/3361482/worlds-first-ai-model-earn-perfect-score-maths-olympiad-comes-chinas-rednote)
  - **Huawei Celia**: 42/42, also reported under the formal AI evaluation process — [postcutoff](https://postcutoff.com/e/2026-07-23-imo-2026-ai-perfect-scores)
  - Effortless Math found no IMO-hosted report confirming both scores, and treats them as company announcements relayed by AFP — [effortlessmath](https://www.effortlessmath.com/blog/ai-math-olympiad-imo-gold)
  - Commentator Deedy Das said Anthropic's Fable, OpenAI's Sol, Moonshot's Kimi K3 and Axiom also scored 42/42, not all officially graded. Reportedly Claude Opus 5 solved all six problems without tools — [postcutoff](https://postcutoff.com/e/2026-07-23-imo-2026-ai-perfect-scores); [36kr](https://eu.36kr.com/en/p/3928913573150087)
  - **NVIDIA Nemotron 3 Ultra** (open recipe, natural language only, no tools): 30/42, graded by official IMO graders. It also scored 535.4/600 at IOI 2026, an unofficial run — [arXiv 2609.10712, Sep 9](https://arxiv.org/abs/2609.10712); [The AI Feed, Oct 9](https://theaifeed.com/en/ai-news/nvidia-nemotron-ioi-imo-gold-2026/)
  - **SK Telecom A.X K2**: 29/42, at the cutoff — [DigitalToday, Aug 11](https://www.digitaltoday.co.kr/en/view/91675/skt-ax-k2-posts-top-tier-results-in-ai-math-reasoning-evaluations)
  - **Meta** (Aug 7): IMO "gold", RMM gold-level (self-graded), and perfect scores on the IPhO and APhO theory exams — [36kr](https://eu.36kr.com/en/p/3928913573150087)
  - Context: in 2025, Gemini Deep Think scored 35/42 (officially graded) and OpenAI 35/42 (graded by ex-medalists) — [effortlessmath](https://www.effortlessmath.com/blog/ai-math-olympiad-imo-gold)
- **Putnam 2025** (Dec 6, 2025; results Jan–Feb 2026, context):
  - MathArena ran an officially graded evaluation with the organizers. DeepSeek's open agent (DeepSeek-v3.2-Speciale with the DeepSeek-Math-V2 architecture) led with 85.8%. Gemini 3 Pro, Deep Think 3, GPT-5.1 and GPT-5 Pro were also evaluated — [MathArena, Feb 26](https://matharena.ai/putnam/)
  - AxiomProver: 12/12 in Lean, 8 of them within exam time — [Axiom](https://axiommath.ai/research/from-seeing-why-to-checking-everything)
  - Seed-Prover 1.5: 11/12 in 9 hours — [arXiv](https://arxiv.org/html/2512.17260)
- **AIME 2026**: SK Telecom's A.X K2 tied for the top MathArena score at 97.1% — [DigitalToday](https://www.digitaltoday.co.kr/en/view/91675/skt-ax-k2-posts-top-tier-results-in-ai-math-reasoning-evaluations)

### Inferences
- Within one year, the IMO went from the first gold-level AI scores to multiple perfect scores, including from non-frontier Chinese firms and an open NVIDIA recipe. As a frontier signal it is exhausted.
- The grading regimes differ: committee-organized grading, ex-medalist panels, AI-graded harnesses and Lean verification. Scores are not strictly comparable.

### Gaps
- I found no primary IMO-organizer page confirming the official AI grading results.
- Putnam 2026 hadn't taken place by Dec 1, 2026 (it is typically the first Saturday of December), so no results exist yet.
- I found no Sep–Nov 2026 results from other olympiads (e.g., CMO 2026, ICPC).

---

## 4. Benchmarks (FrontierMath, Epoch, HLE, new benchmarks)

### Takeaway
FrontierMath Tiers 1–4 are saturated. Tier 4 v2 is at 100%, reached by Claude Fable 5.2, GPT-6.2 Astra and GPT-6.1 Sol; Tiers 1–3 v2 at 95.1% (Claude Fable 5.2). Epoch's frontier moved to unsolved-problem benchmarks: on FrontierMath Erdős (68 open problems; Lean proofs required) the best score is GPT-6.2 Astra at 7/68 (10.3%, Nov 17), and FrontierMath Open Problems lists 5 of 49 solved by AI. Caveats: OpenAI funded FrontierMath and has exclusive access to a subset, and the Tier 4 private set is only 41 problems.

### Cited Findings
- **FrontierMath Tier 4 v2** (43 problems, 41 private; v2 released Jun 12, 2026, which fixed errors in 42% of the whole dataset):
  - Top score is 100%. Epoch's page was last updated Nov 17 — [Epoch](https://epoch.ai/benchmarks/frontiermath-tier-4-v2)
  - Leaderboard (aggregator of Epoch data, updated Nov 20): Claude Fable 5.2 (max) 100%, GPT-6.2 Astra 100%, GPT-6.1 Sol 100%, GPT-6 Astra 97.6%, Gemini 4 Neon 97.6%, Gemini 4 Carbon 95.1%, Claude Opus 5.5 95.0% — [aib.vote](https://www.aib.vote/en/benchmarks/frontiermath-tier-4-v2); also [Respan, Nov 20](https://www.respan.ai/models/benchmarks/frontiermath-tier-4-v2-epoch-ai-run)
  - Sep 2026: GPT-6 Astra solved the last unsolved Tier 4 problem (authored by Jay Pantone), reportedly without known shortcuts. Epoch then deemed the tier saturated: it went from about 5% to saturation in about 14 months — [AlphaSignal, Sep 10](https://alphasignal.ai/news/openai-s-gpt-6-astra-cracks-epoch-s-hardest-math-benchmark-in-14-months)
  - Caveats: one problem is worth 2.44 points; standard errors run 4–8 points; v1 and v2 scores aren't comparable — [klu.ai](https://klu.ai/benchmarks/frontiermath-tier4)
- **FrontierMath Tiers 1–3 v2** (295 problems): Claude Fable 5.2 95.1% ± 1.3 (Nov 6), GPT-6.1 Sol 93.7% — [AI.info tracker](https://ai.info/tracker/benchmarks/frontiermath); [Respan](https://www.respan.ai/models/benchmarks/frontiermath-tiers-1-3-v2-epoch-ai-run)
- **FrontierMath Erdős** (announced Sep 1–3, 2026):
  - 68 problems chosen by Bloom, each of which would merit "a paper in a high-level journal". Lean proofs are required; the budget is $300 and 72 hours per problem.
  - At launch GPT-6.1 Sol led with 3/68. 17 of the 68 had been solved by any means as of the Oct 29 update, many of them in OpenAI's Oct 6 release — [Epoch FrontierMath Erdős](http://epoch.ai/benchmarks/frontiermath-erdos); [Epoch hub](https://epoch.ai/benchmarks?colorCategorization=Country&showFrontierTrend=true&tab=eci&view=graph)
  - **Nov 17: GPT-6.2 Astra 7/68 (10.3%)**, including one problem with no prior known solution. The budget is reported as $240 (Epoch) vs. $300 (OpenAI's system card), a discrepancy — [Chafaï AI-Math Watch, Nov 18](https://djalil.chafai.net/aim/archives/20261118T051502Z-84782938.html)
  - As of Nov 22, GPT-6.1 Sol had 3/68 and GPT-6 Astra, Claude Opus 5.5 and Gemini 4 Carbon about 2/68 each. Claude Fable 5.2 and Gemini 4 Neon had not yet been scored — [Manifold](https://manifold.markets/Terminator2/will-any-ai-beat-gpt62-astras-103-7)
- **FrontierMath Open Problems**: of 49 listed, 5 were solved by AI, 5 by humans with AI, and 39 remain unsolved (as of Nov 22) — [effortlessmath](https://www.effortlessmath.com/blog/frontiermath-benchmark-explained)
- **Epoch Capabilities Index**: Claude Fable 5.2 set a new record (173) on Nov 9. Epoch switched the ECI to a Bayesian model on Nov 4 — [Epoch hub](https://epoch.ai/benchmarks?colorCategorization=Country&showFrontierTrend=true&tab=eci&view=graph)
- **Humanity's Last Exam**: aib.vote lists Claude Opus 5.5 as #1 but gives no score — [aib.vote](https://www.aib.vote/en/benchmarks/frontiermath-tier-4-v2)
- **Newer formal benchmarks**: FormalQualBench (Math Inc, comparator-validated) — [math.inc](https://www.math.inc/formalqualbench). Nemotron-IMO-Bench (200 new olympiad problems) — [arXiv 2609.10712](https://arxiv.org/abs/2609.10712)

### Inferences
- Benchmarks with known answers are no longer informative at the frontier. The live metrics are counts of open problems solved under fixed budgets (FrontierMath Erdős and Open Problems), and even these are contaminated by lab releases such as OpenAI's Oct 6 drop.
- OpenAI leads on FrontierMath Erdős and Anthropic on Tiers 1–3 and the ECI. Google's Gemini 4 models are close on Tier 4. The best non-US models trail far behind: on Tier 4, Qwen3.8-Max and Meta Muse Spark 1.3 scored about 46% as of Oct ([klu.ai](https://klu.ai/benchmarks/frontiermath-tier4)).

### Gaps
- I found no primary source for HLE math-subset scores or a current HLE number.
- I did not read Epoch's own newsletter or posts about the Nov 17 Astra Erdős result.
- I did not verify Gemini 4 Neon's 97.6% against Epoch's primary data.

---

## 5. AlphaEvolve-style discovery (constructions, bounds, matrix multiplication) and funding programs

### Takeaway
AlphaEvolve matured into a peer-reviewed (PNAS, Sep 30), open-sourced (GitHub repo created Nov 4) and commercially available (Google Cloud GA, Jul 9) tool. It improved the matrix multiplication exponent upper bound and Ramsey lower bounds. On matrix multiplication, though, OpenAI's claimed ω = 9/4 (upper bound Oct 6, matching lower bound Nov 24) eclipses incremental bound-chasing, if it holds. DARPA's expMath appears mainly as a funder acknowledged by Math Inc. I found no fresh expMath news for Sep–Nov 2026.

### Cited Findings
- **Nov 4, 2026 — google-deepmind/alphaevolve GitHub repo**: a minimal implementation; `/omega` code and data for "the new upper bound on the matrix multiplication exponent discovered by AlphaEvolve", with rational-arithmetic verification; math constructions; and improved matrix-multiplication tensor decompositions — [GitHub](https://github.com/google-deepmind/alphaevolve)
- **Sep 30, 2026 — PNAS paper "Mathematical discovery and exploration can be done at scale"** (Georgiev, Gómez-Serrano, Tao, Wagner et al.):
  - On 67 problems across analysis, combinatorics, geometry and number theory, AlphaEvolve rediscovered the best known solutions in most cases and improved several.
  - Combined with Deep Think and AlphaProof, it took one finite-field Kakeya problem from construction to a Lean proof.
  - The authors warn that flawed evaluators can be "gamed".
  - Sources: [PNAS](https://www.pnas.org/doi/10.1073/pnas.2536158123); [effortlessmath](https://www.effortlessmath.com/blog/alphaevolve-explained)
- **Jul 9, 2026 — AlphaEvolve generally available on Google Cloud** (bring your own evaluator) — [effortlessmath](https://www.effortlessmath.com/blog/alphaevolve-explained)
- **May 7, 2026 — DeepMind "AlphaEvolve impact" post**:
  - Records on lower bounds for the Traveling Salesman Problem and for Ramsey numbers ([arXiv 2603.09172](https://arxiv.org/abs/2603.09172); nine Ramsey lower bounds per effortlessmath).
  - Help with Erdős problems alongside Tao. Tao: tools like AlphaEvolve let mathematicians "quickly test potential inequalities for counterexamples… which greatly improves our intuition."
  - Source: [DeepMind](https://deepmind.google/blog/alphaevolve-impact)
- **Nov 25, 2026 — Gemini 4 agent teams cut the cost of several quantum algorithms**, e.g. an 11.8× reduction for a fusion simulation, with every result proved in Lean — [AI Weekly](https://aiweekly.co/issues/ai-labs-hold-unpublished-crypto-bombshells-a-top-theorist)
- **Matrix multiplication (OpenAI)**: ω ≤ 9/4 (Oct 6), re-derived in outside expositions (ECCC); ω ≥ 9/4 for formal arithmetic circuits (Nov 24), not independently verified, with Lean covering only the division-free case. Before this, the best upper bound was about 2.371 — [Vibe Math Lab](https://vibemathlab.com/news/openai-matrix-multiplication-exponent-2026-11); [Aaronson](https://scottaaronson.blog/?m=202611)
- **DARPA expMath**: Math Inc's Gauss work "gratefully acknowledge[s] the support of DARPA's expMath program" — [math.inc/gauss](https://www.math.inc/gauss); [program page](https://www.darpa.mil/research/programs/expmath-exponential-mathematics)
- **Funding and valuations**: Axiom raised a Series A in Mar 2026 at a reported $1.6B valuation, and Ken Ono left tenure to join it — [36kr](https://eu.36kr.com/en/p/4091546395769475). Hack VC invested in Math Inc (Jun 18, 2026) — [Hack VC](https://blog.hack.vc/why-we-invested-in-math-inc). Harmonic is backed by Sequoia, Kleiner Perkins, Index, Paradigm, Ribbit and ERA — [harmonic.fun](https://www.harmonic.fun/)

### Inferences
- Evolutionary search with automated evaluators (AlphaEvolve) and general reasoning-model agents (OpenAI and Anthropic) are converging. The latter now produce whole proofs, including lower bounds, which construction search alone cannot provide.
- Public funding (expMath) is now dwarfed by private lab and VC investment in AI-for-math.

### Gaps
- I found no Sep–Nov 2026 announcement from DARPA expMath itself (awards, phases) and no other government programs (NSF, EPSRC AI-for-math).
- I didn't find AlphaEvolve's exact new ω upper-bound value in the sources I read.
- I found no specific AlphaEvolve-style results from Meta, xAI or Chinese labs.
