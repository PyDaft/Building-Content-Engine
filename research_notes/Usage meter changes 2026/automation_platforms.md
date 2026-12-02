# Usage meter changes at workflow, automation and business-software platforms (window 1 Sep - 2 Dec 2026)

Labels: VERIFIED = primary page opened; SECONDARY = trade press/aggregator only; UNCONFIRMED. Note: WebFetch returns a model-summarised page, so "opened" means fetched via that tool. Zapier's help article and Make's help page were blocked (permission timeout); facts taken from other outlets and flagged.

## Zapier: what changes on 1 Dec 2026, and did plan prices change?

### Takeaway
On 1 Dec 2026 (12 pm ET) Next Gen Zaps and Zapier SDK calls stop being free and start drawing from the normal task pool. The 1-task-per-run minimum was announced 30 Oct and then withdrawn about 18 Nov. MCP calls are free until 5 Jan 2027. I found no evidence of a plan list-price change.

### Cited Findings
- Next Gen Zaps are free until 1 Dec 2026 12 pm ET, then billed in tasks: 1 task per app action/external call; rates otherwise match Classic Zaps. SECONDARY (UsagePricing summarising Zapier help article, published 30 Oct, updated 18 Nov) — [UsagePricing](https://www.usagepricing.com/blueprint/activity/zapier-2026-10-30-next-gen-zaps-task-billing)
- SDK calls from own servers/scripts: 1 task per action, fetch (proxy) call, or Trigger Inbox lease; checking for new events is free. VERIFIED for rate list (Zapier rates page opened) — [Zapier rates](https://zapier.com/pricing/rates); billing start date SECONDARY via UsagePricing above.
- Per-run minimum: October announcement said every successful Next Gen Zap run uses at least 1 task. Zapier then updated its help article (stamp 18 Nov 2026): "If no action or external call that uses tasks runs, the run uses no tasks." Filters, formatting, loops, branching cost nothing alone. SECONDARY — [UsagePricing](https://www.usagepricing.com/blueprint/activity/zapier-2026-11-19-next-gen-run-minimum-dropped). The "0 tasks" reading is UsagePricing's; the earlier UsagePricing page still shows the minimum in a 2 Nov capture (conflict, resolved in favour of the later 18 Nov item).
- MCP: each tool call normally 2 tasks; free (0) until 12 pm ET 5 Jan 2027. VERIFIED — [Zapier rates](https://zapier.com/pricing/rates). The page does not explicitly say 2 tasks resumes afterwards.
- Zapier Tables and Forms remain free in Next Gen Zaps, MCP and SDK. SECONDARY — UsagePricing first link above.
- Zapier rates page lists Next Gen Zaps and SDK as "beta", Lead Router 5 tasks (classic), AI by Zapier 1/3/5 tasks by model tier, and says Zapier will notify users before rate changes. VERIFIED — [Zapier rates](https://zapier.com/pricing/rates)
- Plan price change: none found in any opened page. UNCONFIRMED.

### Inferences
- Unit (task) is unchanged; what changes is inclusion (previously free surfaces now counted). Effective list price per task is unchanged as far as sources show.

### Gaps
- Zapier help article https://help.zapier.com/hc/en-us/articles/49965546559117 could not be opened (blocked); all details on 1 Dec billing come via UsagePricing.
- No confirmation of plan prices/task tiers on 1 Dec.

## Atlassian: Automation steps, Rovo credits, Enterprise unlimited

### Takeaway
Billing moves from per-app monthly rule-run limits to org-pooled "automation steps" from 3 Dec 2026, with the meter visible since 1 Sep. Enterprise loses unlimited automation. Overage is $0.50 per 1,000 steps. No list price change is stated.

### Cited Findings
- Billing starts 3 Dec 2026; meter counting in Atlassian Administration since 1 Sep; usage may take up to a week to populate. VERIFIED (Atlassian community post, Jira Cloud Admins) — [Atlassian Community](https://community.atlassian.com/forums/Jira-Cloud-Admins-articles/Automation-steps-start-billing-on-3-December-Your-allowance-what/ba-p/3285795)
- Old unit: per-app monthly run limits. New unit: step (trigger, condition, action, branch, loop iteration), pooled at org level across Jira, Confluence, JSM, JPD, Teamwork Collection. VERIFIED — same community post; and [Atlassian licensing/automation](https://www.atlassian.com/licensing/automation)
- Allowances (steps per user per month, paid plans; Free per subscription), Free/Standard/Premium/Enterprise: Jira 150/400/750/1,000; Confluence 50/100/250/500; JSM/Service Collection 1,250/3,000/6,500/9,500; Teamwork Collection 200/2,500/5,000/7,500; JPD 100/300/500/750. VERIFIED (community post, Atlassian-authored admin article) — link above.
- Enterprise no longer unlimited; gets pooled allowance. VERIFIED — [Atlassian licensing/automation](https://www.atlassian.com/licensing/automation)
- Overage $0.50 per 1,000 additional steps, billed in arrears; prepaid packs available; extra usage on by default; alerts at 80% and 100%. If pay-as-you-go off, flows pause when allowance exhausted and events during the pause are not replayed. VERIFIED — both links above.
- From 5 Nov 2026, runs that stop before performing any action stop counting. VERIFIED — [Atlassian licensing/automation](https://www.atlassian.com/licensing/automation)
- Rovo steps (Use Rovo, Use agent, Use Jira Coding agent) draw from a separate Rovo credits allowance, not steps. VERIFIED — same. Atlassian's 1 Sep blog says Rovo credits meter covers "Deep AI interactions" (Rovo Chat, Confluence AI Slides, Jira Coding Agent, Teamwork Graph queries); inline summaries, rewrites, Rovo Search stay free; new limits and billing effective 3 Dec 2026. VERIFIED — [Atlassian blog, 1 Sep 2026](https://www.atlassian.com/blog/company-news/expanded-usage-based-pricing)
- Planned for 3 Dec but not yet available: usage export, monthly/committed packs, per-group allocations. VERIFIED — community post.
- List price change: none stated in the opened Atlassian pages. UNCONFIRMED whether subscription prices changed separately.

### Inferences
- Per-step counting makes the same rule consume more units than a per-run count; the 5 Nov change (no-action runs not counted) partly offsets this.

### Gaps
- Rovo credit quantities per plan and price not stated in opened pages.
- TechRepublic coverage could not be fetched; partner/third-party write-ups (Seibert, Titan, Breeze) not opened.

## Other platforms

### Takeaway
Only Salesforce (4 Sep) and Microsoft (1 Nov) have dated, opened sources with a change inside the window. HubSpot, ServiceNow and Zendesk changes found were announced before the window. Make, n8n, Workato, Intercom, Slack: nothing usable.

### Cited Findings
- Salesforce, 4 Sep 2026: editions renamed/simplified with Flex Credits per edition. Core (replaces Enterprise) 500,000 credits newly included; Advanced (replaces Unlimited) 1M credits; Max (replaces Agentforce 1) 2.75M, up from 1M; Starter and Pro Suite unchanged. Price: Core $175 to $195/user/month; Advanced $395 replacing $350 Unlimited; Max unchanged $550. Price change YES. SECONDARY (CIO.com trade press; Salesforce's own news page "salesforce-simplifies-editions-2026" surfaced in search but was not opened) — [CIO](https://www.cio.com/article/4218804/salesforce-offers-more-agentforce-credits-to-drive-adoption.html)
- Microsoft, 1 Nov 2026: AI Builder capacity add-ons reach end of life; seeded AI Builder credits stop being included in future premium Power Apps/Power Automate licences; unit moves from AI Builder credits (1M per pack) to Copilot Credits, no automatic conversion, rates differ by scenario. AI Builder features use AI Builder credits first, then Copilot Credits, then are blocked. New purchases of add-ons already ended 1 Nov 2025. Price stated: none on the page. VERIFIED — [Microsoft Learn](https://learn.microsoft.com/ai-builder/endofaibcredits)
- HubSpot, effective 16 Sep 2026: default billing setting for credits changes (accounts that bought extra credits before 16 Sep default to auto-upgrade; on or after, pay-as-you-go). Account spend limit auto-set at 150% of monthly credits after buying extra credits. This is a billing default, not a unit change. VERIFIED — [HubSpot knowledge base](https://knowledge.hubspot.com/account-management/understand-hubspot-credits-and-billing)
- HubSpot per-resolution: effective 14 Apr 2026 (OUTSIDE window): Customer Agent per conversation ($1.00) to per resolved conversation ($0.50); Prospecting Agent to $1.00 per recommended lead. SECONDARY — [SaaStr, 9 Apr 2026](https://www.saastr.com/hubspot-switching-ai-pricing-from-per-use-to-per-resolution/)
- ServiceNow, as of 9 Apr 2026 (OUTSIDE window): AI bundled into Foundation/Advanced/Prime tiers; meters include seats, assets, storage, AI token pool; pricing undisclosed. SECONDARY — [TechTarget](https://www.techtarget.com/searchitoperations/news/366641692/ServiceNow-AI-pricing-change-takes-on-enterprise-ROI-struggles)
- Zendesk, announced 22 May 2026 (OUTSIDE window): per verified resolution for AI agents; effective date and price not stated. SECONDARY — [TechRadar](https://www.techradar.com/pro/zendesk-links-ai-pricing-to-verified-resolution-outcomes)

### Inferences
- The window's clearest "unit/inclusion" shifts are Atlassian (3 Dec), Zapier (1 Dec), Microsoft (1 Nov), Salesforce (4 Sep, with list price rises).

### Gaps
- Make: search surfaced help.make.com "Upcoming adjustments to plans and pricing" and the earlier credits transition (2025); page fetch was blocked and no in-window date confirmed. UNCONFIRMED.
- n8n, Workato, Intercom, Slack: no in-window dated source found/opened. Intercom only surfaced via a Sacra summary, not opened.
- Salesforce primary page not opened; Copilot Studio-specific 2026 changes not checked.
