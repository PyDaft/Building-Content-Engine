# 2027-01-01 context-compaction: review notes

@@ Two parts drafted from approved proposal 1, with your added angle on token consumption and FinOps. Nothing has been published to Medium.

## What was approved and how it was read

- Approved line: "1 (approved 1 Jan in chat: add more on what it leads to; context compaction should be linked to token consumption and FinOps, and the challenges that arise)".
- View argued: compaction is a product decision with a price tag. What the summary keeps decides the behaviour you ship, and when it runs decides the bill.
- Parts: the material needed about 2,200 words, so it is two parts. Part 1 covers what compaction is, what the summary drops and a test. Part 2 covers token consumption, the cache, the trigger, five FinOps numbers and who owns the setting. The proposal said one part, so this differs by design.
- Titles: Part 1 uses the approved headline unchanged. Part 2 follows the Operational Question flavour at 15 words.

## Word counts

- Part 1: 1,108 words (PASS, range 850 to 1,250).
- Part 2: 1,093 words (PASS).
- Cut for length: nothing. The test for reading the summary's own text, the Salle, Tirmazi and AutoCompact figures and the Elastic and BCG figures were left out for scope or because they could not be read.

## Lint results (final, after two passes)

- lint_flow: 0 FIX, 0 WARN on both parts.
- lint_voice: 0 FAIL, 0 WARN on both parts.
- lint_slop: 0 FIX, 0 WARN on both parts.
- First-pass hits that were fixed: "you need to" (tone), a bare imperative opener, an "-ing" opener flag on "Anything the summary...", "community measurement" (noun stack), "Taken together", and the absolutes "every content block", "every refund rule", "never been compacted", "every turn", "every level", "every call", "every iteration" and "always resolve". Each was rewritten to state its condition or the source's wording. No WARN line was kept on purpose.
- Lint files were not edited.

## Diagnostic Audit and slop sweep

- Rush to a claim: the first draft of Part 2's close said "The cheapest session is the one that resolves the ticket without a broken rule", a slogan and an absolute. It now states what the fourth number measures.
- Fake reveal: "adds a detail I did not expect" in Part 1 now says what the detail is.
- Mind-reading and filler: a roadmap sentence in each opening and two bridge sentences ("Back to the afternoon...", "deserves a slower look") were cut.
- Unsourced frequency: "long sessions are often shortened" became "agents can shorten long sessions".
- Overclaim: "none of the studies I have read measured product conversations" contradicted "I have not opened the papers", so it now says the article described no such study.
- Borrowed certainty: "a fifth" was tied to OpenRouter's test, and the 19% was tied to one synthetic session.

## Lint Scorecard (abhi-voice-editor, five benchmarks)

- Tone, warmth, stillness: PASS. Opens on an "Imagine" scene in both parts, no "If you have ever", no lecturing.
- Direct, active voice and framing: PASS. Absolutes carry their condition or source.
- Idea progression and self-contained clarity: PASS. Compaction, token, prompt caching, preprint and the cache levels are defined where they first appear.
- Rhythm and cognitive load: PASS. One bullet list per part (3 and 5 bullets), no fragment chains.
- Mechanics and formatting: PASS. No em dashes, takeaways vary (italic question, bold sentence, none), no "Takeaway:" labels.
- Voice-sample check: the opening and one body paragraph of each part were read against sample A (CLI vs MCP v3) and the 25 November opening. The cadence and connectives are close; Part 2's cost section is the more list-like and was kept at two ideas per sentence.

## Reviewer read (fresh agent, briefed only with the reviewer prompt)

Part 1, 15 findings: 12 applied as written or with small changes, 2 applied and left as slots for you, 1 applied without its suggested example.
- Applied: the "studies I have read" contradiction, dropped-or-broken wording, "some cases" cut to "a high of 59%", "treat them as a direction" replaced, the ARCBench reveal named, the bold line made checkable, the "Back to" bridge and the roadmap sentence cut, the italic question replaced by the two settings to check, the closing tightened, "often" removed, the "nothing in the response" claim narrowed to the documented "no error".
- Slot for you: the article gives no percentage for "almost complete rule loss" at 300 tokens or less and does not say which study reported it. Check it against the Unite.ai article.
- Slot for you: which model or condition reached the 59% in Governance Decay.
- Not applied: the example "for instance the person who owns the refund policy" as the summary's owner, because it was the reviewer's suggestion and not your view.
- Not applied: listing the Part 2 numbers in the Part 1 close, which you may want for a teaser.

Part 2, 15 findings: 13 applied, 2 applied with a note.
- Applied: the bold slogan replaced by a checkable claim, the role sentence reworded, the Anthropic source named in the sentence, the sources of the five numbers separated, the OpenRouter limits, the fifth-of-the-bill claim tied to the test, the refund-cost question replaced by a plain statement, two roadmap sentences cut, "which follows" fixed, the BCG sentence narrowed, the soft close replaced by the evidence base, the view wording varied, "The results show the shape" cut.
- Note: the reviewer asked for the OpenRouter model name. The page reads through a reading agent as "openai/gpt-6-luna" with prices dated 22 October 2026. The article gives the date and "one model". Add the name if you want it.
- Note: "Rule-hold rate" is now defined as how many of your three rules the assistant still follows after compaction, set beside the control session.

## Claims to verify (source, what to check)

- Compaction documentation (platform.claude.com, no date): default trigger 150,000 input tokens, minimum 50,000, all blocks before the compaction block dropped, custom instructions replace the default prompt, a low max output can cut off the summary with no error. Read verbatim.
- Same page, read only through a model-made summary: top-level token counts leave out the summary step, and compaction can invalidate a cached system prompt. Part 2's second bullet and the cache paragraph rely on these two lines. Check the live page.
- Unite.ai, Martin Anderson, 12 Nov 2026: every study figure in Part 1 (0% to 30%, 59%, 17%, 9.6%, 37.8%, 70.1%, 2.6 times, 21.1% against 8.1%, 300 tokens). The papers were not opened. ARCBench's ID (2611.03223) comes from the article and was not confirmed.
- Prompt caching documentation: 0.1 times for a read by default (lower for some models, not mentioned in the article), 1.25 times for a five-minute write, the invalidation order tools, system, messages.
- OpenRouter blog, 1 Dec 2026 (vendor): $0.084 stable prefix, $0.068 compaction including summary calls, $0.658 changing prefix (7.8 times), 260,000 to 63,000 tokens, 1 of 4 after re-summarizing, one synthetic 40-step session. My assumption: the "stable-prefix" setup is the fair no-compaction baseline. The 19% is my arithmetic (0.084 to 0.068).
- LangChain forum post, 26 Jul 2026 (community member, coding agents): 66 sessions, longest 1,270 turns at about $1,278, and step 1 about $0.006 against step 200 about $0.60 at $3 per million input tokens (the author's calculation). "Hundredfold" is my arithmetic.
- Forrester, 10 Jun 2026: "context debt" and the argument that cost controls aim at the wrong problem. Four authors are credited in Sources.
- AWS Well-Architected agentic AI lens: 60 to 80% window target and an alarm above 80%. No date shown.
- FinOps Foundation (nonprofit): "cost per successful outcome" and failed runs still cost money. The page date was only in a model summary.
- Datadog (vendor), 10 Jul 2026 from page metadata: track input tokens per turn.
- BCG: the page shows two dates (metadata 26 Jun 2026 against an on-page header of 1 Jul). Sources say "Jun 2026". Authors were read from a summary.
- Not used: arXiv 2610.31778 (Salle et al.), 2608.01326 (Tirmazi et al.) and 2610.02163 (AutoCompact). The fetch was refused, so the proposal's figures for them were left out. A search listed 2610.31778 under the title "Benchmarks Are Surprisingly Compaction-Friendly", which reads differently from the proposal's rule-loss framing, so check it before citing.

## Your views to confirm (first-person lines)

- Part 1: "From my perspective, that makes compaction a product decision as much as an engineering one".
- Part 1: "My sense is that the ARCBench detail matters most for you."
- Part 1: "I think the summary needs a named owner who writes its instruction and sets its output limit."
- Part 1: "which is my reading and your test will confirm it for your setup" (a rule in the system prompt sits outside the replaced turns).
- Part 2: "I think compaction is where a product manager meets that argument first".
- Part 2: "my reading is that the first request afterwards pays a cache write" (an inference from the invalidation rule).
- Part 2: "I think the numbers suggest cache behaviour may matter more than compaction itself".
- Part 2: "I am of the view that compaction works best when the person who owns the rules and the person who owns the bill read the same one-page result."
- Part 2: the third and fifth numbers are "my additions".
- [ABHI] slots: none used. No personal experience was invented.

## Images

- Medium images page: https://claude.ai/artifact/GowvvBwS85s67qmTpdYrpz, entries "2027-01-01-context-compaction-part-1" and "2027-01-01-context-compaction-part-2".
- Image 1, 2027-01-01-context-compaction-1.png: "A summary decides which of your three rules survive." Caption sits after the opening section of Part 1.
- Image 2, 2027-01-01-context-compaction-2.png: "A four-step test shows which rules survive compaction." After the test section of Part 1.
- Image 3, 2027-01-01-context-compaction-3.png: "Compaction touches your bill in three places." After the OpenRouter reading in Part 2.
- Image 4, 2027-01-01-context-compaction-4.png: "Five numbers show whether a setting pays off." After the five-numbers list in Part 2.
- Style: sketch diagrams, flavours brackets, sketch square, tilted card and stacked, no person named in any label. The same PNGs were sent in chat.

## Formatting verification

- verify_doc.py on both tabs: fonts Outfit only, colours Charcoal, Muted and Ocean Blue (links only), sizes 28, 20, 15, 11, 10 and 9, A4 with 20 mm margins.
- The only flags were the empty trailing paragraph (known) and the centred alignment of the four image captions, which is intended.
- Brand and voice conflicts: none found. Bullets use weight 600 for the lead label, not the bold flag.

## Publishing kit

- Part 1 title: Context Compaction Explained: What It Is and How Product Managers Can Test What Gets Lost.
- Part 1 subtitle: Long agent sessions get shortened by a summary the model writes for itself, and you can run a short test to see which of your product rules survive it.
- Part 1 alternative titles: "Check Which of Your Rules an AI Agent Drops When It Summarizes a Long Conversation" (Checklist), and "Can Your AI Assistant Still Follow Its Refund Rule After a Long Conversation Gets Summarized?" (Operational Question).
- Part 2 title: What Does Context Compaction Change on Your AI Bill, and Which Numbers Should You Track?
- Part 2 subtitle: Compaction shrinks later prompts, adds one summary call and can reset your cache. Five measurements show whether your compaction setting is saving money or only moving the cost.
- Part 2 alternative titles: "Does Compaction Lower Your Agent's Token Bill? Five Numbers Tell You Before Finance Asks" and "Compaction Adds a Summary Call and Can Reset Your Cache: What Should Product and Finance Measure?"
- Tags: AI Agents, Product Management, FinOps, Context Engineering, Enterprise AI.
- Alt text: Image 1, three product rules flow into one box labelled what the summary keeps. Image 2, four boxes in a row: plant, force, probe, compare with a control session. Image 3, three boxes flow into one box labelled your bill per session. Image 4, five measurements flow into one box asking whether the setting is working.
- Social blurb (Part 1): When an agent summarizes a long chat, which of your rules survive? A test product managers can run before it costs refunds.
- Paste into Medium: open each tab of the draft doc, copy the tab, paste into a new Medium story, check the links, drop images 1 and 2 (Part 1) or 3 and 4 (Part 2) at the captions from the Medium images page, then set the tags. Part 2 is yours to schedule after Part 1.
- Related past post: the published-log lists "Agent Harness Explained: What It Is and How Product Managers Can Tune One" (drafted 25 Nov, not yet marked published). Link it once it is live, because Part 1 follows it in the harness series.

## Items for you

- Confirm the Unite.ai figures and the 300-token line against the papers if you want to quote them as study results.
- Decide whether to name the OpenRouter model and whether Part 1's close should tease the five numbers.
- Decide the release order. The proposal's length line said one part.
