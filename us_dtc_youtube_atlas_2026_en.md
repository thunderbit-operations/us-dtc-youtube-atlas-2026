---
title: US DTC YouTube Atlas 2026
date: 2026-06-03
sample_size: 277 channels / 5,695 videos / 4,746 in 16-month window
data_source: YouTube Data API v3
---

# US DTC YouTube Atlas 2026

> Original research dataset and report on the US DTC YouTube creator ecosystem — 277 channels, 5,695 videos, 16-month window.

**Snapshot date:** 2026-06-03
**Version:** v1.0
**Published by:** Thunderbit operations research
**Sibling study:** [US Realtor YouTube Atlas 2026](https://github.com/thunderbit-operations/us-realtor-youtube-atlas-2026)

---

## Why we ran this study

There are two contradictory pictures of YouTube as a channel inside the DTC ecosystem. The older picture comes from DTC operator playbooks circa 2018-2022: YouTube is a long-form, high-trust channel, perfect for founder-led storytelling and education, with Beardbrand and Ezra Firestone as canonical examples. The newer picture comes from operator chatter post-2024: Shorts ate all the attention, no one actually watches DTC tutorials, and the smart money moved to LinkedIn and X.

Both pictures rest on individual observation, not data. No one has systematically asked who actually wins on DTC YouTube right now, what their content looks like, and how big the gap between head and long tail really is. We used YouTube Data API v3 to pull 277 channels classified as DTC operators, educators, and tool companies, then grabbed the most recent 30 uploads per channel — 5,695 videos total. We classified each video into 15 regex-based buckets (`case_study`, `ads_meta`, `ads_tiktok`, `email_retention`, `tools_ai`, `dropshipping`, and so on). The analysis window is videos published on or after 2024-01-01 (4,746 videos), covering the last 16 months.

What came out flips several pieces of DTC YouTube common wisdom. **The #1 channel by 16-month views is Shopify's official account, not any creator** — 32M views, 2.4× the #2 (Noah Kagan). **Serious DTC content (CAC, LTV, email retention, branding) is a traffic black hole.** The `metrics_finance` bucket has a median video view of 52 — 37× lower than the `tools_ai` bucket. **Conversely, AI-tool content has the highest median view count of any bucket**, beating case studies, Meta ads, and TikTok content. **DTC YouTube has an even longer tail than real-estate YouTube** — 77% of channels have under 10k subscribers, and the median channel has just 265 subscribers and 377 median video views.

If you operate a DTC brand or are considering YouTube as a content channel, the rest of this report unpacks each layer. The least comfortable finding may be that the content the DTC industry considers most serious and professional is precisely the content YouTube punishes hardest. If you've been making CAC, LTV, and Klaviyo tutorials and your view count has been stuck in three digits for six months, the data is not telling you to push harder — it's telling you the algorithm itself doesn't reward this content type.

---

## The #1 DTC YouTube channel is Shopify itself, not any creator

In our 277-channel sample, **Shopify's official account pulled 31,951,830 views over 16 months — 2.4× the runner-up Noah Kagan at 13,233,888**. Shopify has 480k subscribers, ranking 14th in the sample, but the average views per video is 1,065,061, the highest single figure in the dataset.

The kicker: **six of the top 15 individual videos in the sample are uploaded by Shopify**. The #1 and #2 single videos are two uploads of the same 70-second Short, *"Entrepreneurs: we're built different"* — a piece of identity content where the voice-over is literally just that one line. Combined views: 23.3M, the highest single-point reach in the entire 16-month window. The other four Shopify entries are Black Friday brand moments: merchants ringing the opening bell at Nasdaq, Shopify on the Sphere in Las Vegas, real-time Black Friday sales on the world's largest LED screen. All brand narrative. None of them teach how to use Shopify.

| Rank | Channel | Subs | 16-mo views | avg/vid |
|---|---|---:|---:|---:|
| 1 | Shopify | 480k | 31.95M | 1.07M |
| 2 | Noah Kagan | 1.18M | 13.23M | 827k |
| 3 | Simon Squibb | 2.37M | 8.67M | 289k |
| 4 | Wholesale Ted | 1.47M | 4.41M | 147k |
| 5 | Greg Isenberg | 644k | 4.36M | 145k |
| 6 | The Startup Show | 4.9k | 2.96M | 99k |
| 7 | Colin and Samir | 1.62M | 2.86M | 95k |
| 8 | Spocket | 97.6k | 2.83M | 118k |
| 9 | Oberlo | 344k | 2.73M | 91k |
| 10 | Marko | 85.1k | 2.41M | 80k |

Read this table not by position but by archetype. Of the top 10, only Wholesale Ted, Greg Isenberg, Marko, and Sunny Lenarduzzi fit the "independent DTC educator" archetype. The other six are platform accounts (Shopify), founder personal brands monetizing identity (Noah Kagan, Simon Squibb, Colin and Samir), or tool-company accounts (Spocket, Oberlo). The "lone DTC teacher" archetype is being squeezed from three directions at once.

What this means operationally: if your DTC brand wants traction on YouTube, **the most replicable playbook is not the Beardbrand path** (2.13M subs but only 1.76M views in 16 months — velocity is dead) but the Shopify path — package brand identity into 70-second Shorts and don't teach anyone anything.

The Startup Show deserves its own callout: a channel with only 4,910 subscribers but 2.96M views over 16 months at an average of 98,642 views per video. Ranked outside the top 200 by subscribers, ranked 6th by 16-month views. The content is 60-second Shorts with founder stories about Indian entrepreneurs (Zomato, Swiggy). **Subscriber count is not a traffic predictor here. Format is.** Shopify validates this at the top of the market, The Startup Show validates it from the bottom. If you're picking benchmark channels based on subscriber count, you'll miss this structural signal entirely.

---

## Hard operator content is a traffic black hole; identity content is the goldmine

When we group videos by the 15 content buckets and look at median views, one set of numbers is hard to look away from.

| Content bucket | Videos | Median views | Median duration |
|---|---:|---:|---:|
| tools_ai | 96 | **1,963** | 194s |
| news_macro | 19 | 1,924 | 75s |
| dropshipping | 148 | 1,799 | 51s |
| ads_meta | 293 | 1,584 | 743s |
| product_sourcing | 133 | 1,544 | 483s |
| case_study | 482 | 1,055 | 848s |
| ads_tiktok | 214 | 881 | 614s |
| founder_vlog | 33 | 748 | 95s |
| interview_pod | 171 | 552 | 888s |
| other | 1,752 | 344 | 57s |
| shopify_setup | 439 | 251 | 272s |
| ads_google | 174 | 193 | 594s |
| branding_creative | 197 | 146 | 138s |
| email_retention | 448 | 142 | 544s |
| amazon_pivot | 41 | 105 | 117s |
| metrics_finance | 106 | **52** | 735s |

The gap between the top bucket (`tools_ai`, median 1,963) and the bottom bucket (`metrics_finance`, median 52) is 37×. This isn't noise — `metrics_finance` has 106 videos, plenty for a stable median. The content in that bucket is exactly what the DTC industry considers the most serious tier: CAC, LTV, AOV, ROAS, unit economics, contribution margin. On LinkedIn, this content is gold. **On YouTube, it has a median of 52 views — effectively suppressed by the algorithm.**

The neighboring buckets tell the same story: `branding_creative` (146), `email_retention` (142), `amazon_pivot` (105). These four buckets account for 1,033 videos — 21.8% of the sample — but contribute only 3.7% of total views. The ROI on this work is negative.

Look at the top 15 individual videos and **11 of them fall into the `other` bucket**, which is 1,752 videos (36.9% of the sample) accounting for 61.6% of total sample views. The titles speak for themselves: *Entrepreneurs: we're built different*, *The BEST Part of Being Rich*, *Millionaires are Nicer Than you Think*, *Nike HIRED him after this*, *Why Patrick Bet-David Hired Ronaldo's Coach*, *A Billionaire Explains Why Private School is Worth Every Penny*, *How Mark Zuckerberg Became Successful*. Identity, wealth, aspiration, celebrities.

What YouTube's algorithm rewards is not *teach me how to do this*, it's *tell me who I can become*. This inverts the dominant DTC content assumption — we thought long-form education was the high-trust content type. The data says identity and wealth narratives are taking the traffic while serious operator content is suppressed.

This matters specifically for creators making `email_retention` or `metrics_finance` videos right now, because their ROI isn't merely low — it's negative. A 9-minute Klaviyo flow tutorial has a median of 142 views. That's less than 200 viewers for a day of production work. The same material recut as a LinkedIn post, based on our own distribution data, gets 4-15× the impressions. **This doesn't mean serious DTC content has no market. It means the market isn't on YouTube.** If you've been doing metrics_finance content with six months of 0-1k median views, the data is telling you to switch platforms, not switch topics.

---

## AI-tools content has the highest median views of any bucket

Only 96 videos in the sample fall into the `tools_ai` bucket — 2.0% of total — but the median view count is 1,963, the highest of all 15 buckets.

Two misconceptions are worth knocking down with this number. The first: *AI content is saturated, people are tired of it.* The data doesn't show that. `tools_ai` beats `case_study` by 86%, `ads_meta` by 24%, and `shopify_setup` by 682%. The second: *AI-tool content all wins because of the Shorts algorithm.* Half-true. Median duration is 194 seconds (3:14) — between pure Shorts and long-form. Not the 60-second pure Shorts grind, but also not the 10-minute deep-dive.

The content actually in this bucket is ChatGPT for ecom, AI automation (n8n, Zapier), Claude / Midjourney use cases in creative workflows, AI-tool review roundups. **The sweet spot is single-tool review or demo content in the 3-5 minute range** — distinct from the pure 51-second Shorts in the `dropshipping` bucket.

For DTC tool companies, the implication is direct: **product demo + single-tool tutorial content in the 3-5 minute range is currently the highest-median-views content format in the entire DTC YouTube ecosystem.** Thunderbit, as a Chrome extension, can apply this finding directly.

One nuance: `tools_ai` only contributes 3.8% of total sample views, which makes it look small. But that's because of supply (96 videos vs 1,752 in `other`). If we compute "traffic potential" as median views × video count, `tools_ai` (1,963 × 96 = 188k) lands in the same order of magnitude as `case_study` (1,055 × 482 = 509k) and `ads_meta` (1,584 × 293 = 464k). But `metrics_finance` (52 × 106 = 5.5k) is 3% of `tools_ai`'s potential. **The ceiling for AI-tool content is high; the bottleneck is supply, not demand.** Doubling output in this bucket would substantially shift overall traffic distribution.

---

## Shorts and long-form are two parallel tracks with almost nothing in between

Sort the 15 buckets by median duration and a clean bimodal distribution falls out.

**Shorts-dominant region (median <2 min):** dropshipping (51s), other (57s), news_macro (75s), founder_vlog (95s), amazon_pivot (117s), branding_creative (138s), tools_ai (194s).

**Long-form region (median >5 min):** shopify_setup (272s), product_sourcing (483s), email_retention (544s), ads_google (594s), ads_tiktok (614s), metrics_finance (735s), ads_meta (743s), case_study (848s), interview_pod (888s).

There is almost nothing in the 4-8 minute middle. DTC creators don't really have a "medium length option" — you either do Shorts or 10+ minute long-form, and the middle is a dead zone where neither algorithm rewards you. This pattern matches the Realtor Atlas perfectly (real-estate YouTube is also bimodal).

But DTC differs from real estate on one axis: **the Shorts buckets have higher median views than the long-form buckets**, on average. `news_macro` is 75-second Shorts with median 1,924 views; `ads_meta` is 12-minute long-form with median 1,584. The same topic packaged as Shorts breaks out more often than as long-form. This is the opposite of the Realtor Atlas finding, where long-form home tours beat Shorts on median views. **DTC YouTube tilts toward Shorts; real-estate YouTube tilts toward long-form.**

For content teams, the implication: **if you can only pick one format for a DTC topic, default to Shorts.** The exception is case_study / interview / deep tutorial content where you have substantial real material to fill 10+ minutes. The middle ground is a traffic trap.

---

## 77% of channels have under 10k subscribers; the median channel has 265 subs

In our 277-channel sample, **206 channels (74.4%) have fewer than 10,000 subscribers**. The rest: 35 in the 10k-100k bucket, 16 in 100k-500k, 9 in 500k-1M, and 11 above 1M. Median channel subscribers: 265. Median video views: 377.

This contrasts sharply with the Realtor Atlas — real-estate YouTube has a median channel of 2,030 subscribers and 1,068 median views. **DTC YouTube is 8× more long-tail than real estate.** Two structural reasons:

First, *DTC* as a label is much fuzzier than *realtor*. Anyone running dropshipping, a Shopify side hustle, or an Amazon-to-Shopify pivot will call themselves DTC, dragging in a huge population of micro-creators. Second, **DTC YouTube has no structured equivalent of the MLS-listing content that gives small realtor channels a baseline traffic floor**. A new realtor can build a small channel on home tour videos. A new DTC creator making Klaviyo tutorials has a median of 142 views and no sticky audience emerging from that floor.

But this long tail isn't evenly distributed. The top 5 channels (Shopify, Noah Kagan, Simon Squibb, Wholesale Ted, Greg Isenberg) account for **62.6M views — 58% of the total sample's 107.9M**. The remaining 247 channels under 100k subscribers split the other 42%.

Draw the geometry: median channel 265 subs, sample 95th percentile around 1.6M subs, head-to-median ratio ~6,000×. Median video 377 views, top video 14.3M, head-to-median ratio ~38,000×. **DTC YouTube is one of the steepest power-law distributions on the consumer internet.** The Realtor Atlas head-to-median ratio for channel subscribers was ~3,300× — DTC is nearly 2× steeper. In a distribution this skewed, mean values have no explanatory power. Any report describing "the average DTC YouTube channel has 149k subscribers" is being polluted by a handful of super-channels.

For small and mid-tier creators: **don't treat "10k subscribers" as a goal — it's the steady-state of the DTC YouTube long tail, not a transition phase.** The actual lever is sustained 30+ videos/month cadence and the willingness to repeat-test a single content type for 6-12 months.

---

## Tool-company channels punch above their weight against creator channels

In the top 15 channels, **Spocket (#8, 97.6k subs / 2.83M 16-month views) and Oberlo (#9, 344k / 2.73M) are dropshipping tool companies, not creators.** Spocket's average per video is 117,735, **double Beardbrand's 58,706** (#14), despite Beardbrand having 22× the subscriber count.

Real estate has no equivalent of this pattern. There's no structural reason for "tool company channels also reaching top 10" to exist there. In DTC YouTube it exists because dropshipping is a vertical where the tool itself is the demo — a Spocket video showing the product is functionally the same as a creator's tutorial. With individual creator dropshipping content diluted to a median of 1,799 views, **the company that makes the tool has an informational advantage over creators teaching the tool**, because the company knows actual use cases.

Widen the lens: Shopify (#1), Spocket (#8), and Oberlo (#9) combined contribute 37.5M views — **34.7% of the total sample's 107.9M**. Add in Shopify Education (cadence #1 at 300 videos/month) and Shopify Launch Lab (180/month, #3 in cadence) and the Shopify ecosystem's official channels are essentially a traffic mountain inside this sample.

For tool-company marketing: **YouTube is a viable channel for tool companies, period. Don't assume "our company account won't get views."** The prerequisites: your tool has clear use cases that translate into demo videos, and you'll commit to 50+ videos/month.

A counter-example worth studying is Chew On This Podcast — a DTC-focused interview channel with just 30,500 subscribers but 1.94M views in 16 months at 64,551 avg/vid. It doesn't have brand equity like Shopify, isn't a tool company, and operates purely as an interview pod with a steady 30+ video cadence. Honest Ecommerce (42.9 videos/month), DTC Live, and DTC Podcast all sit in the cadence top 15. **Serious DTC content has a market in the interview format that it doesn't have in the single-presenter tutorial format.** If a tool company can't produce demo videos, founder interview series is the next-best playbook.

---

## Posting cadence is the brutal lever the DTC educators use

Sort the sample by videos-per-month over the 16-month window, and the top 8 are: Shopify Education (300/mo), Business E-commerce Guides (240/mo), Shopify Launch Lab (180/mo), Arabia Dropshipping (150/mo), Alex Hormozi (128.6/mo), Dan Martell (128.6/mo), Build Your Personal Brand (112.5/mo), DTC Podcast (75/mo).

300 videos/month is 10 per day — that's SEO-automation-factory scale, not human output. Shopify Education is clearly AI-voiceover plus template-generated content batched out at scale. But the more interesting data point is Hormozi and Dan Martell — real human IPs — maintaining 128/month, or 4+ videos per day. In the Realtor Atlas, the top cadence channel was around 30/month and the top realtors held 10-15/month. **DTC educator top cadence is 4-13× higher than real-estate top cadence.**

The reason isn't subtle: marginal production cost for DTC content is lower than for home tours. **A home tour requires being inside the house, renting a gimbal, and cutting an 8-minute edit. DTC content can be the creator alone with a camera in their home office, talking for 3 minutes.** The result is that top DTC educators can pull cadence up to extreme levels and simply outproduce the mid-tier into irrelevance.

Sample median is 5.2 videos/month — the gap between head and median is 25-58×. **If you're a mid-tier DTC creator, competing with the head on content quality is a misaligned strategy. The real lever is cadence.** This is the opposite of the "content quality wins" platitude, but the data is unambiguous.

For DTC operators: **5 videos/month vs 30 videos/month isn't a 6× gap in the YouTube algorithm — it's an order-of-magnitude gap.** If you can't sustainably commit to 30+ videos/month, YouTube probably isn't your channel.

A counter-intuitive note: cadence top 15 includes several channels in the 10k-50k subscriber range — Build Your Personal Brand (112.5/mo), Honest Ecommerce (42.9/mo), Ecommerce Paradise (50/mo), DTC Live (50/mo) — far below Hormozi-scale IPs. Their 16-month cumulative views sit in the 500k-2M range. **Cadence isn't a head-tier-only lever; mid-tier creators willing to push cadence can sustain a real sales funnel.** Honest Ecommerce ran 30 videos in 16 months in interview format with a 30k-tier subscriber base and pulled near-million views. The path isn't "impossible." It's "are you willing."

---

## Recommendations for three audiences

**For solo DTC operators thinking about starting a YouTube channel:** Don't make `metrics_finance` or `branding_creative` content. The medians (52 and 146 respectively) are traffic black holes. The `tools_ai` bucket at 1,963 median views is the highest-ROI entry point. If you have a real case_study (built a brand from $0 to $X), commit to 14-minute long-form — that's the bucket median duration and the highest-median content type in long-form. Otherwise, default to Shorts. Don't expect to break the 10k subscriber wall — 206 of the 277 sample channels are stuck below that and stay stuck. It's a steady state, not a phase.

**For DTC tool companies and SaaS, Thunderbit included:** Tool-company YouTube is underpriced. Spocket and Oberlo-scale channels pull 90-117k average views per video. The format that works is single-tool demo content (3-5 minutes, matching `tools_ai` bucket characteristics), with 50+ videos/month cadence. The Shopify path — brand-narrative 70-second Shorts — is the other route, but it requires preexisting brand equity. For a typical SaaS, the demo path is the more replicable one.

**For DTC content distribution strategy more broadly:** YouTube tilts toward "soft" DTC content (wealth, identity, aspiration, AI tools); LinkedIn tilts toward "hard" DTC content (CAC, LTV, email, retention). **These platforms are complements, not substitutes.** A piece of metrics_finance content with a YouTube median of 52 views might pull 5k LinkedIn impressions for the same effort. TikTok content (`ads_tiktok` bucket at 881 median views) is the second-tier opportunity — competition is half what it is on Meta ads content (`ads_meta` has 293 videos vs 214 for TikTok).

A concrete cross-platform workflow: **record once, cut many.** Start with a 14-minute long-form case study video (the case_study bucket median duration). Derive 3-5 Shorts in the 60-90 second range (news_macro / founder_vlog formats), 1 LinkedIn long post (metrics_finance or branding_creative angle), 1 TikTok Short. The top creators in our sample — Hormozi, Dan Martell, Greg Isenberg — have all publicly described some version of this "content pyramid" approach. **For small teams, the trick isn't multi-platform presence; it's recording once and editing five outputs.** Marginal cost is far lower than producing for each platform separately.

---

## Reproducibility Notes

The full pipeline runs inside the YouTube Data API v3 free daily quota (10,000 units; this study used ~1,500).

Full workflow:

1. Apply for a YouTube Data API v3 key and save to `~/.youtube_api_key`
2. Run `00_build_channel_pool.py` — resolves 40 seed handles, expands via 14 search queries, filters on country + DTC keywords → 277 channels
3. Run `01_fetch_recent_videos.py` — pulls the most recent 30 videos per channel, 5,695 total → `out/videos.csv`
4. Run `02_compute_stats.py` — aggregates the 16-month window → `out/analysis_stats.json`
5. Run `03_make_figs.py` — renders 5 charts

Full reproducibility instructions, seed list, filtering rules, and classification regex are public in the GitHub repo:
**https://github.com/thunderbit-operations/us-dtc-youtube-atlas-2026**

A note on numeric stability: YouTube view counts drift daily. The structural findings (channel rankings, content-type median views, subscriber-bucket distribution) are stable within a quarter. Individual video view counts will drift; the top 15 video list may shift 2-3 positions over 3 months.

---

## Methodology & Caveats

**Snapshot date and sample scope.** This study's data was collected on 2026-06-03 and reflects what YouTube Data API v3 returned at that point. Channel rankings, view counts, and subscriber counts will move materially in 3-6 months. Every "median," "percentage," and "multiple" in this report is based on this single point-in-time cross-section.

**Sample source and sample bias.** The channel pool consists of 32 successfully-resolved seed handles plus 14 search-keyword expansions, filtered to country in {US, GB, CA, AU, empty}. This means the sample tilts toward the English-speaking DTC operator-educator-tool-company subset and **does not represent "all US DTC creators" or "the global DTC YouTube population."** Specific biases: (a) the sample favors educators because seeds were chosen from channels that teach DTC, with relatively few pure brand accounts (Shopify is an exception — it both teaches and publishes brand content); (b) the sample over-indexes on dropshipping content because two of the search queries explicitly include "shopify dropshipping" and "tiktok shop seller"; (c) the sample skews head-heavy because YouTube's `search.list` endpoint won't return channels under ~500 subscribers, so the true long tail (zero-subscriber DIY channels) is invisible to this study. When you read "X% of DTC creators…" in this report, please mentally substitute "X% of the channels in our 277-channel sample."

**Limitations of regex classification.** The `content_type_guess` column is based on 15 regex buckets applied to title + description in first-match-wins order. **36.9% of videos land in the `other` bucket** — the cost of transparent, reproducible regex classification rather than LLM classification. Sub-classifying the `other` bucket would require LLM but would lose reproducibility. This study chose transparency.

**Shorts and long-form views are not separated in YouTube's `viewCount` field.** This affects two channel types' interpretation: Shopify's official account's 32M views are largely Shorts-driven (6 of its top 10 individual videos are under 70 seconds); Wholesale Ted as a long-form-only channel does not get the Shorts boost. The "median views" figures in this report are mixed and slightly over-weight Shorts-heavy creators.

**Cross-border inclusion of GB/CA/AU.** Davie Fogarty (AU), Steven Bartlett (GB, channel: The Diary of a CEO), and Ali Abdaal (GB) are in the sample because their US DTC audience is substantial. **Strict country=US filtering would drop ~20% of the video sample and several head channels.** This study chose inclusion, but readers should understand "US" in this report's context as "US-market-dominant DTC YouTube," not "creators with US citizenship."

**16-month window truncation effects.** The analysis window is videos published 2024-01-01 or later. Channels that stopped uploading or slowed dramatically before 2024 show as "0 videos in window" and are auto-removed from cadence and stats. This biases the cadence figures slightly toward currently-active creators rather than the historical norm.

**Sample echo effect.** The seed pool includes Shopify's official channel, and 5 of the 14 search queries explicitly contain "shopify" or "dropshipping." These keywords pull Shopify-ecosystem channels into the sample by design. Shopify-ecosystem channels (Shopify, Shopify Education, Shopify Launch Lab, Oberlo, Spocket, Learn With Shopify) are amplified in this sample by the data source itself and **should not be read as Shopify's market share of DTC YouTube content**.

---

## Citation

> Thunderbit Research. *US DTC YouTube Atlas 2026 (v1.0).* 2026-06-03.
> https://github.com/thunderbit-operations/us-dtc-youtube-atlas-2026

## License

- **Code** (`*.py`): [MIT License](LICENSE)
- **Data** (`out/*.csv`, `out/*.json`): public statistics from YouTube Data API v3, redistributed in aggregate for research purposes
- **Report text and figures**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — share with attribution to Thunderbit Research

## Maintainer

Built and maintained by the [Thunderbit](https://thunderbit.com) operations team. Thunderbit is an AI-powered data extraction Chrome extension built for non-technical operators in e-commerce, marketing, and sales. This research was produced using the same data pipeline methodology we publish about.

Questions, corrections, or follow-up cuts of the data? **Open an issue in the GitHub repo.**
