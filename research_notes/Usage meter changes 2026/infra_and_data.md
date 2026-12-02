# Usage meter changes at infrastructure, data, observability and search vendors (1 Sep - 2 Dec 2026)

Labels: VERIFIED = primary page opened (via WebFetch, which summarises pages; not a raw scrape). SECONDARY = tracker/press. UNCONFIRMED = not found or only inferred.
Coverage note: roughly 22 tool calls. Not reached or only searched: Databricks, MongoDB, Elastic, Algolia, Tavily, Stripe, Twilio/Segment, Mixpanel, Amplitude, Sentry, Exa (Exa/Brave changes found were pre-window). One dev.to tracker page was blocked by a permission timeout (https://dev.to/robbobobbo/we-tracked-202-developer-tool-pricing-changes-in-2026-heres-whats-really-happening-to-free-tiers); not used.

## Cloudflare: AI Search billing, Workers AI startup credits, pay-per-crawl

### Takeaway
AI Search (formerly AutoRAG) billing start now reads 1 Dec 2026 on Cloudflare's pricing page, with new meters for ingestion tokens, storage, semantic queries and full-text queries. Cloudflare's own changelog page still says 1 Nov, so the postponement is VERIFIED only by the pricing page and SECONDARY for the move itself. No Workers AI startup-credit ending found. Pay-per-crawl changed in configuration, not in metering.

### Cited Findings
- VERIFIED: Pricing page states billing start 1 Dec 2026. Meters: ingestion in tokens (cl100k_base) on indexed chunks, image processing/OCR as extra tokens, storage GB-months, semantic/vector/hybrid queries, full-text queries, instances beyond 5,000. Free monthly allowance: 5M ingestion tokens, 10 GB-month storage, 1,000 semantic queries, 1,000 full-text queries, 5,000 instances on Workers Paid (100 on Free). Rates: $0.75/M ingestion tokens, +$0.50/M image tokens, $2.00/GB-month, $0.75 per 1,000 semantic queries, $0.10 per 1,000 full-text queries, $0.10/instance/month over 5,000. Embedding and reranking calls by AI Search are included; generation, query rewriting, summaries and external providers billed elsewhere. — [Cloudflare AI Search limits & pricing](https://developers.cloudflare.com/ai-search/platform/limits-pricing)
- VERIFIED but conflicting: GA changelog dated 2026-10-01 says usage-based billing begins 1 Nov 2026, with same four meters; no mention of delay. Likely stale versus the pricing page. — [Changelog 2026-10-01](https://developers.cloudflare.com/changelog/post/2026-10-01-ai-search-generally-available/)
- SECONDARY: Billing moved from 1 Nov to 1 Dec 2026; pricing and included usage unchanged; default sync interval changed from 6 h to 24 h (range 15 min to 24 h); reason not stated. — [OpenTools](https://opentools.ai/news/cloudflare-ai-search-billing-december-default-sync-24-hours). Original 1 Nov / $0.75 per M tokens announcement (SECONDARY, search snippet only): [PPC Land](https://ppc.land/cloudflare-ai-search-starts-billing-november-1-at-0-75-per-million-tokens/)
- VERIFIED: Oct 2, 2026 changelog: Web Search API runs via AI Gateway, billed to AI Gateway credits at each provider's list API price. Oct 19: DeepSeek V4.1 Flash needs Workers Paid or prepaid AI Gateway credits. (Page 2 of AI changelog only.) — [Cloudflare AI changelog p2](https://developers.cloudflare.com/changelog/product-group/ai/2)
- VERIFIED: Pay-per-crawl changelog 16 Jun 2026 (pre-window): URI-pattern exclusions and dynamic pricing via `crawler-price` header or Worker; page does not describe metering. — [changelog](https://developers.cloudflare.com/changelog/post/2026-06-16-pay-per-crawl-advanced-configuration/index.md)
- SECONDARY (headline only, not opened): TechCrunch 1 Jul 2026 on a Cloudflare policy pushing AI firms to pay publishers — [TechCrunch](https://techcrunch.com/2026/07/01/cloudflares-new-policy-pushes-ai-companies-to-pay-for-publishers-content/)
- Startup program post (opened) is dated 11 Apr 2025, credits valid up to one year; no Workers AI-specific end date. — [Cloudflare blog](https://blog.cloudflare.com/expanding-cloudflares-startup-program)

### Inferences
- AI Search is a clear example of a meter that agents consume: queries are priced per 1,000 and ingestion per token; the free 1,000 semantic queries/month is small for agent loops.

### Gaps
- Workers AI startup credits ending: UNCONFIRMED, no source found.
- Cloudflare-published statement of the 1 Nov to 1 Dec postponement (blog/changelog entry) not located.
- Any pay-per-crawl metering change inside the window: not found.

## Vendor changes in the window (date, old meter, new meter, price change, source)

### Takeaway
Dated in-window changes found: Pinecone egress metering (1 Sep), Supabase log ingestion metering (28 Sep) and logs ingest/query (25 Sep), Datadog LLM-span retention add-on rises (about 27 Sep), Vercel Tracing Spans beta and Speed Insights add-on (week of 21-27 Sep), Neon AI Gateway on Free plan (about 2-9 Nov), Cloudflare AI Search (1 Dec). Several are metering new unit types that agent/AI workloads hit.

### Cited Findings
- Pinecone, 1 Sep 2026, VERIFIED: egress metering began. Reads returning record data (query, fetch, list, search) are metered. Allowance per month: 1 GB Starter, 10 GB Builder, 100 GB Standard/Enterprise. Overage billed on Standard/Enterprise at pricing-page rate; Starter/Builder reads are blocked at the cap. Old meter: not stated on page (unconfirmed). Price: new charge (overage rate not given in the summary). Same day: $250 bulk-import credit ended for new subscriptions. 13 Oct: cross-region restore transfer fee. 4 Nov: embedding token allowance doubled to 10M (Starter) and 20M (Builder) through 31 Dec, back to normal 1 Jan 2027. — [Pinecone 2026 release notes](https://docs.pinecone.io/release-notes/2026.md)
- Supabase, 25 Sep 2026, VERIFIED: logs now metered by ingest and query (data scanned); soft launch, limits not enforced until after a grace period "through early 2027"; no figures or price on the page; >90% of projects within limits. — [Supabase changelog](https://supabase.com/changelog/logs-usage-based-pricing)
- Supabase, 28 Sep 2026, SECONDARY: log ingestion metered at $0.50/GB after 20 GB on Pro and Team. Also 21 Sep OAuth 2.1 server on all plans; 31 Aug Enterprise dropped BYO Cloud. — [PricingSaaS](https://pricingsaas.com/companies/supabase/diffs/2026W43)
- Supabase, 1 Oct 2026, SECONDARY: OrioleDB beta opened to paid plans, no extra fee. — [usagepricing.com](https://www.usagepricing.com/blueprint/activity/supabase-2026-10-01-orioledb-public-beta-paid-plans)
- Datadog, about 27 Sep 2026, SECONDARY: LLM Observability (renamed Agent Observability earlier in 2026) retention add-ons per 10K LLM spans per month: 30-day $1.50 to $6.50, 60-day $3 to $8, 90-day $4 to $9. Tool, workflow, agent, embedding and retrieval spans not metered. Price change: yes. — [PricingSaaS W40](https://pricingsaas.com/news/week/2026W40); history context [PricingSaaS Datadog](https://pricingsaas.com/companies/datadog.llm-observability/diffs/2026Q2) (that page's dates internally inconsistent, flagged). Datadog primary pricing page not opened.
- Vercel, week of 21-27 Sep 2026, SECONDARY: Tracing Spans beta (1M span units included Hobby, $0.50/M on Pro); Speed Insights free base 10K events per team per 30 days, Plus add-on $10/project/month + $0.65 per 10K events. — [PricingSaaS W40](https://pricingsaas.com/news/week/2026W40)
- Vercel, VERIFIED (undated, page last_updated 2026-08-11): legacy Monitoring deprecated, customers auto-moved to $1.20 per 1M events; events = each request. — [Vercel docs](https://vercel.com/docs/monitoring/limits-and-pricing)
- Neon, 2-9 Nov 2026, SECONDARY: AI Gateway (LLM access) opened to Free plan via $5 minimum prepaid credits; no usage price given; Agent Plan listed "Contact". — [PricingSaaS Neon](https://pricingsaas.com/companies/neon/diffs/2026W46)
- Snowflake, 5-9 Nov 2026, SECONDARY: pricing-page bullets now mention AI agents and AI search; no price change recorded. — [PricingSaaS Snowflake](https://pricingsaas.com/companies/snowflake/diffs/2026W46)
- Brave Search API: free tier removed Feb 2026 (pre-window); now $5/1,000 requests, $5 monthly credit with attribution. — [Implicator, 8 Jun 2026](https://www.implicator.ai/brave-drops-free-search-api-tier-puts-all-developers-on-metered-billing/). Exa pricing update also pre-window (Feb/Mar 2026; [PricingSaaS](https://pricingsaas.com/companies/exa/diffs/2026W10), not opened).

### Inferences
- Pinecone's egress meter is the best match to "egress to agents": any read returning records now draws down a GB allowance, and free tiers are hard-capped.
- Trackers show more packaging changes than price changes; vendors are adding span/log/credit meters rather than raising list prices (PricingSaaS counts 125 packaging vs 56 price changes in W40, SECONDARY).

### Gaps
- Not found/not researched: Databricks, MongoDB, Elastic, Algolia, Tavily, Stripe, Twilio/Segment, Mixpanel, Amplitude, Sentry in-window changes.
- Snowflake credit consumption table (searched, not opened) may hold dated AI meter changes.
- Datadog/Vercel/Neon primary changelog pages not opened; tracker dates are capture dates, not vendor announcement dates.

## Redefinitions of "active user", "seat", "event", "query", "task" to include agents

### Takeaway
No vendor in the infra/data set was found explicitly redefining a user/seat/event to include agents. The closest concrete evidence is outside the set: Atlassian adds agent-related meters, and Datadog meters LLM spans only.

### Cited Findings
- VERIFIED: Atlassian post (1 Sep 2026, modified 30 Nov) says allowance limits and billing take effect 3 Dec 2026; meters: Rovo credits (Rovo Chat, Jira Coding Agent, Teamwork Graph queries), automation steps (each trigger/condition/action/branch), and AI agent resolutions (counted when an agent completes a request without human escalation). The page does not say agents count as users or seats; it says seat count alone cannot capture value as AI use grows. — [Atlassian](https://www.atlassian.com/blog/company-news/expanded-usage-based-pricing)
- SECONDARY (search snippets only, not opened): Salesforce Flex Credits and a Forkast piece on a November meter for agent calls — [Forkast](https://forkast.news/the-meter-arrives-in-november-salesforce-will-charge-for-every-call-your-agents-make-and-the-price-is-tba/). Microsoft Azure SRE Agent active-flow billing update — [Microsoft Tech Community](https://techcommunity.microsoft.com/blog/appsonazureblog/an-update-to-the-active-flow-billing-model-for-azure-sre-agent/4507866).
- VERIFIED via tracker summary: Datadog's new rates apply only to LLM spans; agent, tool, workflow spans unmetered (SECONDARY source, above).

### Inferences
- Pattern is new agent-specific meters (spans, resolutions, credits, egress GB) rather than widening "user" or "seat".

### Gaps
- No explicit vendor quote redefining "active user", "seat", "event", "query" or "task" to include agents found. Salesforce/Microsoft items need primary-page verification.
