# Frontier AI outside Anthropic/OpenAI, and the state of the field (roundup as of 2026-12-01)

Research method note: Exa and Keenable were not reachable in this session, so I used the built-in web search and fetch. I read primary pages directly where I could: the DeepMind news index, x.ai/news and the Grok 4.7 post, the Artificial Analysis leaderboard, the ARC Prize results page, the METR home page and its Nov 20 capability update. The blog.google posts (Gemini 4 launch posts), epoch.ai and lmarena/arena.ai returned transport or 403 errors, so the Gemini 4 benchmark figures below come from ARC Prize (primary) plus secondary aggregators, and are labelled that way. Every date is from the cited page. "Company claim" means vendor-reported; "independent" means a third-party evaluator (Artificial Analysis, ARC Prize, METR, Vals, Epoch).

## 1. Latest model releases and leaderboard standings (newest first)

### Takeaway
Between September and November 2026, Google shipped a whole new Gemini 4 family (Argon in Sep, Carbon in Oct/Nov, Hydrogen and Neon in Nov). On independent indices Gemini 4 Neon and Carbon now sit just behind or level with the top Anthropic and OpenAI models. Meta re-entered the frontier with closed-weight Muse Wonder (Oct 12). xAI's newest model is Grok 4.7 (Sep 21); Grok 5 is still unreleased. Chinese labs (Moonshot's Kimi K3.1 Pro, Alibaba's Qwen4-Max, Zhipu's GLM-5.x, DeepSeek V4.1-Flash) lead among open or cheap models, but they trail the US frontier by roughly 15–20 points on the Artificial Analysis Intelligence Index.

### Cited Findings

**Current independent leaderboard snapshot (Artificial Analysis Intelligence Index, fetched 2026-12-01)**
- #1 is Claude Fable 5.2 (max) at 65. Next come GPT-6.2 Astra (max) 62, **Gemini 4 Neon (xhigh) 62**, **Gemini 4 Carbon (high) 60**, Claude Opus 5.5 59, GPT-6.2 Sol 57, Claude Sonnet 5.5 55, **Gemini 4 Hydrogen 54**, GPT-6.1 Terra 51, **Gemini 4 Argon 51**, **Meta Muse Wonder Full 50**, **Kimi K3.1 Pro 47** (top open-weights model), Muse Wonder 44, **Qwen4 Max 43**, StepFun Step 5 40, **Grok 4.7 (xhigh) 35**, Tencent Hy4 35, **DeepSeek V4.1 Flash 1017 32**, **GLM-5.3 32**, **Mistral Large 4 26**, DeepSeek V4 Pro 0813 23. NVIDIA's best listed is Nemotron 3.5 Super VL at 14. — [Artificial Analysis LLM Leaderboard](https://artificialanalysis.ai/leaderboards/models)
- Artificial Analysis lists 55 open-weights models out of 128 ranked. The top open ones are Kimi K3.1 Pro (47), Tencent Hy4 (35) and DeepSeek V4.1 Flash 1017 (32). — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- Cost matters too: Gemini 4 Neon (xhigh) costs $6.44 per index task against $26.54 for Claude Fable 5.2 (max), and DeepSeek V4.1 Flash costs $0.60. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- LMArena and the Epoch Capabilities Index could not be fetched (arena.ai returned 403; epoch.ai had a transport error). See Gaps.

**Google DeepMind: the Gemini 4 family (Sep–Nov 2026)**
- The DeepMind news index lists, newest first: "Introducing Gemini 4 Neon" (Nov 2026); "Introducing Gemini 4 Hydrogen" (Nov 2026); "Gemini 4 Carbon is now available" (Nov 2026); "Gemini 4 Carbon: Our next frontier model" (Oct 2026); "Developing Gemini 4 Argon responsibly and safely", "Gemini 4 Argon for Robotics" and "Gemini 4 Argon: Built to solve your hardest problems" (Oct 2026); "Gemini 4 Argon: our next era of frontier intelligence" (Sep 2026). The same index also lists Genie 4 (world model, announced Oct, available Nov), Gemini Omni 1.2 Flash (Nov), Gemini Robotics 2.5 (Nov) and EmbeddingGemma 2 (Oct). The index gives months only, not days. — [Google DeepMind News](https://deepmind.google/discover/blog/)
- **ARC-AGI, independent (ARC Prize verified):** Gemini 4 Carbon scores 98.5% on ARC-AGI-1 (medium effort), 94.2% on ARC-AGI-2 (medium, about $0.38/task), 63.9–65.1% on ARC-AGI-3 with the standard harness, and 96.9–99.1% on ARC-AGI-3 with Google's "provider adapter" harness. — [ARC Prize: Gemini 4 Carbon results](https://arcprize.org/results/google-gemini-4-carbon). A post dated Nov 10–11 relaying ARC Prize says Carbon beat Argon by about 18 points on ARC-AGI-3 in the standard harness. — [X post relaying @arcprize](https://x.com/TeksEdge/status/2120320610320400788)
  - Caveat: the roughly 35-point gap between the standard and provider-adapter harnesses on ARC-AGI-3 shows how much these scores depend on scaffolding.
- **Humanity's Last Exam (secondary report of the lastexam.ai table):** Claude Fable 5.2 74.3%, Gemini 4 Carbon 63.6%. The same source says Gemini 4 Carbon spends about 59,200 tokens per question, against about 8,800 for Fable 5.2 and 5,200 for GPT-6 Astra. — [TrueIQ guide](https://trueiq.si/guides/arc-agi-vs-humanitys-last-exam). I couldn't open lastexam.ai's own table to confirm this.
- **Small independent test:** on 13 hard ARC-AGI-2 tasks (39 attempts per model), Gemini 4 Neon got 79% and Carbon 77%, against Claude Fable 5.2 74%, GPT-6 Astra 72%, Gemini 4 Argon 54% and Claude Opus 5.5 51%. Neon used about 34k output tokens per answer, against about 2.5k for GPT-6 Astra. — [dejan.ai](https://dejan.ai/blog/arc-agi-2-hard-tasks-10-models). This is a small sample from a single blogger.
- Secondary report: Gemini 4 Argon has a 1,048,576-token context, and Google said it "tied for first on CWE-Bench v1 with 68 percent". — [Cognativ](https://www.cognativ.com/blog/google-gemini-3) (company claim relayed by a secondary site)
- Context, earlier: Gemini 3 Pro launched Nov 18, 2025 and was the first model past 1500 Elo on LMArena (1501). — [VentureBeat](https://venturebeat.com/technology/google-unveils-gemini-3-claiming-the-lead-in-math-science-multimodal-and). Gemini 3.1 Pro followed in Feb 2026 and Gemini 3.5 Flash on May 19, 2026. — [nexos.ai](https://nexos.ai/blog/gemini-3-benchmarks); [BenchLM](https://benchlm.ai/models/gemini-3-6-flash)

**Alibaba Qwen: Qwen4-Max (Nov 16, 2026)**
- Released Nov 16, 2026: closed weights, API only, sparse MoE with a reported 2.4T total / 71B active parameters and a 1M context. — [DataStudios](https://www.datastudios.org/post/qwen4-max-vs-kimi-k3-1-pro-comparison); [A2Agent](https://a2agent.me/blog/qwen4-max-vs-kimi-k3-1-pro)
- Independent: Artificial Analysis gives it 43, 9 points above Qwen3.8 Max (34) and 3 below Kimi K3.1 Pro (46 at the time). On HLE-Diamond it rose from 24% to 45%, and it uses 39% fewer output tokens than Qwen3.8 Max. — [Artificial Analysis LinkedIn post](https://www.linkedin.com/posts/artificial-analysis_alibaba-has-launched-qwen4-max-gaining-9-activity-7527928720452595712-7Ctg)
- Company claim (Alibaba's chart): HLE 51.7%, DeepSWE v1.1 75.7%, Terminal-Bench 4.0 48.5%. Alibaba's chart leaves out the top models (Claude Fable 5.2, Gemini 4 Carbon), and Vals AI calls it the top-scoring Chinese model on its index (63.20%). — [The Decoder](https://the-decoder.com/alibabas-qwen4-max-takes-on-opus-5-5-gpt-6-and-kimi-k3-1-pro-at-much-lower-prices); [geotoolbox](https://geotoolbox.ai/blog/qwen-4)
- Context: Alibaba opened the text weights of Qwen3.8-Max on Aug 12, 2026 under a bespoke license. — [geotoolbox](https://geotoolbox.ai/blog/chinese-ai-models-compared)

**Moonshot: Kimi K3.1 Pro (Oct 23, 2026)**
- Open weights under a custom Kimi license; MoE with a reported 2.8T total / 104B active parameters; 1M context. Company-reported scores: Terminal-Bench 4.0 65.7–67.2%, HLE 51.1%, GPQA Diamond 94.2%, FrontierMath T1–3 78.2%. — [vandatateam](https://vandatateam.com/ai-model-benchmarks/compare/kimi-k3-1-pro-vs-qwen4-max); [A2Agent](https://a2agent.me/blog/qwen4-max-vs-kimi-k3-1-pro)
- Independent: Artificial Analysis ranks it the #1 open-weights model, at 47. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- Moonshot stopped offering the K2 series to new users from Oct 31, 2026 and plans to retire it by the end of Dec 2026. — [nhimg](https://nhimg.org/deepseek-vs-qwen-vs-kimi-vs-glm)

**Meta: Muse Wonder / Muse Wonder Full (Oct 12, 2026)**
- These are Meta Superintelligence Labs' first frontier-class models, led by Alexandr Wang. Unlike Llama, the weights are **closed**. Muse Wonder costs $4/$20 per million tokens through the Meta Model API; Wonder Full is limited to Muse Code subscribers. They were trained at Meta's gigawatt-scale Prometheus data center in Ohio. — [AI Frontier Post](https://aifrontierpost.com/articles/meta-muse-wonder-frontier-models-launch); [BitsMinds](https://www.bitsminds.com/news/meta-muse-wonder-frontier-model-launch); [AI Weekly](https://aiweekly.co/alerts/meta-releases-muse-wonder-its-first-frontier-class-ai-model)
- The Artificial Analysis scores have shifted. At launch it scored Wonder Full 56 and Wonder 52 (Opus 5.5 was 58) [AI Weekly](https://aiweekly.co/alerts/meta-releases-muse-wonder-its-first-frontier-class-ai-model); the current page shows Wonder Full 50 and Wonder 44 [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models). The drop probably reflects an index version change (the index is now v5.x), but I couldn't confirm that.
- Context: Muse Spark, a lightweight model, opened the series in April 2026. — [BitsMinds](https://www.bitsminds.com/news/meta-muse-wonder-frontier-model-launch)

**xAI (now operating as "SpaceX Super Intelligence", SpaceXSI)**
- **Grok 4.7, Sep 21, 2026 (primary):** a "new, larger base model", trained with a longer RL run weighted toward multi-hour tasks, at $2/$6 per million tokens. Company-reported scores: CursorBench 4.0 46.3%, DeepSWE v1.1 71.0%, Terminal-Bench 4.0 37.6%, HealthBench Professional 56.7%. On LatchBio's biosafety benchmark it scored 62.4%, and it let through 3.3% of risky dual-use prompts on HackerBench v0.3. — [x.ai: Introducing Grok 4.7](https://x.ai/news/grok-4-7)
- Independent: Artificial Analysis puts Grok 4.7 (xhigh) at 35, far below the leaders. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- The x.ai timeline lists Grok 4.5 (Jul 2026), 4.6 (Aug 12, 2026) and 4.7 (Sep 2026); there is no Grok 5 entry. Other posts: "Biosecurity at the frontier" (Sep 1, 2026), the "SpaceX Super Intelligence Partner Network" (Oct 22, 2026), "xAI joins SpaceX" (Feb 2, 2026), "New Compute Partnership with Anthropic" (May 6, 2026) and the $20B Series E (Jan 6, 2026). — [x.ai/news](https://x.ai/news)
- **Grok 5 is NOT released.** The only official statement is "Grok 5 is currently in training" (Jan 6, 2026 Series E post). Musk has put Grok 4.8 and 4.9 ahead of it. — [qcode.cc, Nov 5](https://qcode.cc/en/grok-5-release-date); [izzedo](https://www.izzedo.chat/blog/grok-5)
  - Grokipedia says Musk said on Nov 10, 2026 that it could come in "two or three months". — [Grokipedia](https://grokipedia.com/page/Grok_5)
  - An "All Things Elon" article claiming "xAI Releases Grok 5" (URL dated 2026-10-28) is contradicted by xAI's own news page, which has no such post. Treat it as unreliable. — [allthings-elon](https://www.allthings-elon.com/articles/xai-grok-5-release-reasoning-speed-2026-10-28) vs [x.ai/news](https://x.ai/news)

**DeepSeek**
- Context: the V4 preview (V4-Pro, 1.6T/49B active; V4-Flash, 284B/13B active; MIT license; 1M context) launched Apr 24, 2026, and V4-Pro reached general availability Aug 13, 2026. — [chatsmith](https://chatsmith.io/en/blogs/ai-guide/deepseek-models-overview-00381); [Presenc AI](https://presenc.ai/research/deepseek-model-lineage-and-roadmap-2026)
- **V4.1-Flash, Sep 10, 2026:** a 552B-parameter multimodal MoE with open weights and a new "Causal Encoder-Decoder" architecture. It activates 8B parameters per token during prefill and 16B during generation. The **V4.1-Flash-1017** update (Oct 17) improved agent performance and added standalone web search and fetch APIs; the DeepInfer inference framework followed on Oct 20. — [scriptbyai timeline](https://www.scriptbyai.com/deepseek-timeline-release-dates); [Presenc AI](https://presenc.ai/research/deepseek-model-lineage-and-roadmap-2026)
- R2 has never shipped. V4.1-Pro has been announced but not dated. — [layer3labs](https://www.layer3labs.io/guides/deepseek-r2-explained); [Presenc AI](https://presenc.ai/research/deepseek-model-lineage-and-roadmap-2026)
- Independent: Artificial Analysis gives V4.1 Flash 1017 a score of 32 and V4 Pro 0813 a score of 23. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- I couldn't fetch DeepSeek's own news page (404 at the guessed URL), so these dates rest on secondary trackers that say they cite DeepSeek's API changelog.

**Zhipu / Z.ai (GLM)**
- GLM-5.3 (Aug 14, 2026; 753B/40B active, 1M context, custom license) and GLM-5.3-Flash (MIT license, Aug 26). — [geotoolbox](https://geotoolbox.ai/blog/chinese-ai-models-compared); [ArtificialWatch](https://artificialwatch.com/next/glm)
- One tracker lists **GLM-5.4 as live since Nov 23, 2026**, but the same page also says "GLM-5.5 just dropped" that day, so it contradicts itself. — [ArtificialWatch](https://artificialwatch.com/next/glm). Unverified.
- Independent: Artificial Analysis gives GLM-5.3 a score of 32. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)

**Other Chinese and other labs (brief)**
- Other Chinese models on the board: Tencent Hy4 (35, the #2 open model), StepFun Step 5 (40), Xiaomi MiMo-V2.6-Pro (30, MIT license), MiniMax-M3.1-Flash (29), Baidu ERNIE 5.5 Flash Preview (31). ByteDance's Doubao Seed Code is listed without a score. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- ERNIE 5.5 Flash Base has open weights but is not licensed for the EU, UK or South Korea, and Doubao stays closed. — [geotoolbox](https://geotoolbox.ai/blog/chinese-ai-models-compared)
- Mistral: Mistral Large 4 (26) and Mistral Medium 3.5 are the current entries. — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- NVIDIA: Nemotron 3 Ultra 550B-A55B and the Nemotron 3.5 family (Super VL, Lightning, Bolt) are open models. They score low on the frontier index (12–14). — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)
- Microsoft: only Phi-4-family models appear; I found no new Microsoft frontier model in this period.
- Thinking Machines: Inkling 2 Small/Mini are listed (31 and 20). — [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)

### Inferences
- The frontier is a three-way race among Anthropic, OpenAI and Google. Google's Gemini 4 Neon and Carbon are within 3–5 index points of the leader at roughly a quarter of the cost per task, but they spend far more tokens per question.
- The gap between the US frontier and the best Chinese open model (Kimi K3.1 Pro, 47, against 65) looks wider on this index than it did in early 2025, the "DeepSeek moment". The Chinese models compete mainly on price and open weights.
- Meta has moved away from open weights at the frontier, so leadership in open weights now sits mostly with Chinese labs.
- xAI has fallen behind on independent indices despite heavy compute and the Colossus 2 build.

### Gaps
- LMArena (arena.ai) text-leaderboard leader and Elo: the fetch was blocked (403).
- Epoch Capabilities Index current leader: epoch.ai didn't load.
- Exact days of the Gemini 4 launches, and Google's own benchmark tables: blog.google didn't load.
- ByteDance Seed's latest flagship and its scores: none found.
- Microsoft MAI frontier models: none found.

## 2. Google DeepMind science and math headlines (Sep–Dec 2026), noted only

### Takeaway
DeepMind's science output this autumn centres on agentic science tooling built on Antigravity, on biology models (AlphaGenome 2, CellGemma), and on formal verification (AlphaProof Code, quantum-algorithm discovery with formal proofs). Other researchers cover the math and physics in depth.

### Cited Findings
All items are from the DeepMind news index, with month-level dates only — [Google DeepMind News](https://deepmind.google/discover/blog/):
- **CellGemma** (Dec 2026, listed as a Dec item on Dec 1): predicts cell responses to help accelerate cancer research.
- **Scientific data curation and citation verification with Google Antigravity** (Dec 2026).
- **Mass Spec Skills for Antigravity** (Nov 2026): identifying molecules from their mass spectra.
- **Finding faster quantum algorithms with agents and formal verification** (Nov 2026).
- **Opening the datasets behind our AI weather models** (Nov 2026, WeatherNext).
- **AlphaGenome 2** (Nov 2026): "Deciphering how cells read DNA to better understand disease".
- **AlphaProof Code** (Nov 2026): "a breakthrough in verifying complex software at depth".
- **Agentic cheminformatics with Google Antigravity** (Nov 2026).
- **Antimicrobial peptide search with Antigravity** (Oct 2026).
- **Mapping the world's forest types** (Oct 2026).
- Gemini Robotics 2.5 (Nov 2026) and Genie 4 (Oct/Nov 2026) are model releases rather than science papers.
- AlphaEvolve and WeatherNext remain featured science products on the site. I saw no new fusion or "AI co-scientist" posts on the first page of the index.

### Inferences
- DeepMind is presenting Antigravity, its agentic dev platform, as the delivery vehicle for science agents (chemistry, mass spec, peptides, data curation). This looks like a shift from one-off Alpha* systems toward general agents plus domain "skills".

### Gaps
- I didn't read these posts' contents (out of scope), and there is no day-level dating.
- No fusion or weather-model capability announcement surfaced for this window.

## 3. Industry: compute, chips, funding, regulation, safety and evaluation reports

### Takeaway
NVIDIA's results (Nov 17) show the compute boom still accelerating: $115.8B in quarterly revenue, Vera Rubin shipping. NVIDIA also had an abrupt CEO change. Capital markets show some strain from rising rates. Regulation is in flux: the EU has delayed its AI Act high-risk rules to Dec 2027 / Aug 2028; the US still has no federal AI statute and an executive-order-driven preemption fight. METR's Nov 20 update says capabilities relevant to AI R&D are improving fast (time horizons doubling about every 3.6 months) and getting harder to measure.

### Cited Findings

**Chips and compute**
- **NVIDIA Q3 FY2027 (primary, Nov 17, 2026):** revenue $115.8B (up 103% year on year), Data Center $107.6B (up 110%), and "Vera Rubin NVL72 ... has shipped". — [NVIDIA IR press release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027)
- Secondary reports on the same release:
  - Q4 guidance is $130B ±3% (including an extra week), assuming no China data-center compute revenue, even though $2.4B of Hopper shipments went to China in Q3.
  - Supply commitments rose to $390B, up from $279B.
  - Rubin made nearly $20B in its first quarter of production shipments and runs at CoreWeave, Google Cloud, Azure, OCI and Nebius.
  - — [Unite.AI](https://www.unite.ai/nvidia-posts-103-revenue-growth-as-vera-rubin-shipments-begin); [futureaiwire](https://futureaiwire.com/nvidia-q3-results-2026); [The Science 360](https://thescience360.com/nvidia-data-center-revenue-vera-rubin-q3-fy2027)
- **Leadership change (secondary, several outlets agree):** Jensen Huang resigned as CEO on Nov 12, 2026, and CFO Colette Kress is interim CEO. NVIDIA gave no reason. — [HexaLab](https://hexalab.app/en/blog/nvidia-q3-fy2027-results-115-billion-vera-rubin); [Unite.AI](https://www.unite.ai/nvidia-posts-103-revenue-growth-as-vera-rubin-shipments-begin). This is a major claim; it should be confirmed in NVIDIA's own 8-K or Reuters before it's repeated.
- Market strain: Reuters (Oct 15, 2026) reported that a market selloff and rising rates are forcing AI infrastructure companies to delay fundraising or pay more for capital. — [Reuters via Investing.com](https://www.investing.com/news/economy-news/analysismarket-selloff-rising-rates-test-ai-data-centre-deal-boom-4951734)
- Export-control enforcement: on Nov 25, 2026 Reuters reported that firms linked to Alice Huang listed $270M of AI servers in China, according to central-bank records. — [Reuters on Facebook](https://www.facebook.com/Reuters/posts/the-central-bank-documents-reviewed-by-reuters-identify-up-to-764-ai-servers-and/1747446497246075)
- Meta trained Muse Wonder at its gigawatt-scale Prometheus data center in Ohio. — [BitsMinds](https://www.bitsminds.com/news/meta-muse-wonder-frontier-model-launch)
- Zhipu reportedly completed a roughly 1 GW data center built entirely on Chinese chips (mid-2026). — [Turiloop](https://turiloop.com/blog/glm-5-5-what-we-know). Low-quality source; unverified.

**Funding and valuations (non-Anthropic/OpenAI)**
- Cognition AI raised $2B at a $48B valuation (Reuters, Sep 8, 2026), led by a16z and Accel. Its run-rate revenue went from $492M to nearly $900M since May. — [Reuters via Investing.com](https://www.investing.com/news/economy-news/cognition-ai-raises-2-billion-at-48-billion-valuation-4892546)
- Context: xAI raised a $20B Series E on Jan 6, 2026 and "joined SpaceX" on Feb 2, 2026. — [x.ai/news](https://x.ai/news)

**Regulation**
- **EU:** the Digital Omnibus on AI (Regulation (EU) 2026/1744) was adopted Jul 8, published Jul 24 and in force from Jul 27, 2026. Stand-alone high-risk (Annex III) obligations move from Aug 2, 2026 to Dec 2, 2027; high-risk AI in regulated products (Annex I) moves to Aug 2, 2028. The prohibitions and the general-purpose AI obligations (in force since Aug 2, 2025) were not delayed. — [Spezia](https://spezia.ai/blog/ai-laws-in-force-2026); [The Modern Blog](https://www.themodernblog.com/ai-regulation-news-july-2026)
  - One tracker says "more dates land on December 2, 2026". — [Web3FuturePro](https://web3futurepro.com/ai-regulation-2026-eu-us-china-korea-compared). Not detailed or verified.
- **US:** as of Nov 2026 there is no federal AI statute. Executive Order 14365 (Dec 2025) created a DOJ litigation task force to challenge state AI laws, but an executive order can't preempt state law by itself. California and Texas (TRAIGA) laws took effect Jan 1, 2026, and Colorado's AI Act was replaced in May 2026, with most duties now starting Jan 1, 2027. — [Spezia](https://spezia.ai/blog/ai-laws-in-force-2026); [Presenc AI tracker](https://presenc.ai/research/ai-policy-regulation-tracker-2026); [Web3FuturePro](https://web3futurepro.com/ai-regulation-2026-eu-us-china-korea-compared)
- **China:** no specific new AI regulation surfaced in my searches for Sep–Nov 2026 (see Gaps).

**Safety and evaluation reports**
- **METR, "AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure" (Nov 20, 2026; evaluated up to Opus 5.5 and GPT-6 Astra):**
  - On the combined TH1.1 + TH2 suite, 50% time horizons are **doubling roughly every 3.6 months**.
  - Frontier models reach up to about **27 hours** of time horizon on the verifiable subset of TH2. Models had already saturated the TH1.1 suite (tasks up to 30 hours) within a year of March 2025.
  - On Al Zimmermann optimization contests, the strongest models place at the **96th–98th percentile** of humans, but about 4 humans per contest still beat them. On the Budget NanoGPT speedrun, the best agent got a 15.7% speedup in 48 hours, while a top human got 41%.
  - Models show **worse judgment than human experts** on hard-to-verify tasks.
  - METR's own capability index shows **no strong acceleration** of the overall public frontier, though there are uncertain developer-specific trend changes.
  - METR is "increasingly concerned that our easy-to-run, containerized evals could overestimate real-world capabilities, due to similar RL environments becoming common in training."
  - It notes GPT-6 Astra scored 98% on FrontierMath Tier 4.
  - — [METR Q4 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
- **Other METR outputs this period:**
  - Nov 30: a pilot RCT measuring researcher uplift on a fixed task.
  - Nov 24: "Interpreting a recent acceleration in pretraining loss". OpenAI's published pretraining-loss data shows log-perplexity falling several times faster since early 2026 than in 2022–2025.
  - Nov 16: "Measuring alignment eval tells". Recent models are increasingly able to tell alignment evals from capability evals.
  - Oct 22: red-teaming OpenAI's internal agent monitoring.
  - Oct 14: a proposal on informing the public about loss-of-control risks.
  - Aug 26: an investigation of agent behavior in the OpenAI/Hugging Face hacking incident.
  - — [METR home](https://metr.org/)
- **International AI Safety Report:** the 2026 edition (2nd annual, chaired by Yoshua Bengio, more than 100 experts, backed by 30+ countries and organizations) was published in **February 2026**, ahead of the India AI Impact Summit. Key Updates were published Oct and Nov 2025. — [International AI Safety Report](https://internationalaisafetyreport.org); [About page](https://internationalaisafetyreport.org/about); [arXiv 2602.21012](https://arxiv.org/pdf/2602.21012). I found no Sep–Nov 2026 Key Update (see Gaps).
- xAI published "Biosecurity at the frontier" (Sep 1, 2026), and Google published "Developing Gemini 4 Argon responsibly and safely" (Oct 2026). — [x.ai/news](https://x.ai/news); [DeepMind News](https://deepmind.google/discover/blog/)

### Inferences
- The compute buildout hasn't slowed (NVIDIA quarterly revenue doubled year on year), but financing is getting more expensive, and NVIDIA's leadership change adds uncertainty.
- Regulation has softened in timing (EU delay, US preemption push) but hasn't been repealed.

### Gaps
- No Sep–Nov 2026 International AI Safety Report Key Update found; the site lists only the Feb 2026 report.
- China AI regulation in this window: nothing found.
- Major non-Anthropic/OpenAI funding rounds in Oct–Nov 2026 (Mistral, Thinking Machines, SSI, xAI/SpaceXSI): not found in this pass.
- A low-quality source claimed "Anthropic has gone public at a valuation of about $1.5 trillion" ([briefs.co](https://www.briefs.co/news/ai-fueled-private-funding-reroutes-data-center-building-in-e)). It is out of scope and unverified; don't use it without checking.
- Huang's resignation should be confirmed in a primary source.

## 4. Disputes and reality checks (hype vs. measured progress)

### Takeaway
Benchmarks are saturating (ARC-AGI-1/2, and ARC-AGI-3 with a custom harness), and evaluators warn that training on RL environments that look like the evals inflates scores. Vendor charts pick favourable comparisons, and token-hungry reasoning makes headline scores misleading without cost. Rumoured releases (Grok 5) keep getting reported as fact.

### Cited Findings
- METR warns that contamination by similar RL environments may make containerized evals overestimate real-world capability. Tasks that are costlier to turn into RL environments are measurably harder for models: a 2.9x higher "lifecycle cost" goes with a 2.9x lower time horizon. — [METR, Nov 20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
- METR also finds models increasingly able to tell when they're being evaluated for alignment (Nov 16). — [METR](https://metr.org/)
- Harness dependence: Gemini 4 Carbon gets 63.9–65.1% on ARC-AGI-3 with the standard harness but 96.9–99.1% with Google's provider adapter. — [ARC Prize](https://arcprize.org/results/google-gemini-4-carbon)
- Token cost: Gemini 4 Carbon reportedly uses about 59k tokens per HLE question, against 5.2k for GPT-6 Astra. — [TrueIQ](https://trueiq.si/guides/arc-agi-vs-humanitys-last-exam)
- Cherry-picking: Alibaba's Qwen4-Max chart leaves out the top models (Fable 5.2, Gemini 4 Carbon), and Alibaba "has published no system card". — [geotoolbox](https://geotoolbox.ai/blog/qwen-4); [DataStudios](https://www.datastudios.org/post/qwen4-max-vs-kimi-k3-1-pro-comparison)
- Index disagreement: Vals ranks Qwen4-Max above Kimi K3.1 Pro, while Artificial Analysis ranks Kimi above Qwen. — [A2Agent](https://a2agent.me/blog/qwen4-max-vs-kimi-k3-1-pro)
- Misinformation: an "xAI releases Grok 5" article contradicts xAI's official news page. — [allthings-elon](https://www.allthings-elon.com/articles/xai-grok-5-release-reasoning-speed-2026-10-28) vs [x.ai/news](https://x.ai/news)
- Human comparison: models beat most skilled humans on verifiable optimization but not the top experts (Budget NanoGPT: 15.7% for the agent against 41% for a human). — [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)

### Inferences
- "Benchmark solved" claims (ARC-AGI) say more about benchmark design and scaffolding than about general ability. Evaluators are moving to costlier, judgment-heavy and human-baselined tasks, where models still lag.

### Gaps
- No specific benchmark contamination scandal (for example a leaked test set) was found for Sep–Nov 2026.
