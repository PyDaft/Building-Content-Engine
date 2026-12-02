# Usage meter changes at AI providers and dev tools, 1 Sep to 2 Dec 2026

Labels: VERIFIED = page opened and read; SECONDARY = tracker/press/forum relaying; UNCONFIRMED = not opened or not found. Note: WebFetch returns a model summary of each page, so "VERIFIED" means the page was opened, not read raw. Blocked/not opened: GitHub blog changelog (client_error), TechRepublic Plus-5-hour-limit article (client_error), dev.to Antigravity article (permission timeout), Antigravity GitHub issue 1890, OpenAI pricing page, MacDailyNews (all per instructions or errors; not retried).

## 1. Which vendors changed the unit/multiplier/window/cache/inclusion rule in the window, and did list prices stay flat?

### Takeaway
Genuine "what counts" changes in the window: Cohere Rerank (per search to per token, with Rerank 5), LangSmith (LCU $1.50 to LSU $1.00 unit), Greptile (seat+included credits to prepaid pooled credits), Antigravity CLI custom-agent 4x multiplier (reverted), ChatGPT+Codex shared token-measured allowance (December), Apple Siri AI daily limits (newly added, with iCloud+ multipliers). Mixed or weak: Cursor, Warp. Not unit changes: Gemini 4 price doubling, Sol promo ending. Claude Code weekly limit and GitHub Copilot changes were outside the window or are limit-size changes.

### Cited Findings

Cohere Rerank (GENUINE unit change; list price NOT flat, not comparable)
- Date: Rerank 5 launched 2026-10-21; change observed 23 Oct 2026. Old: per 1,000 searches (Rerank 4 Fast $2.00/1K searches; Pro $2.50/1K). New: per 1M tokens (Rerank 5 Fast $0.02/1M; Pro $0.05/1M). Vault hourly $5.00 to $4.00. Tracker says the units are not directly comparable. — [UsagePricing](https://www.usagepricing.com/blueprint/activity/cohere-2026-10-23-rerank-5-per-token-pricing) (SECONDARY; tracker, cites Cohere pricing page snapshots)
- Cohere's own pricing page, as fetched on 2 Dec, still described Rerank per search ("one query with up to 100 documents", docs over 500 tokens chunked) and showed no per-token Rerank price; so the primary page I got conflicts with/lags the tracker. — [Cohere pricing](https://cohere.com/pricing) (VERIFIED for the per-search text; the per-token claim is UNCONFIRMED at primary)

LangSmith / LangChain (GENUINE unit change; list prices roughly flat in dollars)
- LCU ($1.50, introduced 21 Jul 2026) retired for single LSU ($1.00) as of 5 Oct 2026. Runtime 0.045 LCU to 0.0675 LSU per vCPU-hr (same $0.0675). Fleet allowances fell $7.50 to $7.00 (Developer) and $37.50 to $37.00 (Plus). Seats unchanged ($0 / $39). Extra traces 0.005 LSU ($5 per 1,000). — [UsagePricing](https://www.usagepricing.com/blueprint/activity/langsmith-2026-10-05-lcu-retired-single-lsu) (SECONDARY). Also lists a 21 Jul reprice page (before window): [usagepricing](https://www.usagepricing.com/blueprint/activity/langsmith-2026-07-21-lcu-lsu-reprice) (search result only, not opened).

Greptile (GENUINE metering/inclusion change; credit price flat at $1)
- Observed 23 Oct 2026 (captures 14 and 23 Oct). Old: $30 per seat per month with 50 credits per seat, per-dev only. New: prepaid credits shared org-wide, no seat fee, none included, reviews pause at zero unless auto-recharge. Credit price $1 unchanged; review cost Base 1 / Plus 3 / Apex 10 unchanged. 24 Nov: startup offer limited to 20 or fewer employees. — [UsagePricing](https://www.usagepricing.com/blueprint/activity/greptile-2026-10-23-pro-seat-fee-dropped) (SECONDARY). Greptile's own v4 pricing post exists ([Greptile v4](https://www.greptile.com/blog/greptile-v4), search result, not opened, date unknown). A critical site calls the pricing "predatory" ([greptile-fail mirror](https://hn.jakechampion.name/reader/https://greptile-fail.vercel.app/), not opened; opinion).

Google Antigravity CLI (GENUINE multiplier change; REVERTED)
- 27 Nov: user report that `agy --agent` custom agents burn Gemini quota about 4x the default (1.810% vs 0.469% weekly quota for near-identical API-equivalent cost; $0.30 vs $1.20 per 1% of weekly limit; 5-hour limit same ratio). 28 Nov: an Antigravity engineer called it "intentional, not a regression" and closed the issue. 30 Nov: team said it was reverted; re-test on agy 1.5.20 shows parity at $1.20 per 1%. — [Google AI Developers Forum thread](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231) (VERIFIED forum; revert relayed from GitHub thread, which I did not open)
- MindPattern: change introduced in 1.5.17 (4.00x vs 1.5.16), revert 30 Nov 06:00 UTC, reason given "to combat abuse", no client update needed, followed a 633-point HN thread (causation unconfirmed). Statements are from a maintainer, not a formal Google announcement. — [MindPattern](https://mindpattern.ai/s/google-reverted-antigravity-cli-s-4x-quota-rate-for-custom-agents-on-30-nov-three-days-after-a-m) (SECONDARY)
- Other coverage seen only in search results: [DEV Community 1](https://dev.to/alanwest/google-antigravity-quota-running-out-custom-agents-were-billed-4x-per-token-3hdd) (blocked), [yoDEV](https://www.yodev.dev/t/los-agentes-personalizados-de-antigravity-cli-gastan-mas-cuota-lo-medimos-tras-la-reversion-de-google-yodev-tested/5999), [Antigravity-Manager issue 4160](https://github.com/lbjlaq/Antigravity-Manager/issues/4160) (UNCONFIRMED, not opened). Plan prices flat (no price change reported).

Google Gemini 4 Carbon / Argon (PRICE RISE / introductory pricing ending; NOT a unit change)
- Standard tier per 1M tokens: input $2.00 to $4.00, output $10 to $20, cached $0.10 to $0.20 on 1 Dec 2026. Batch/Flex $1/$5 to $2/$10; Priority $3.60/$18 to $7.20/$36. Google's pricing page shows both rates with dates; Carbon guide calls $2/$10 "introductory". Visible on page by 19 Nov. Unit (per token) unchanged. — [ofox.ai](https://ofox.ai/blog/gemini-4-carbon-argon-december-price-change/) (SECONDARY; cites [Google pricing](https://aistudio.google.com/docs/pricing), which I did not open). Other headlines: [braindetox.kr](https://braindetox.kr/en/posts/gemini_4_carbon_general_availability.html), [ibtimes.sg](https://www.ibtimes.sg/A000Ojt) (not opened).

Apple iOS 27.3 Siri AI (NEWLY ADDED limits, with paid multipliers; a new meter, not a changed one)
- 9 Sep 2026: Apple fine print says it "will implement usage limits" on Siri AI/Apple Intelligence, time-out then available again, "increased access ... for a fee"; does not specify daily; iCloud+ not named in the statement. — [MacRumors 9 Sep](https://www.macrumors.com/2026/09/09/apple-siri-ai-usage-limits/) (VERIFIED)
- 16 Nov 2026 (iOS/iPadOS/macOS 27.3 betas): free daily per-device allowance for server-side Siri AI; no rollover; resets ~local midnight; counts: multi-step requests with personal context, image generation/editing, Shortcuts using AFM Cloud/Cloud Pro, third-party apps on PCC models; basic commands exempt. iCloud+ multipliers: 50GB none; 200GB $2.99 up to 2x; 2TB $9.99 up to 5x; 6TB $29.99 up to 10x; 12TB $59.99 up to 20x; shared family pool; existing prices unchanged. Beta, may change. — [MacRumors 16 Nov](https://macrumors.com/2026/11/16/apple-icloud-paid-siri-ai-upgrade) (VERIFIED)
- 9to5Mac 18 Nov: gives no number; "advanced" requests count; criteria list is an unofficial leaker list, not Apple-documented; UK and some countries do not get increased iCloud+ access. — [9to5Mac](https://9to5mac.com/2026/11/18/ios-27-3-adds-siri-ai-usage-limits-heres-what-counts-toward-your-limit/) (VERIFIED, but leaker content SECONDARY)
- Not opened: [Macworld on hitting the limit](https://www.macworld.com/article/3291137/its-shockingly-easily-to-hit-siri-ais-daily-usage-limit.html) (UNCONFIRMED). Not final release; ship date not stated.

OpenAI ChatGPT / Codex
- Starting December 2026 ChatGPT and Codex share one usage allowance for Plus, Pro and Business (Instant chats exempt), measured in tokens by model and task complexity; numeric limits and resets not published. Old unit not stated by the article. — [TechRepublic](https://www.techrepublic.com/article/news-chatgpt-codex-shared-usage-limits/) (VERIFIED page, SECONDARY outlet). Genuine change in what counts if the old basis was messages/tasks (unconfirmed).
- 29 Oct 2026: OpenAI planned to cut included usage for existing Pro 200 (headline says 50%; $200 price same); after backlash it cancelled the Pro 200 cut and doubled Work and Codex limits for Pro 100/200/500 and Business Premium. Source of quote: Tibo on X, relayed. — [BleepingComputer](https://bleepingcomputer.com/news/artificial-intelligence/openai-doubles-chatgpt-pro-usage-limits-after-backlash-over-planned-50-percent-cut) (VERIFIED page; SECONDARY for the quote). REVERSED after backlash.
- Earlier OpenAI limits episode (5-hour Codex limit restored for Plus): [TechRepublic](https://www.techrepublic.com/article/news-openai-five-hour-codex-limit-chatgpt-plus/) and [Notebookcheck](https://www.notebookcheck.net/OpenAI-abruptly-restores-harsh-5-hour-Codex-and-Work-limits-for-ChatGPT-Plus.1378377.0.html) — UNCONFIRMED (not opened; dates unknown, may fall before window).
- Codex rate card (help.openai.com): units are credits per 1M input/cached/output tokens for Work and Codex; fixed credits per message for Chat; GPT-5.6 Sol is 100/10/500 credits per 1M; Codex does not charge for cache writes; "GPT-5.6 Sol's promotional pricing is available at least through Nov 21, 2026", applies only to credit-paid usage, included plan limits unchanged; Fast mode at Standard rate through 31 Dec 2026; GPT-6.2 Astra/Sol Ultrafast promo 3x to 6x from 1 Mar 2027. — [OpenAI Codex rate card](https://help.openai.com/en/articles/20001106) (VERIFIED). Sol promo end = PROMO ENDING, not a unit change; whether it actually ended on/after 21 Nov: UNCONFIRMED (page says "at least").

Anthropic / Claude Code
- Weekly limits: 13 May to 13 Sep 2026 promo gave 50% higher weekly limits (5-hour unchanged); from 14 Sep 2026 weekly limits are permanently 25% higher than pre-promo for Pro, Max, Ultra, Team, seat-based Enterprise. Page says nothing on cache or window resets. — [Claude support article](https://support.claude.com/en/articles/15910845-claude-code-may-july-2026-weekly) (VERIFIED). A limit-size change (promo step-down), not a unit change.
- Prompt cache expiry: the reported 1h to 5m TTL regression is dated Feb to Apr 2026 (outside window): [The Register 13 Apr 2026](https://www.theregister.com/2026/04/13/claude_code_cache_confusion/) (search result only, not opened, SECONDARY). I found no cache-rule change in 1 Sep to 2 Dec. UNCONFIRMED for in-window.
- Other Anthropic subscription-limit coverage in results ([Notebookcheck 25% increase "17% catch"](https://www.notebookcheck.net/Anthropic-announces-a-25-increase-to-Claude-Code-limits-but-there-s-a-17-catch.1382735.0.html), [BleepingComputer 17% cut](https://www.bleepingcomputer.com/news/artificial-intelligence/anthropic-is-cutting-claude-codes-current-weekly-limits-by-17-percent/)) not opened; likely the Sep 14 step-down (UNCONFIRMED).

GitHub Copilot (OUTSIDE WINDOW)
- Moved from premium requests to GitHub AI Credits (1 credit = $0.01; Pro $10 with 1,500 credits, Pro+ $39 with 7,000, Max $100 with 20,000), usage-based billing reported as starting 1 June 2026. — [GitHub Docs](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals) (VERIFIED, docs give no date); date from [Neowin headline](https://www.neowin.net/amp/its-official-github-copilot-transitions-to-usage-based-billing-on-june-1/) (search result only, UNCONFIRMED). Changelog post of 27 Apr 2026 failed to load. No in-window Copilot meter change found.

Cursor (WEAK / unclear; no official unit change found in window)
- Forum users report included usage is now billed by request cost in dollars, not tokens; one staff-like reply (10 Sep, "mohitjain", role not stated) says included usage is billed by request cost, with Grok 4.6 Fast at 2x per-token rate. Users estimate ~11M tokens per 1% before vs ~7M after (user calculation, unconfirmed attribution to Auto routing). — [Cursor forum](https://forum.cursor.com/t/usage-hits-100-with-fewer-tokens-gpt-claude-vanish-dashboard-hides-cost/171202.md) (VERIFIED page; claims SECONDARY/user)
- A measurement thread estimates 4.4M to 5.6M tokens per 1% on Pro (disputed, mix-dependent); notes Cursor removed dollar values from the Usage page for self-serve on 31 Jul 2026 (before window) and that dollar pools (Cursor Models vs Other Models) price cache read/write differently. — [Cursor forum](https://forum.cursor.com/t/measuring-a-quota-through-a-gauge-that-only-shows-tenths-of-a-percent/170206) (VERIFIED page; user data)
- Cursor's help page /help/models-and-usage/usage-limits redirected (302) to docs.grok.com; I did not follow it (server-supplied, unverified). Cursor's own "increased agent usage" and "teams pricing june 2026" blog posts appear in search, not opened ([increased agent usage](https://cursor.com/blog/increased-agent-usage), [teams pricing June 2026](https://cursor.com/blog/teams-pricing-june-2026)). No Cursor-published "tokens per 1%" figure found: UNCONFIRMED.

Warp (MINOR; credits value change not confirmed)
- 5 to 12 Oct 2026 pricing page diff: Max included usage restated as $200 (was 18,000 credits valued at $240); volume discounts on reloads removed; "Reload credits" relabeled "Additional/Add-on agent usage". Pulse logged no list-price rise (Build $18, Business $45, Max $180 on 2 Dec capture). So the metering unit shifted from credits toward dollars, and Max's included value fell from $240 to $200 on a nominal basis. — [pricingsaas](https://pricingsaas.com/companies/warp/diffs/2026W42) (SECONDARY)
- Warp's earlier credits rename (Oct 2025, "requests" to "credits", "no product change") is outside window: [Warp blog](https://www.warp.dev/blog/credits-transparency) (VERIFIED, 2025).

### Inferences
- Classification. Genuine unit/counting changes: Cohere (search to token), LangSmith (unit redefined, dollar-flat), Greptile (inclusion and pooling), Antigravity 4x (multiplier, reverted), OpenAI shared token allowance (December, details pending), Warp (credits to dollar framing, weak). Newly added limits: Apple Siri AI. Price rises: Gemini 4 intro rates ending. Promo ending: Sol promo, Claude 50% weekly promo ending (stepping to 25%). Limit-size changes only: Claude weekly limits, OpenAI Pro limits.
- List price flat while meter changed: Antigravity (plans), Greptile (credit $1), LangSmith (seats, ~dollar-equivalent), Apple (iCloud+ prices flat; limits new), OpenAI Pro 200 ($200). Not flat or not comparable: Cohere, Gemini.

### Gaps
- No primary Cohere page showing per-token Rerank 5 prices; no Cursor-official tokens-per-1% figure; no in-window Claude cache TTL change; Copilot change predates window; LangSmith/Greptile/Warp rest on usagepricing/pricingsaas trackers only; Gemini primary pricing page not opened; Sol promo end after 21 Nov unconfirmed; OpenAI's pre-December unit not stated.

## 2. Was any change reversed after backlash?

### Takeaway
Yes: Antigravity CLI 4x custom-agent rate reverted 30 Nov within three days (stated reason: abuse, per maintainer), and OpenAI cancelled a planned Pro 200 cut on 29 Oct and doubled other Pro limits.

### Cited Findings
- Antigravity: see forum and MindPattern above. Revert is not a formal announcement; may return (unknown).
- OpenAI Pro 200: [BleepingComputer](https://bleepingcomputer.com/news/artificial-intelligence/openai-doubles-chatgpt-pro-usage-limits-after-backlash-over-planned-50-percent-cut). Earlier Plus 5-hour limit episode UNCONFIRMED.
- Apple: limits are beta; MacRumors says Apple may adjust ([MacRumors](https://macrumors.com/2026/11/16/apple-icloud-paid-siri-ai-upgrade)); no reversal found.

### Inferences
- Both reversals were limit/multiplier changes, not list price changes.

### Gaps
- Whether HN backlash caused the Antigravity revert is unproven; the OpenAI "earlier limits" reversal date not verified.
