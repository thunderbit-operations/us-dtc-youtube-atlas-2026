# US DTC YouTube Atlas 2026

> Original research dataset and report on the US DTC YouTube creator ecosystem — 277 channels, 5,695 videos, 16-month window. Snapshot 2026-06-03.

**Snapshot date:** 2026-06-03
**Version:** v1.0
**Published by:** Thunderbit operations research

This repository is the authoritative public source backing our research write-up. Every chart and every number in the report is reproducible from the scripts and CSVs in this repo. **Sibling project:** [US Realtor YouTube Atlas 2026](https://github.com/thunderbit-operations/us-realtor-youtube-atlas-2026).

---

## What's in here

| Path | What it is |
|---|---|
| `us_dtc_youtube_atlas_2026_en.md` | Full English report (markdown) |
| `us_dtc_youtube_atlas_2026_zh.md` | Full Simplified Chinese report (markdown) |
| `us_dtc_youtube_atlas_2026.html` | Bilingual HTML version of the report with language toggle |
| `out/channel_pool.csv` | 277-channel dataset with subscriber/view stats (one row per channel) |
| `out/videos.csv` | 5,695 video rows with `content_type_guess` across 15 buckets |
| `out/analysis_stats.json` | Aggregated stats (the numbers behind the report tables) |
| `figs/*.png` | The 5 charts embedded in the report |
| `00_*.py` → `05_*.py` | Numbered pipeline scripts (see Reproducibility below) |

---

## Headline findings (so you don't have to read the whole report)

1. **The #1 DTC YouTube channel is Shopify itself**, not any creator. Shopify's official account pulled **31.95M views in 16 months** — 2.4× the runner-up Noah Kagan. Six of the top 15 individual videos are Shopify official uploads, including a single 70-second Short that crossed 14.3M views.
2. **Hard operator content is a traffic black hole.** The `metrics_finance` bucket (CAC, LTV, AOV, ROAS, unit economics) has a median of **52 views per video** — 37× lower than the highest bucket. Combined with `branding_creative`, `email_retention`, and `amazon_pivot`, these four "serious DTC" buckets account for 21.8% of videos but only 3.7% of total views.
3. **AI-tool content has the highest median views of any content type.** The `tools_ai` bucket — only 96 videos, 2% of the sample — has a median of **1,963 views**, beating case studies, Meta ads, and TikTok content. Sweet-spot format is 3-5 minute single-tool demos.
4. **DTC YouTube is 8× more long-tail than real-estate YouTube.** 77% of channels have under 10k subscribers. Median channel has just 265 subscribers and 377 median video views.

Full reasoning and per-content-type breakdowns are in the reports (English / Chinese / HTML).

---

## Reproducibility

The full pipeline runs in ~10 minutes on a free YouTube Data API v3 quota (uses about 1,500 of the daily 10,000 units).

**1. Get a YouTube Data API v3 key.** [Google Cloud Console](https://console.cloud.google.com/) → Enable "YouTube Data API v3" → Create API key.

**2. Save the key.** Scripts read the key from a one-line file:
```bash
echo "YOUR_API_KEY_HERE" > ~/.youtube_api_key
chmod 600 ~/.youtube_api_key
```

**3. Install Python deps.**
```bash
pip install matplotlib  # the only non-stdlib dependency
```

**4. Run the pipeline in order:**
```bash
python 00_build_channel_pool.py        # Seed list + search expansion → out/channel_pool.csv
python 00b_patch_uploads_id.py         # Patch uploads-playlist IDs for any channels missing them
python 01_fetch_recent_videos.py       # Pull last 30 videos per channel → out/videos.csv
python 02_compute_stats.py             # Aggregate stats → out/analysis_stats.json
python 03_make_figs.py                 # Render charts → figs/*.png
python 05_module_i_check.py            # Data-integrity audit
```

**Numeric stability:** YouTube view counts change daily. Structural findings (channel ranking by 16-month views, content-type median views, subscriber-bucket distribution) are stable within a quarter. Individual video view counts will drift.

---

## Data dictionary

### `out/channel_pool.csv`

| Column | Meaning |
|---|---|
| `channel_id` | YouTube channel ID (`UC...`) |
| `title` | Channel display name |
| `handle` | YouTube @ handle (for seed channels only) |
| `country` | YouTube-declared country (often blank) |
| `subscriber_count` | Public subscriber count at snapshot |
| `view_count` | All-time channel views |
| `video_count` | All-time video count |
| `published_at` | Channel creation date |
| `uploads_playlist_id` | Uploads playlist used to pull videos |
| `topic_categories` | YouTube-declared topic categories |
| `default_language` | YouTube-declared language |
| `source` | `seed` (manually added) or `search` (discovered via keyword) |
| `seed_query` | Search query that surfaced this channel (if applicable) |
| `description` | First 300 chars of channel description |

### `out/videos.csv`

| Column | Meaning |
|---|---|
| `video_id` | YouTube video ID |
| `channel_id` | Owning channel |
| `channel_title` | Channel display name |
| `title` | Video title |
| `published_at` | Publish date (ISO 8601) |
| `duration_iso` | ISO 8601 duration (e.g. `PT3M14S`) |
| `duration_sec` | Duration in seconds |
| `view_count`, `like_count`, `comment_count` | Public counts at snapshot |
| `definition` | `hd` or `sd` |
| `content_type_guess` | Regex-classified bucket — `case_study`, `ads_meta`, `ads_tiktok`, `ads_google`, `email_retention`, `shopify_setup`, `product_sourcing`, `branding_creative`, `metrics_finance`, `founder_vlog`, `interview_pod`, `news_macro`, `tools_ai`, `dropshipping`, `amazon_pivot`, or `other` |
| `description_head` | First 200 chars of video description |

---

## Methodology & limitations

The full Methodology section is in the reports. Highlights:

- **Channel pool is NOT a census.** 277 channels = 32 resolved seed handles + 14 search-keyword expansions. The YouTube `search.list` endpoint will not return channels under ~500 subscribers, so the true long tail is invisible.
- **Cross-border inclusion.** Country filter is {US, GB, CA, AU, empty} because key DTC creators (Davie Fogarty AU, Steven Bartlett GB, Ali Abdaal GB) have US-dominant audiences. Read "US" in this report as "US-market-dominant DTC YouTube."
- **View counts include Shorts.** YouTube's `viewCount` field does not separate Shorts from long-form. Shopify's 32M views are largely Shorts-driven.
- **Content classification is regex, not LLM.** 15 buckets over title + description. 36.9% of videos fall into `other`. This is the cost of using transparent, reproducible rules over LLM classification.
- **Sample echo effect.** The seed pool includes Shopify's official channel, and 5 of 14 search queries explicitly contain "shopify" or "dropshipping." Shopify-ecosystem channels are amplified by the data source itself and should not be read as Shopify's market share.

---

## Citation

If you cite this dataset or any figure from the report:

> Thunderbit Research. *US DTC YouTube Atlas 2026 (v1.0).* 2026-06-03. https://github.com/thunderbit-operations/us-dtc-youtube-atlas-2026

---

## License

- **Code** (`*.py`): [MIT License](LICENSE) — use, modify, redistribute freely.
- **Data** (`out/*.csv`, `out/*.json`): public statistics retrieved from the YouTube Data API v3 under Google's terms; this repo redistributes aggregate counts for research purposes only (no video files, no thumbnails, no full descriptions of private videos).
- **Report text and figures**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — share and adapt with attribution to Thunderbit Research.

---

## Maintainer

Built and maintained by the [Thunderbit](https://thunderbit.com) operations team. Thunderbit is an AI-powered data extraction Chrome extension built for non-technical operators in e-commerce, marketing, and sales. This research was produced using the same data-pipeline methodology we publish about.

Questions, corrections, or a follow-up cut of the data? Open an issue.
