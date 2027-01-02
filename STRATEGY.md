# Puppy Playbook: growth strategy

Owner goal: organic Google traffic as fast as possible, then monetize with AdSense and puppy-training affiliate programs. The site is run by an automated daily Claude session; this file is its long-term memory. Update it during weekly reviews, and keep it short.

## Current phase: 1. Foundation (launch to ~60 posts)

New domains get little traffic for the first 3 to 6 months. The fastest route is topical authority on low-difficulty, high-intent questions:

1. **Target low keyword difficulty first.** Prefer KD ≤ 25 with US volume ≥ 150. Question keywords ("how long can…", "when can…", "how to get a puppy to stop…") are ideal because the site has no backlinks yet.
2. **Build clusters, not scattered posts.** Fill one hub to 5 to 8 posts before spreading thin. Priority order: puppy-schedules, potty-training, crate-training, biting-chewing, basic-commands, behavior, puppy-care.
3. **One intent per page.** Merge close variants into one strong post (for example "puppy whining" plus "how to get puppies to stop crying"). Never publish two posts targeting the same intent.
4. **Interlink densely.** Each new post links to 2 to 4 related posts and its hub. After publishing, add a link to the new post from 1 to 2 older related posts.
5. **Answer first.** Quick answer in the first screen (featured snippet and AI Overview bait), then a chart or table where it fits, then steps, FAQ and sources.

## Phase 2: Expansion (~60 to 150 posts, or once impressions grow)

- Use ranking data to double down: pages ranking 8 to 20 get refreshed and expanded, and gain internal links.
- Add age-by-age pages (10-week, 12-week, 4-month and 6-month puppy schedules), which form a natural series.
- Start commercial-intent content where affiliate links fit naturally: "best crate size for a puppy", "best puppy training treats" and "puppy essentials checklist". Only once the topical base exists, and stay honest; no fake hands-on testing claims.

## Phase 3: Monetize (owner action)

- AdSense needs a custom domain the owner controls, plus roughly 30+ quality posts and some traffic. Set `adsense_client` in site.yaml when approved.
- Affiliate programs to apply to: Amazon Associates, Chewy, and training course programs. Add disclosures as needed.

## Rules that never change

- No medication or dosing advice, no diagnoses. Health-adjacent topics stay general and send readers to a vet.
- No invented anecdotes, credentials, statistics, quotes or product testing.
- Reward-based training only.
- Quality over hitting the daily quota: skip a day rather than publish a thin or unsafe post.

## Review notes
(Weekly reviews append dated notes below: what is ranking, what changed and why.)

- 2026-11-28: Launched with 3 posts (8-week schedule, crate crying at night, bladder chart). Site is on github.io, so no SE Ranking data for it yet; ranking checks start once indexed (2 to 4 weeks). Note that the SE Ranking subscription renews/expires around 2026-12-06 with ~3,800 units left: use keyword metrics sparingly (one batch call per run).

- 2026-11-29 (note, not a full review): SE Ranking API credits ran out, earlier than the ~2026-12-06 renewal expected. Until credits return, pick backlog items that already have volume/kd first; for null items, use SERP research (PAA, competing pages) and favor long-tail question/"what size/vs" phrasing. First buying guide published; 5 more buying-guide ideas queued so the 70/30 mix can be met.

- 2026-11-30 (weekly review): Site is 2 days old on ivandorian.com; SE Ranking credits still exhausted, so no ranking data and no new keyword metrics. No refresh needed yet. Kept backlog order; buying guides run until 3 of the last 10 posts qualify (now 2 of 6). Next review: check indexing/rankings once credits return. Owner action still open: add SE Ranking API credits.

- 2026-12-06 (note, not a full review): SE Ranking credits still exhausted on the expected renewal date (test call failed). Puppy-care hub opened with the feeding guide (910, kd6). Next Monday review: retry SE Ranking once; if still out, keep choosing backlog items that already have volume/kd.

- 2026-12-07 (weekly review): SE Ranking credits still exhausted after the expected renewal (1 failed call), so no ranking data again; site is 9 days old with 13 posts. No refresh needed. Kept backlog order and hub rule (fill puppy-care/potty, the 1-post hubs, next). Owner action still open: add SE Ranking API credits and verify the site in Google Search Console (google_site_verification is empty in site.yaml), which would give free ranking data.

- 2026-12-09 (note, not a full review): SE Ranking credits still exhausted (1 failed call), now 11 days of no keyword data. Buying guide published to restore the 70/30 mix (3 of last 10). Crate hub at 3 posts. Owner actions unchanged: add SE Ranking API credits, verify Search Console.

- 2026-12-11 (note, not a full review): SE Ranking credits still exhausted (1 failed call), 13 days without keyword data. Buying guide #5 (puppy harness) restores the 70/30 mix; basic-commands hub at 3 posts. Started a gear sub-cluster (harness -> collar, leash) with good affiliate fit for phase 2. Owner actions unchanged: add SE Ranking API credits, verify Search Console.

- 2026-12-12 (note, not a full review): SE Ranking credits still exhausted (1 failed call), 14 days without keyword data. Buying guide #6 (puppy essentials checklist) published; it doubles as a gear hub linking crate, harness and feeding pages, a good affiliate page for phase 2. Watch the 70/30 count from dates, not memory: the 12-11 note wrongly assumed the mix was restored. Owner actions unchanged: add SE Ranking API credits, verify Search Console.

- 2026-12-13 (note, not a full review): SE Ranking credits still exhausted (1 failed call), 15 days without keyword data. Demoted the 10-week schedule to priority 2 (passed over 3 runs for overlap); with no priority-1 items left, runs now take priority-2 items from the smallest hubs (potty-training now 2 posts). Owner actions unchanged: add SE Ranking API credits, verify Search Console.

- 2026-12-14 (weekly review): SE Ranking credits still exhausted (1 failed call), 16 days without keyword or ranking data; site is 16 days old with 20 posts, all with diagrams. No refresh needed (no data, posts are 1-16 days old). Hub rule now favors biting-chewing, potty-training and schedules (smallest hubs); next buying guide is due by 2026-12-19 when the 12-09 guide leaves the last-10 window. Owner actions unchanged and now the main constraint: add SE Ranking API credits, verify Google Search Console.

- 2026-12-15 (note, not a full review): SE Ranking credits work again after 16+ days out. Checked 18 backlog keywords: "how to introduce a puppy to a cat" (390, kd19) and "best leash for puppy training" (260, kd16, next buying guide, due by 12-19) moved to priority 1; six items with volume 10 moved to priority 3. First domain check (US): no puppy pages rank yet, only two leftover 2025 URLs from a previous blog on ivandorian.com (positions 79 and 87). Normal for a 17-day-old site; recheck on Monday 12-21. Owner action still open: verify Google Search Console, and there submit the sitemap and look at how old-blog URLs are handled.

- 2026-12-15 (owner rule): Conserve SE Ranking credits wherever quality doesn't suffer, as a standing rule. Details are in AGENT.md "SE Ranking credits". 22,220 of 25,000 units left, renewing around 2027-01-06. This replaces the "add SE Ranking API credits" owner action in earlier notes.

- 2026-12-17 (note, not a full review): Priority 1 had run out, so the two easiest checked keywords moved up: "how much is puppy training" (660, kd7) and "how often should i bathe my puppy" (590, kd6). Behavior now has 5 posts, so tie-breaks favor the other hubs.

- 2026-12-19 (note, not a full review): Priority 1 ran out again after the training-cost buying guide, so promoted the two best checked items: "how to teach puppy" (720, kd12, the basic-commands pillar) and "how do you puppy proof your home" (590, kd22). Basic-commands now has 5 posts, so tie-breaks favor puppy-care. Next Monday (12-21) is a full review with the domain ranking check.

- 2026-12-20 (note, not a full review): Puppy-proofing guide published (puppy-care now 5 posts). Only one priority-1 item left ('how to teach puppy', 720, kd12); the 12-21 review should promote the next items. Holiday-timely sections are worth adding where natural in December.

- 2026-12-21 (weekly review): SE Ranking credits used up again (domain check failed; 22,220 units were left on 12-15, so likely spent by the owner's other projects), so still no ranking data; site is 23 days old with 27 posts. No refresh needed yet. Promoted nipping (590, kd21) and the 12-week schedule (260, kd14, schedules is the smallest hub at 2) to priority 1; the 12-23 run must be a buying guide (puzzle toys is the only checked one). Owner actions: verify Google Search Console (free ranking data, no credits) and check the SE Ranking allowance before the ~2027-01-06 renewal.

- 2026-12-22 (note, not a full review): 12-week schedule published (schedules hub now 3). The 12-23 run must be a buying guide (12-12 leaves the last-10 window; puzzle toys is the only checked one, nipping stays next for how-tos). Age series (8/12-week) is now live; 16-week added at priority 3 pending demand data.

- 2026-12-23 (note, not a full review): Puzzle-toy buying guide published (behavior hub now 6). No checked buying-guide topics remain, and the 12-26 run must be a buying guide (12-16 leaves the last-10 window): pick from the priority-2 buying guides (playpen vs crate, large-breed puppy food) and, if credits allow, check them in one batch call first. Nipping (590, kd21) is the next how-to.

- 2026-12-24 (note, not a full review): Nipping (priority 1) merged into the biting guide as a new section rather than a separate post: its SERP is the same puppy-biting pages, so two pages would compete. Rule of thumb going forward: before writing a close variant of an existing post, check whether the top results overlap; if they do, expand the existing post. Pads guide published (potty hub now 4). Buying guide due by the 12-27 run at the latest (12-16 leaves the last-10 window after the 12-26 post): candidates are playpen vs crate, large-breed puppy food and the new 'best puppy pads' (pairs with today's guide); none has volume data yet.

- 2026-12-25 (note, not a full review): SE Ranking credits still out (1 failed batch call), expected back around 2027-01-06. Playpen-vs-crate buying guide published (crate hub now 4; mix now 4/10). Biting-chewing and schedules are the smallest hubs at 3; the next runs should favor their priority-2 items (chewing furniture, biting leash), and when credits return, check all null priority-2 items in one batch first. Owner action still open: verify Google Search Console for free ranking data.

- 2026-12-26 (note, not a full review): SE Ranking credits still out (1 failed batch call), expected back around 2027-01-06. Furniture-chewing guide published (biting-chewing hub now 4; schedules is the smallest hub at 3). Mix is 4/10 now and drops to 3/10 when 12-19 leaves the window, so a buying guide is due by the 12-30 run (best puppy pads, baby gate, shampoo or large-breed food). Monday 12-28 is a full review.

- 2026-12-27 (note, not a full review): Schedules pillar 'puppy schedule by age' (1300, kd56) published, so the schedules hub (now 4) has a page that links every age guide; expect it to rank slowly given KD 56, but it should pass authority to the age pages. Buying guide still due by the 12-30 run. Monday 12-28 is a full review.

- 2026-12-28 (weekly review): SE Ranking credits still used up (domain check failed, 1 call), so no ranking data for the 4th straight review; site is 30 days old with 34 posts, all with diagrams. No refresh needed (no data; posts 1-30 days old). Puppy-pads buying guide published (potty hub now 5, mix 4/10, next guide due once 12-23 leaves the window, around 1-02). Every hub except basic-commands/behavior is at 4-5 posts, so priority-2 tie-breaks now favor schedules, crate and biting-chewing (4 each). When credits return (~2027-01-06), first batch-check all null priority-1/2 items. Owner actions unchanged: verify Google Search Console (free ranking data) and check the SE Ranking allowance.

- 2026-12-29 (note, not a full review): SE Ranking credits still used up (1 failed batch call), expected back around 2027-01-06. Leash-biting guide published (biting-chewing hub now 5); schedules and crate are the 4-post hubs, so priority-2 tie-breaks favor them next, though their remaining items overlap existing pages: consider their buying-guide or merge options. Next buying guide due around 1-02 (baby gate, shampoo or large-breed food).

- 2026-12-30 (note, not a full review): Crate pillar 'how to crate train a puppy' (33100, kd71) published (crate hub now 5); like the schedules pillar it will rank slowly, but it gives the crate spokes a hub page. Both remaining priority-2 crate items were merged or skipped as overlaps. Schedules is now the only 4-post hub, and its priority-2 item (10-week schedule) overlaps; consider promoting the 16-week/4-month schedule once credits return (~1-06) and demand is checked. Next buying guide due once 12-23 leaves the window (around 1-02): baby gate, shampoo or large-breed food.

- 2026-12-31 (note, not a full review): SE Ranking credits still out (1 failed batch call), expected back around 2027-01-06. Nail-trim guide published (puppy-care hub now 6). Buying guide due by the 1-03 run at the latest (12-23 leaves the last-10 window): new 'best nail grinder for puppies' (priority 2) pairs with today's guide; baby gate, shampoo and large-breed food are the other options. Schedules remains the only 4-post hub; its next page should wait for demand data on the 16-week/4-month schedule.

- 2027-01-01 (note, not a full review): SE Ranking credits still out (1 failed batch call), expected back around 2027-01-06. Nail-grinder buying guide published (puppy-care hub now 7; mix 4/10, so no guide is due until 12-25 leaves the window, around 1-05). Remaining priority-2 how-tos sit in hubs with 5+ posts or overlap existing pages, so when credits return, batch-check the null priority-1/2 items and promote the best 2 to 3 to priority 1. Monday 1-04 is a full review.

- 2027-01-02 (note, not a full review): Lie-down guide published (basic-commands hub now 7), using saved demand data, so no SE Ranking call. A buying guide is due by the 1-05 run at the latest (baby gate, shampoo or large-breed food; none has demand data yet). Monday 1-04 is a full review; credits expected back ~1-06, then batch-check null priority-1/2 items first.

## Content mix decision (2026-11-28)

Owner decision: about 70% how-to and 30% buying-decision guides (`type: buying-guide`). Reason: informational queries lose many clicks to AI answers, while purchase-decision queries keep more clicks and earn far more per visitor once affiliates are added. Buying guides never claim testing or ownership. See AGENT.md "Content mix".
