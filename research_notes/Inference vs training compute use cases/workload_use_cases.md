# Inference use cases by workload shape (as of 2 Dec 2026)

Note on method: ~16 tool calls; figures come from fetched pages. Vendor-claimed figures are marked [VENDOR]. Pricing pages carry no "last updated" date, so prices are "as fetched 2 Dec 2026".

## 1. Per-workload bottleneck and sourced token/cost profile

### Takeaway
Prefill is compute-bound and decode is memory-bandwidth-bound, so workload shape (input:output ratio, context growth, cache reuse) sets the dominant cost. Chat is TTFT/ITL-sensitive, RAG and summarization are prefill-heavy, coding and tool-using agents are dominated by repeatedly re-read context (cache reads), ranking is prefill-only with 1-token output, and on-device is decode/memory-bound.

### Cited Findings
**Physical basis (prefill vs decode)**
- Prefill is compute-bound (arithmetic intensity about 55-100 FLOP/byte); decode is memory-bound (about 1-10 FLOP/byte) because each step reads the KV cache — [Systematic Characterization of LLM Inference on GPUs, arXiv 2512.01644 (Dec 2025)](https://arxiv.org/pdf/2512.01644)
- For Qwen2.5-7B with 128 output tokens, prefill latency overtakes decode at roughly 2K input tokens; attention dominates above about 16K-32K context; prefill latency is linear in uncached tokens (about 0.031 ms/token for Llama-3-8B on A100), so cache hits cut prefill cost directly — same source
- Larger batches raise throughput with diminishing returns while per-token decode latency grows past a critical batch size ("latency trap") — same source
- Decode dominates energy: about 1.72 J per generated token on one A100; prefill contributes little — same source

**Workload profiles (token ranges and bottlenecks)** — all from an IETF Internet-Draft, [LLM Benchmarking Profiles, draft-mondal-llm-serving-workload-profiles-00, April 2026](https://ftp.kaist.ac.kr/ietf/draft-mondal-llm-serving-workload-profiles-00.html) (a draft, informative targets only):
- Chat: input 64-16,384 (grows with turns), output 50-1,000; bottleneck is TTFT growth as context lengthens, ITL consistency, and cache eviction between turns; deployments "often target sub-500ms TTFT".
- RAG: input 528-8,448 (3-20 chunks plus query), output 64-1,024; prefill cost of retrieved context drives TTFT; near-real-time target total latency under 5 s.
- Summarization / long-document: input 1,024-32,768, output 64-1,024; prefill compute and KV memory at long input.
- Code completion: input 256-8,192, output 5-200; TTFT-critical, sub-200ms TTFT cited; reuse of shared file context.
- Agentic/tool use: input 512-16,384 growing per step, output 20-500 per step, 3-20 steps; per-step TTFT compounds (500 ms x 10 steps = about 5 s of TTFT alone).

**Coding agents**
- Agentic coding used about 1000x more tokens than code reasoning/chat per the abstract (the body gives about 3500x vs single-round reasoning and 1200x vs multi-round chat; the paper is internally inconsistent). Input tokens drive cost; cache reads are the largest cost contributor in every phase. Same-task runs vary up to 30x in total tokens. Setup: OpenHands on SWE-bench Verified, 500 instances, 4 runs, 8 models. Accuracy peaks at intermediate cost then saturates. — [How Do AI Agents Spend Your Money?, arXiv 2604.22750 (about Apr-May 2026; paper states no date)](https://arxiv.org/pdf/2604.22750)
- Agent traces average 60-157 turns per trajectory, average context 17K-32.7K tokens, only about 429 new tokens appended per turn, over 95% of tokens reused across rounds (98.7% hit rate in one example); the bottleneck becomes loading KV cache from storage (storage NICs on prefill engines saturate; about 22 GB/PFLOP cache-to-compute for DeepSeek-V3.2) — [DualPath, arXiv 2602.21548 v2, 26 Feb 2026](https://arxiv.org/pdf/2602.21548)
- Code completion is a separate profile: short outputs, sub-200ms TTFT target (IETF draft above).

**Long-context / RAG**
- See profiles above: prefill-bound, TTFT-driven. Anthropic's price table (as fetched) charges Haiku 5.5 at $0.10/$0.50 per MTok input/output for prompts up to 100K tokens and $0.50/$2.50 above 100K — i.e. a 5x long-context input surcharge on that model — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing). Other models in the table show no long-context tier.

**Recommendation / ranking**
- LinkedIn's ranking workload: 16k-32k token contexts, 1 output token (prefill-heavy); with k candidate items per member, k > 1 hurt latency little because of KV caching; 100B+ MoE ranker distilled/pruned to an SLM more than 20x smaller with no appreciable quality loss; attention-head pruning cut prefill latency by more than 28% — [Scaling Down, Serving Fast, arXiv 2502.14305 v2, 26 Oct 2025](https://arxiv.org/html/2502.14305v2)
- Meta ads ranking: sub-second serving with "O(100 ms)" bounded model latency; about 1T parameters, per-token complexity about 10 GFLOPs; embedding tables near TB scale; MFU 35%; computed user signals once per request and shared across candidates; FP8 only on tolerant layers; Instagram launch Q4 2025 gave +3% conversions and +5% CTR for targeted users — [Meta Engineering, 31 Mar 2026](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)

**On-device / edge**
- Decode is the bottleneck on phones/tablets: Apple M1 about 10 tokens/s decode; Cortex-A76/A77 CPUs 2-4 tokens/s; GPU prefill 3-4x faster than CPU but GPU decode similar to CPU; 4-bit 7B model needs about 4 GB RAM (3.8 GB CPU, 4.2 GB GPU measured); about 20 mAh per round (64-token prompt, 128 output) on CPU; decode throughput fell more than 90% under a concurrent AI workload — [Understanding LLMs in Your Pockets, arXiv 2410.03613 v5, 9 Feb 2026](https://arxiv.org/html/2410.03613v5)

**Batch/offline**: throughput-bound, latency-insensitive; see Q2 for discounts. Bottleneck is cost per token and rate limits rather than TTFT (Gemini batch blog lists bulk content processing, labeling, evals) — [Google Developers Blog, 7 Jul 2025](https://developers.googleblog.com/en/scale-your-ai-workloads-batch-mode-gemini-api/)

### Inferences
- Interactive chat and code completion are priced by latency (TTFT, ITL); RAG, summarization and ranking by prefill compute; agents by repeated-context reads, so caching discounts matter most for agents; on-device by memory bandwidth and RAM.
- Ranking is the extreme prefill shape (long input, 1 output token) so decode optimizations are irrelevant there.

### Gaps
- No single sourced dollar-per-task figure for chat or RAG found; the IETF profiles give token ranges, not cost.
- Typical on-device figures are from 2024-era devices; I did not find a Dec 2026 sourced on-device benchmark for current phone NPUs.
- Elastic cites "62% of the inference bill is repeated context" from a 2026 audit of 30 teams, via a press-release footnote it does not clearly tie to the audit; treated as unverified — [Elastic, 4 Sep 2026](https://www.elastic.co/blog/token-costs-ai-bills)

## 2. Vendor docs on real-time vs batch vs edge; batch and caching prices

### Takeaway
All three big clouds and both model labs offer 50% batch discounts with roughly 24-hour turnaround, and prompt-cache reads are priced at 5-10% of base input as of Dec 2026. Real-time tiers can cost 2x or more (OpenAI Fast), so the tier choice can swing price by up to about 4x between batch and fast.

### Cited Findings
- Anthropic (pricing page as fetched 2 Dec 2026; no page date): Batch API 50% off input and output. Cache write 1.25x base (5 min) or 2x (1 hour); cache read 0.1x for most models, 0.05x for Claude Opus 5.5 and Sonnet 5.5, 0.025x for Fable/Mythos 5.1 and 5.2. Break-even after one read (5-min) or two reads (1-hour). Examples: Sonnet 5.5 $2 in / $10 out, cache hit $0.10, batch $1 / $5; Opus 5.5 $4 / $20; Haiku 5.5 $0.10 / $0.50 — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing). Older Opus 4.5-class cache hit was 0.1x ($0.50 vs $5) on the same page.
- OpenAI (pricing page as fetched 2 Dec 2026): Batch is half of Standard for flagship models (gpt-6.2-astra $4 in / $20 out vs $8 / $40). Cached input is about 90-95% off (gpt-6.2-astra $8 to $0.40; gpt-6-astra $10 to $1.00). Flex is half of Standard (beta; "We won't be adding Flex to new models"). "Fast" (formerly Priority, renamed 30 Jul 2026) is about 2x Standard; Ultrafast is 3x through 28 Feb 2027, then 6x from 1 Mar 2027 on gpt-6.2 models. Background requests are 30% below Standard for a 2-hour window and 40% below for an 8-hour window. Regional endpoints add 10% — [OpenAI pricing](https://developers.openai.com/api/docs/pricing)
- Google Gemini API batch mode: 50% off standard, results within 24 hours, for bulk content, labeling (Reforged Labs, Gemini 2.5 Pro) and evals (Vals AI) — [Google Developers Blog, 7 Jul 2025](https://developers.googleblog.com/en/scale-your-ai-workloads-batch-mode-gemini-api/)
- AWS Bedrock: select FMs at 50% of on-demand price for batch inference, announced 21 Aug 2024 — [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2024/08/amazon-bedrock-fms-batch-inference-50-price)
- Azure OpenAI/Foundry: Global Batch and Data Zone Batch are 50% less than Global Standard, 24-hour target (may exceed), separate enqueued-token quota so online workloads are not disturbed. Guidance: Standard (pay-per-token, best effort) for low-to-medium or bursty volume; Provisioned (PTUs) for consistent high volume with lower, more consistent latency; Developer tier has no SLA — [Microsoft Learn deployment types](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/deployment-types)
- Elastic (4 Sep 2026): blended price per token down about 75% over the past year; agentic workflows commonly 5-30x a chatbot task's tokens (no external source cited) — [Elastic](https://www.elastic.co/blog/token-costs-ai-bills)

### Inferences
- Combining discounts: a batch job with a cacheable shared prefix can pay roughly 5-10% of base input (if the provider allows stacking; I did not verify stacking rules on these pages).
- Anthropic's cache reads are now 5% of input on its top two current-tier models vs 10% earlier, so long-prefix agents and RAG with fixed context benefit most.

### Gaps
- No edge-serving guidance from Google Cloud, AWS or Azure was fetched; edge choice is covered only by the on-device paper above (no vendor decision doc found).
- Google Cloud Vertex AI and Gemini context-caching current prices were not retrieved (search hits only); Dec 2026 Gemini prices unverified.
- Batch/cache stacking and cache TTL rules for OpenAI not verified.

## 3. Case studies: change of model/serving/fine-tuning because of workload profile

### Takeaway
Named cases show teams shrinking models and restructuring serving once the shape was clear: latency-bound products distilled or fine-tuned small models, and ranking teams reorganized computation around prefill and shared user context.

### Cited Findings
- LinkedIn (arXiv, v2 26 Oct 2025): distilled/pruned a 100B+ MoE ranker to an SLM over 20x smaller; distilled a reasoning model to Qwen-2.5-1.5B (5x smaller, +20.29% internal quality metric, 1% A/B); quantized Llama-3 8B (H100 FP16 TTFT 136 ms / TPOT 10.3 ms; FP8 122 ms / 9.4 ms; A100 FP16 332 ms / 18.3 ms) — [arXiv 2502.14305](https://arxiv.org/html/2502.14305v2). No cost figures given.
- Meta (31 Mar 2026): redesigned ads ranking for LLM-scale models: per-request shared user computation, selective FP8, GPU-side preprocessing, fused kernels, sharded embeddings; MFU 35% — [Meta Engineering](https://engineering.fb.com/2026/03/31/ml-applications/meta-adaptive-ranking-model-bending-the-inference-scaling-curve-to-serve-llm-scale-models-for-ads/)
- Notion on Fireworks (25 Jul 2025) [VENDOR]: fine-tuned smaller models, latency about 2 s to 350 ms; the page also says "4X faster", which does not match 2 s to 350 ms (about 5.7x); cost not given — [Fireworks customer page](https://fireworks.ai/customers/notion-ai-latency-case-study)
- Cursor on Together AI (13 Jan 2026) [VENDOR]: moved production inference for its coding models to NVIDIA Blackwell (GB200 NVL72, HGX B200) with custom kernels, NVFP4 quantization and custom parallelism for strict latency targets; no latency or cost numbers published — [Together AI](https://www.together.ai/blog/learn-how-cursor-partnered-with-together-ai-to-deliver-real-time-low-latency-inference-at-scale)
- DualPath (26 Feb 2026): changing KV-cache loading paths for agentic workloads gave up to 1.87x offline and 1.96x online throughput on DeepSeek V3.2 660B (research result, not a company deployment) — [arXiv 2602.21548](https://arxiv.org/pdf/2602.21548)

### Inferences
- Both case-study patterns (LinkedIn, Notion) trade model size for latency on a narrow task; Meta's trades compute layout for a sub-second budget.

### Gaps
- No case with a named company, date and dollar cost savings from an independent (non-vendor) source was found. Several DEV Community "case studies" surfaced in search were unattributed and excluded.
- Notion's underlying model names and cost impact were not on the page.

## 4. Where agents multiply inference calls per task

### Takeaway
Measured multipliers range from about 4x (single agent) and 15x (multi-agent) vs chat in Anthropic's own system to about 1000x for agentic coding; calls run into the tens to 150+ turns, and cost variance across identical runs is up to 30x.

### Cited Findings
- Anthropic (13 Jun 2025) [VENDOR]: agents use about 4x more tokens than chat; multi-agent systems about 15x. On BrowseComp, three factors explain 95% of performance variance and token usage alone explains 80% (the other two being tool call count and model choice) — [Anthropic Engineering](https://www.anthropic.com/engineering/multi-agent-research-system)
- Coding agents: about 1000x tokens vs code chat (3500x vs single-round reasoning, 1200x vs multi-round chat in body text); up to 30x run-to-run variance; expert difficulty weakly predicts cost (Kendall tau 0.32; 6.7% of "<15 min" tasks cost more than the average ">1 hour" task); all models underestimate their own token use; Kimi-K2 and Sonnet 4.5 used over 1.5M more tokens on average than GPT-5 — [arXiv 2604.22750](https://arxiv.org/pdf/2604.22750)
- Agent trajectories average 60/106/157 turns across three trace sets, with 17K-32.7K average context and about 429 new tokens per turn, over 95% reused — [DualPath arXiv 2602.21548](https://arxiv.org/pdf/2602.21548)
- IETF draft profile: 3-20 steps per agent task, per-step TTFT compounds — [IETF draft April 2026](https://ftp.kaist.ac.kr/ietf/draft-mondal-llm-serving-workload-profiles-00.html)
- Elastic (4 Sep 2026): "5 to 30 times the tokens of a comparable chatbot task" (unsourced assertion) — [Elastic](https://www.elastic.co/blog/token-costs-ai-bills)

### Inferences
- The multiplier comes from re-sending a growing context every step; cache hit rate (over 95%) means cost depends on the cache-read price, not the base input price.
- Because token use predicts quality (80% of BrowseComp variance) but also cost, PMs should budget per-task caps rather than per-call.

### Gaps
- Calls-per-task for non-coding tool agents (support, browsing) beyond Anthropic's token multiples were not found.
- A C# Corner article (19 Aug 2026) shows chat-vs-agent call tables (e.g. fix test: 2 vs 9 calls) but states they are illustrative; excluded as evidence — [C# Corner](https://www.c-sharpcorner.com/article/ai-coding-agents-vs-chat-assistants-measuring-real-llm-workload-differences/)
- Caveat: model names in the fetched Anthropic and OpenAI price tables (e.g. "Claude Fable 5.2", "gpt-6.2-astra") are as the fetch returned; I could not cross-check them against a second source, so confirm before quoting.
