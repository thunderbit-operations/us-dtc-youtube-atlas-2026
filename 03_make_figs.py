"""03_make_figs.py — 房产中介 YouTube 图表"""
from __future__ import annotations
import json
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib import rcParams

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
FIGS = ROOT / "figs"
FIGS.mkdir(parents=True, exist_ok=True)

PRIMARY = "#FF6B35"
ACCENT = "#3A6BD8"
GREEN = "#5E8F4E"
DARK = "#1F2937"
MUTED = "#9CA3AF"

rcParams["font.family"] = ["PingFang SC", "Helvetica Neue", "Arial", "sans-serif"]
rcParams["axes.spines.top"] = False
rcParams["axes.spines.right"] = False
rcParams["figure.dpi"] = 130
rcParams["axes.titleweight"] = "bold"
rcParams["axes.titlesize"] = 13


def load(): return json.loads((OUT / "analysis_stats.json").read_text())


def fig_subscriber_buckets(s):
    b = s["subscriber_buckets"]
    labels = ["<10k", "10k-100k", "100k-500k", "500k-1M", ">1M"]
    vals = [b[l] for l in labels]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(labels, vals,
                  color=[MUTED, ACCENT, ACCENT, PRIMARY, PRIMARY],
                  edgecolor="white", width=0.6)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.5, str(v),
                ha="center", va="bottom", fontsize=11, fontweight="bold", color=DARK)
    ax.set_ylabel("Number of channels", fontsize=10)
    ax.set_title("Subscriber-count distribution across 179 US real-estate YouTube channels\n"
                 "(median channel: 2,030 subs — this is a long-tail market)",
                 loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(FIGS / "subscriber_buckets.png", bbox_inches="tight")
    plt.close(fig)
    print("  ✅ subscriber_buckets.png")


def fig_content_views_vs_share(s):
    """每类的 video % vs median views — 想看谁高产但低流量,谁低产但高流量"""
    types = list(s["content_type_distribution"].keys())
    type_data = s["content_type_distribution"]
    types_sorted = sorted(types, key=lambda t: -type_data[t]["median_views"])
    pcts = [type_data[t]["pct_of_videos"] for t in types_sorted]
    medians = [type_data[t]["median_views"] for t in types_sorted]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    y = list(range(len(types_sorted)))
    bars = ax.barh([t.replace("_", " ").title() for t in types_sorted][::-1],
                   medians[::-1], color=ACCENT, edgecolor="white")
    for bar, m, p in zip(bars, medians[::-1], pcts[::-1]):
        ax.text(m + 30, bar.get_y() + bar.get_height() / 2,
                f"{m:,} views (median)  ·  {p}% of videos",
                va="center", fontsize=10, color=DARK)
    ax.set_xlabel("Median views per video", fontsize=10)
    ax.set_title("Median view-count per content type (and % of all videos)\n"
                 "Home-tour median 3,010 views > Listing-or-sale 531 views — 6x gap",
                 loc="left", pad=12)
    ax.set_xlim(0, max(medians) * 1.55)
    fig.tight_layout()
    fig.savefig(FIGS / "content_type_views.png", bbox_inches="tight")
    plt.close(fig)
    print("  ✅ content_type_views.png")


def fig_top_channels(s):
    top = s["top_channels_by_recent_views"][:15]
    names = [c["channel_title"][:24] for c in top][::-1]
    views_m = [c["recent_views_24m"] / 1_000_000 for c in top][::-1]
    subs_m = [c["subscribers"] / 1_000_000 for c in top][::-1]
    fig, ax = plt.subplots(figsize=(10, 7))
    bars = ax.barh(names, views_m, color=PRIMARY, edgecolor="white")
    for bar, v, sub in zip(bars, views_m, subs_m):
        ax.text(v + 0.2, bar.get_y() + bar.get_height() / 2,
                f"{v:.1f}M views  ·  {sub:.2f}M subs",
                va="center", fontsize=9, color=DARK)
    ax.set_xlabel("Recent 16-month total views (millions)", fontsize=10)
    ax.set_title("Top 15 US real-estate YouTube channels by recent 16-month total views\n"
                 "(Erik Van Conover = luxury home-tour creator; Roots Investment = micro-channel viral)",
                 loc="left", pad=12)
    ax.set_xlim(0, max(views_m) * 1.4)
    fig.tight_layout()
    fig.savefig(FIGS / "top_channels.png", bbox_inches="tight")
    plt.close(fig)
    print("  ✅ top_channels.png")


def fig_top_videos(s):
    """Top 10 individual videos"""
    top = s["top_individual_videos"][:10]
    titles = [v["title"][:55] + ("…" if len(v["title"]) > 55 else "") for v in top][::-1]
    views_m = [v["views"] / 1_000_000 for v in top][::-1]
    fig, ax = plt.subplots(figsize=(11, 6.5))
    bars = ax.barh(titles, views_m, color=GREEN, edgecolor="white")
    for bar, v, item in zip(bars, views_m, top[::-1]):
        ax.text(v + 0.15, bar.get_y() + bar.get_height() / 2,
                f"{v:.1f}M  ·  {item['channel_title'][:18]}  ·  {item['type']}",
                va="center", fontsize=9, color=DARK)
    ax.set_xlabel("Views (millions)", fontsize=10)
    ax.set_title("Top 10 individual videos in the dataset\n"
                 "(luxury home tours dominate top-of-funnel viral)",
                 loc="left", pad=12)
    ax.set_xlim(0, max(views_m) * 1.4)
    fig.tight_layout()
    fig.savefig(FIGS / "top_videos.png", bbox_inches="tight")
    plt.close(fig)
    print("  ✅ top_videos.png")


def fig_cadence(s):
    cad = s["fastest_posting_channels"][:12]
    names = [c["channel_title"][:30] for c in cad][::-1]
    rates = [c["videos_per_month"] for c in cad][::-1]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    bars = ax.barh(names, rates, color=ACCENT, edgecolor="white")
    for bar, r in zip(bars, rates):
        ax.text(r + 0.3, bar.get_y() + bar.get_height() / 2, f"{r}/mo",
                va="center", fontsize=10, color=DARK)
    ax.set_xlabel("Videos per month (recent 16-month average)", fontsize=10)
    ax.set_title(f"Highest-posting cadence channels (median across all = {s['median_videos_per_month']}/mo)",
                 loc="left", pad=12)
    ax.set_xlim(0, max(rates) * 1.3)
    fig.tight_layout()
    fig.savefig(FIGS / "posting_cadence.png", bbox_inches="tight")
    plt.close(fig)
    print("  ✅ posting_cadence.png")


def main():
    s = load()
    fig_subscriber_buckets(s)
    fig_content_views_vs_share(s)
    fig_top_channels(s)
    fig_top_videos(s)
    fig_cadence(s)
    print(f"\n→ {FIGS}/")


if __name__ == "__main__":
    main()
