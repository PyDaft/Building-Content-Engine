# What Does Context Compaction Change on Your AI Bill, and Which Numbers Should You Track?

@@ Compaction shrinks later prompts, adds one summary call and can reset your cache. Five measurements show whether your compaction setting is saving money or only moving the cost.

*Part 2 of 2*

Imagine your finance partner asks why one assistant session cost more than all the others that week. The question is fair, and the answer sits in how a conversation is billed.

One community member measured 66 real coding-agent sessions and [posted on the LangChain forum](https://forum.langchain.com/t/the-token-cost-of-long-agent-runs-compounds-harder-than-i-expected-i-measured-66-real-sessions/4240) in July 2026. The longest session ran 1,270 turns and cost about $1,278, which was more than all the other sessions combined. Each turn sends the whole history again, so the same conversation costs more per step as it grows: at the author's price of $3 per million input tokens, step 1 cost about $0.006 and step 200 about $0.60, a hundredfold rise.

Compaction is the lever that shortens that history, and Part 1 looked at what the summary can drop. Forrester's June 2026 post, [Your AI Bill Is A Context Problem](https://www.forrester.com/blogs/your-ai-bill-is-a-context-problem/), argues that cost controls aimed at price per token miss the larger issue, which the authors call context debt. I think compaction is where a product manager meets that argument first, because the same setting changes both your bill and your assistant's behaviour.

## Where Does Compaction Touch Your Bill?

Compaction changes the bill in three places, and they pull in different directions. Later turns send a short summary in place of the old turns, which lowers the input tokens on the turns that follow. The summary itself is written by the model, so it carries input and output tokens of its own. The third place is the cache.

Prompt caching lets the provider keep the processed start of your prompt, so a repeat request with the same start reads it at a lower price. In [Anthropic's caching documentation](https://platform.claude.com/en/docs/build-with-claude/prompt-caching), a cache read costs 0.1 times the base input price by default, and a five-minute cache write costs 1.25 times. The same page says a change at one level of the prompt, which follows the order tools, system prompt, messages, invalidates that level and the levels after it. Compaction rewrites the messages level, so my reading is that the first request afterwards pays a cache write on the new, shorter start instead of a cheap read. The compaction page itself says compaction can invalidate a cached system prompt.

OpenRouter measured a related case in December 2026. It replayed one synthetic 40-step coding session of about 260,000 tokens under several settings. The stable-prefix setup cost $0.084 per session, compaction cost $0.068 including the summary calls, and the final prompt shrank from 260,000 to 63,000 tokens. The largest number in the test belonged to a prompt whose start changed each step, a timestamp in the prefix, which cost $0.658, or 7.8 times the stable setup.

I think the numbers suggest cache behaviour may matter more than compaction itself: compaction saved about 19% in that session, while a timestamp that broke the cache cost 7.8 times the stable setup. The limits are plain: one synthetic session, one model, pricing dated 22 October 2026, and a vendor's own blog.

## Where Should You Set the Trigger?

In Anthropic's compaction documentation, the default trigger is 150,000 input tokens and the minimum is 50,000. The AWS Well-Architected lens for agentic AI gives a second reference point, a target of 60 to 80% of the model's window with an alarm above 80%, and it describes summaries as a way to keep history from multiplying the token cost of each call.

An earlier trigger sends fewer tokens per turn and runs more summaries, and each summary is another chance to lose a rule, as Part 1 showed. OpenRouter adds a caution on repeats: when it re-summarized earlier summaries on one session, the assistant answered 1 of 4 questions correctly. Part 1's test applies to each trigger you consider.

Your usage report gives the cost of summaries at a given trigger, and Part 1's test gives how often a rule breaks. Your team adds the step of putting a price on a broken rule.

## Which Five Numbers Show the Setting Works?

The FinOps Foundation, a nonprofit, lists unit costs such as cost per successful outcome and notes that failed and discarded runs still cost money. Datadog, which sells observability tools, recommends tracking input token counts per turn over a session. The first number below comes from Datadog and the fourth from the FinOps Foundation's cost per successful outcome. The compaction documentation gives the second, and the third and fifth are my additions:

- Input tokens per turn: plot them across one session, where compaction should show as a drop at the trigger.
- Summary call cost: the compaction documentation says top-level token counts leave out the summary step, so the bill needs all the iterations in the usage report added up.
- Cache reads and writes: compare the share of cheap cached reads before and after compaction.
- Cost per resolved ticket: divide total spend, summaries included, by tickets closed without a broken rule.
- Rule-hold rate: how many of your three rules the assistant still follows after compaction, set beside the control session from Part 1.

**A session that ends in a broken refund rule costs more than its token bill shows, which is why the fourth number divides spend by tickets closed without one.**

## Who Owns the Setting When Costs Conflict?

Three roles touch these numbers: the engineers who set the trigger, finance who sees the bill, and you, who answer for whether the refund rule held. BCG's June 2026 article on managing token costs recommends giving each AI workflow an owner, a P&L line and an outcome, and a compaction setting fits that advice, because it moves the P&L line through the bill and the outcome through whether rules hold.

The trade-off may not resolve cleanly. Suppose a trigger cut the bill by about a fifth, as it did in OpenRouter's test, and let one rule slip. Refunds could then exceed the saving, and comparing the cost test with the rule-hold test for the same setting would show which case you are in.

I am of the view that compaction works best when the person who owns the rules and the person who owns the bill read the same one-page result. The cost evidence here is one forum post about 66 coding sessions and one synthetic session from OpenRouter, so the numbers from your own assistant will be the first from your setup.

## Sources

Reelwiselab, LangChain forum, "The token cost of long agent runs compounds harder than I expected, I measured 66 real sessions", 26 Jul 2026, https://forum.langchain.com/t/the-token-cost-of-long-agent-runs-compounds-harder-than-i-expected-i-measured-66-real-sessions/4240
Frederic Giron, Sam Higgins, Ashutosh Sharma and Greg Zorella, Forrester, "Your AI Bill Is A Context Problem", 10 Jun 2026, https://www.forrester.com/blogs/your-ai-bill-is-a-context-problem/
Anthropic, "Prompt caching" (API documentation, no date shown), https://platform.claude.com/en/docs/build-with-claude/prompt-caching
Anthropic, "Compaction" (API documentation, no date shown), https://platform.claude.com/docs/en/build-with-claude/compaction-threshold
OpenRouter, "How to Reduce Token Usage in AI Agents (Measured)", 1 Dec 2026 (vendor blog), https://openrouter.ai/blog/tutorials/reduce-token-usage-ai-agents/
AWS, Well-Architected Framework agentic AI lens, AGENTCOST03-BP02 (no date shown), https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentcost03-bp02.md
FinOps Foundation, "Managing AI Token Costs from Direct Model Provider APIs" (no original date shown), https://www.finops.org/wg/token-economics-saas/
Natasha Silva, Datadog, "Making agentic token costs visible in production", 10 Jul 2026 (vendor blog), https://datadoghq.com/blog/making-agentic-token-costs-visible-in-production/
Djon Kleine and co-authors, BCG, "Return on AI: How CFOs and CIOs Can Manage the Token Meter", Jun 2026, https://www.bcg.com/publications/2026/managing-ai-token-costs
