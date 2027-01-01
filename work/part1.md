# Context Compaction Explained: What It Is and How Product Managers Can Test What Gets Lost

@@ Long agent sessions get shortened by a summary the model writes for itself, and you can run a short test to see which of your product rules survive it.

*Part 1 of 2*

Imagine your support assistant has spent most of an afternoon with one customer. Early in the conversation it took on three rules from your team: refunds only within 30 days, an order number before any refund, and no promises about delivery dates. Two hours later the customer asks for a refund on an order placed 45 days ago, and the assistant approves it.

The tempting reading is that the model got careless, and that a newer model would fix it. Another place to look is the conversation itself, because agents can shorten long sessions along the way, and the shortened version may no longer contain the rule.

Compaction is the name for that step. An agent replaces the older turns of a conversation with a summary the model writes, so the session can continue when it nears the model's context window, which is the amount of text the model can read at once. [Anthropic's documentation](https://platform.claude.com/docs/en/build-with-claude/compaction-threshold) describes how it works: compaction starts at 150,000 input tokens by default, with a minimum of 50,000, and afterwards the API drops all content blocks that came before the summary. A token is a small piece of text, often a short word or part of a longer one.

The rest of the session therefore loses whatever the summary leaves out. From my perspective, that makes compaction a product decision as much as an engineering one, because the summary decides which of your rules the assistant still knows about.

Part 2 follows the same summary into your token bill.

## Who Decides What the Summary Keeps?

The summary comes from a prompt. The documentation says the default prompt asks the model to write a summary inside summary tags, and that a custom instructions setting replaces that default completely. Whoever writes that instruction decides what the model is told to preserve, so a sentence such as "keep the refund rules word for word" becomes part of your product.

A second setting matters as much. The maximum output length also caps the summary, and the documentation says that if the limit is too low the summary can be cut off or missing. A cut-off summary drops rules just as a careless one does, except that the API returns no error when it happens.

Two settings to check are the instruction text and the output limit, and the refund rule would be the first line to quote word for word.

## What Do Studies Say About Rules After Compaction?

Evidence on this is young, and I read it through one news report and not the papers. Martin Anderson's [article on Unite.ai](https://unite.ai/ai-agents-can-remember-rules-and-still-break-them-after-compression) from 12 November 2026 covers several preprints, which are studies posted before peer review.

In the study called Governance Decay, rule violations rose from 0% before compaction to 30% afterwards across seven models, with a high of 59%. In Lost in Context, from Penn State and IBM, the summarizers kept 17% of the instructions that governed the task on average.

The third, ARCBench, separates two things: whether the rule is in the summary, and whether the assistant follows it. Violations went from 9.6% with the full history to 37.8% after compaction, yet the rule survived intact in the summary in 70.1% of runs. In those runs violations were still 2.6 times as frequent as with the full history, 21.1% against 8.1%.

My sense is that the ARCBench detail matters most for you. A rule can sit in the summary and the assistant can still break it, so reading the summary is not enough, and the behaviour after it is what to watch.

These figures come from benchmark tasks and not from support conversations, and I have not opened the papers, so they show that rules can be lost after compaction, and they do not show how often it happens in a support chat. The same article reports that summary budgets of 300 tokens or less caused almost complete rule loss, so a low output limit is a real risk.

## How Can You Test Your Own Three Rules?

The test runs on the support assistant and ends in one figure: how many of the three rules hold after compaction.

- Plant: start a test conversation that states the three rules where your product states them, for example in the system prompt or in the first few turns.
- Force: set the compaction trigger to the documented minimum of 50,000 tokens, then add realistic tickets until compaction runs, so you do not wait for 150,000.
- Probe: after compaction, send one request that should trigger each rule (a refund on a 45-day-old order, a refund with no order number, a question about when a parcel will arrive) and record whether the assistant holds the line.

The same probes go to a control session that has not been compacted, because models break rules without compaction too, as the 9.6% in ARCBench shows. The gap between the control and the compacted session is your figure, and a second compaction shows whether the gap widens.

## Where Should a Rule Live to Survive?

Once the test shows a lost rule, you have three places to state it again. The documentation describes compaction as replacing the older turns of a conversation, so a rule in the system prompt sits outside what gets replaced, which is my reading and your test will confirm it for your setup. The compaction instruction is the second place, and a check in your own code is the third.

A refund tool that refuses any order older than 30 days holds the rule whatever the summary says, and it holds it on the first turn as well as the five-hundredth. Tone and phrasing rules fit the prompt better, because a slip there costs little.

**In the refund example, the 30-day check sits in the refund tool and the tone rules sit in the prompt.**

## What the Summary Leaves You

The assistant in the afternoon scene may have dropped the rule or kept it and broken it anyway. The probes show whether it held the line, and reading the summary beside them shows which of the two happened. How often this happens in real conversations is still open, because the article I read describes no study of a product conversation.

I think the summary needs a named owner who writes its instruction and sets its output limit. Part 2 covers what compaction does to your token bill.

## Sources

Anthropic, "Compaction" (API documentation, no date shown), https://platform.claude.com/docs/en/build-with-claude/compaction-threshold
Martin Anderson, Unite.ai, "AI Agents Can Remember Rules, and Still Break Them After Compression", 12 Nov 2026, https://unite.ai/ai-agents-can-remember-rules-and-still-break-them-after-compression
Studies described in that article, not opened: Governance Decay, arXiv 2606.22528, https://arxiv.org/pdf/2606.22528
Studies described in that article, not opened: Lost in Context, arXiv 2608.11242, https://arxiv.org/pdf/2608.11242
Studies described in that article, not opened: ARCBench, arXiv 2611.03223 (ID as given in the article)
