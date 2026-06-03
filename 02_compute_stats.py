"""02_compute_stats.py — 房产中介 YouTube 数据集核心统计"""
from __future__ import annotations
import csv, json
from collections import Counter, defaultdict
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"


def safe_int(s):
    try: return int(s or 0)
    except: return 0


def median(arr):
    if not arr: return 0
    s = sorted(arr)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def main():
    channels = list(csv.DictReader((OUT / "channel_pool.csv").open(encoding="utf-8")))
    videos = list(csv.DictReader((OUT / "videos.csv").open(encoding="utf-8")))

    # 只看 2024-2026 视频(剔除超老的)
    cutoff = "2024-01-01"
    videos = [v for v in videos if v["published_at"] >= cutoff]

    total_videos = len(videos)
    total_channels = len(channels)
    total_views = sum(safe_int(v["view_count"]) for v in videos)
    total_subs = sum(safe_int(c["subscriber_count"]) for c in channels)
    median_subs = int(median([safe_int(c["subscriber_count"]) for c in channels]))
    median_views = int(median([safe_int(v["view_count"]) for v in videos]))

    # 按 content_type
    type_stats = defaultdict(lambda: {"count": 0, "total_views": 0, "view_list": []})
    for v in videos:
        t = v["content_type_guess"]
        vw = safe_int(v["view_count"])
        type_stats[t]["count"] += 1
        type_stats[t]["total_views"] += vw
        type_stats[t]["view_list"].append(vw)
    for t, d in type_stats.items():
        d["pct_of_videos"] = round(d["count"] / total_videos * 100, 1)
        d["pct_of_views"] = round(d["total_views"] / total_views * 100, 1) if total_views else 0
        d["avg_views"] = int(d["total_views"] / d["count"]) if d["count"] else 0
        d["median_views"] = int(median(d["view_list"]))
        del d["view_list"]

    # Top channels by views (sum of recent video views)
    ch_views = defaultdict(int)
    ch_video_count = defaultdict(int)
    for v in videos:
        ch_views[v["channel_id"]] += safe_int(v["view_count"])
        ch_video_count[v["channel_id"]] += 1
    ch_map = {c["channel_id"]: c for c in channels}
    top_by_views = sorted(
        [(cid, ch_views[cid]) for cid in ch_views if cid in ch_map],
        key=lambda x: -x[1])[:25]
    top_channels_by_views_2024_2026 = [
        {
            "channel_title": ch_map[cid]["title"],
            "subscribers": safe_int(ch_map[cid]["subscriber_count"]),
            "recent_videos_24m": ch_video_count[cid],
            "recent_views_24m": v,
            "avg_views_per_video": int(v / ch_video_count[cid]) if ch_video_count[cid] else 0,
        }
        for cid, v in top_by_views
    ]

    # Top single videos
    top_videos = sorted(videos, key=lambda r: -safe_int(r["view_count"]))[:20]
    top_videos_list = [
        {
            "channel_title": v["channel_title"],
            "title": v["title"],
            "views": safe_int(v["view_count"]),
            "likes": safe_int(v["like_count"]),
            "duration_sec": safe_int(v["duration_sec"]),
            "published_at": v["published_at"],
            "type": v["content_type_guess"],
        }
        for v in top_videos
    ]

    # Posting cadence per channel
    cad_list = []
    for cid in set(v["channel_id"] for v in videos):
        cvs = [v for v in videos if v["channel_id"] == cid]
        if len(cvs) < 5:
            continue
        dates = sorted(v["published_at"] for v in cvs)
        first = datetime.fromisoformat(dates[0])
        last = datetime.fromisoformat(dates[-1])
        days_span = max(1, (last - first).days)
        videos_per_month = round(len(cvs) / (days_span / 30), 1)
        cad_list.append({
            "channel_id": cid,
            "channel_title": ch_map[cid]["title"] if cid in ch_map else "",
            "videos_per_month": videos_per_month,
            "video_count": len(cvs),
        })
    cad_list.sort(key=lambda x: -x["videos_per_month"])
    cadence_top = cad_list[:15]
    cadence_median = round(median([c["videos_per_month"] for c in cad_list]), 1)

    # Subscriber buckets
    buckets = {"<10k": 0, "10k-100k": 0, "100k-500k": 0, "500k-1M": 0, ">1M": 0}
    for c in channels:
        s = safe_int(c["subscriber_count"])
        if s < 10000: buckets["<10k"] += 1
        elif s < 100000: buckets["10k-100k"] += 1
        elif s < 500000: buckets["100k-500k"] += 1
        elif s < 1000000: buckets["500k-1M"] += 1
        else: buckets[">1M"] += 1

    # Average duration by content type
    dur_by_type = defaultdict(list)
    for v in videos:
        dur_by_type[v["content_type_guess"]].append(safe_int(v["duration_sec"]))
    dur_summary = {t: int(median(d)) for t, d in dur_by_type.items()}

    # Time of upload frequency (videos per channel)
    vids_per_ch = Counter(v["channel_id"] for v in videos)
    median_vids_per_ch = int(median(list(vids_per_ch.values())))

    stats = {
        "_meta": {
            "source": "YouTube Data API v3 · US-tagged + RE-keyword filtered channels",
            "snapshot_date": "2026-05-12",
            "video_date_range": f"≥ {cutoff} (last ~16 months)",
            "channel_pool_size": total_channels,
            "videos_collected": total_videos,
            "total_views_in_sample": total_views,
            "total_subscribers_in_sample": total_subs,
        },
        "median_channel_subscribers": median_subs,
        "median_video_views": median_views,
        "subscriber_buckets": buckets,
        "median_videos_per_channel_in_window": median_vids_per_ch,
        "median_videos_per_month": cadence_median,
        "content_type_distribution": {t: d for t, d in type_stats.items()},
        "median_duration_seconds_by_type": dur_summary,
        "top_channels_by_recent_views": top_channels_by_views_2024_2026,
        "top_individual_videos": top_videos_list,
        "fastest_posting_channels": cadence_top,
    }

    out_path = OUT / "analysis_stats.json"
    out_path.write_text(json.dumps(stats, ensure_ascii=False, indent=2))
    print(f"✅ {out_path}")
    print(f"\n=== Snapshot ===")
    print(f"Channels: {total_channels}  Videos (since {cutoff}): {total_videos}")
    print(f"Total views in sample: {total_views/1_000_000:.1f}M")
    print(f"Median subscribers/channel: {median_subs:,}")
    print(f"Median views/video: {median_views:,}")
    print(f"\nSubscriber buckets:")
    for b, n in buckets.items():
        print(f"  {b:<10} {n}")
    print(f"\nContent type (count / median views):")
    for t, d in sorted(type_stats.items(), key=lambda x: -x[1]["count"]):
        print(f"  {t:<20} {d['count']:>5} ({d['pct_of_videos']:>5.1f}%)  median_views={d['median_views']:>10,}")
    print(f"\nTop 5 channels by 16-month views:")
    for i, c in enumerate(top_channels_by_views_2024_2026[:5], 1):
        print(f"  {i}. {c['channel_title']:<30} subs={c['subscribers']:>10,}  16mo_views={c['recent_views_24m']:>15,}")


if __name__ == "__main__":
    main()
