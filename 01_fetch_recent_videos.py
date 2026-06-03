"""
01_fetch_recent_videos.py — 抓每个 channel 最近 30 个视频的详细数据

输入: out/channel_pool.csv(含 uploads_playlist_id)
输出: out/videos.csv

每视频:
  video_id, channel_id, channel_title, title, published_at, duration_iso,
  view_count, like_count, comment_count, definition, content_type_guess
"""

from __future__ import annotations
import csv
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
API_KEY = open(os.path.expanduser("~/.youtube_api_key")).read().strip()
API = "https://www.googleapis.com/youtube/v3"
PER_CHANNEL_VIDEOS = 30


def api_get(endpoint: str, params: dict) -> dict:
    params = {**params, "key": API_KEY}
    qs = urllib.parse.urlencode(params)
    url = f"{API}/{endpoint}?{qs}"
    try:
        with urllib.request.urlopen(url, timeout=25) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")[:300]
        print(f"  [HTTP {e.code}] {endpoint}: {body}", file=sys.stderr)
        return {}
    except Exception as e:
        print(f"  [ERR] {endpoint}: {e}", file=sys.stderr)
        return {}


def list_uploads(playlist_id: str, max_results: int = PER_CHANNEL_VIDEOS) -> list[str]:
    """playlistItems.list → 最近 N 个 video_id."""
    if not playlist_id:
        return []
    video_ids: list[str] = []
    page_token = None
    while len(video_ids) < max_results:
        params = {"part": "contentDetails", "playlistId": playlist_id,
                  "maxResults": min(50, max_results - len(video_ids))}
        if page_token:
            params["pageToken"] = page_token
        data = api_get("playlistItems", params)
        for it in data.get("items", []):
            vid = it.get("contentDetails", {}).get("videoId")
            if vid:
                video_ids.append(vid)
        page_token = data.get("nextPageToken")
        if not page_token:
            break
    return video_ids[:max_results]


def videos_detail(video_ids: list[str]) -> list[dict]:
    """videos.list 拿 statistics + contentDetails."""
    out: list[dict] = []
    for i in range(0, len(video_ids), 50):
        batch = video_ids[i:i + 50]
        data = api_get("videos", {
            "part": "snippet,statistics,contentDetails",
            "id": ",".join(batch),
        })
        out.extend(data.get("items", []))
        time.sleep(0.1)
    return out


# DTC content type 分类(优先级从上往下,首个 match 即返回)
TYPE_KEYWORDS = [
    ("case_study",        re.compile(r"\b(?:how (?:i|we) (?:built|made|scaled|hit|grew|got)|from \$?\d|to \$?\d+\s*[mk]\b|million dollar|7[-\s]?figure|8[-\s]?figure|6[-\s]?figure|success story|the story of)\b", re.I)),
    ("ads_meta",          re.compile(r"\b(?:facebook ads?|fb ads?|meta ads?|instagram ads?|ig ads?|advantage\+|advantage plus|cbo|abo)\b", re.I)),
    ("ads_tiktok",        re.compile(r"\b(?:tiktok ads?|tiktok shop|tiktok organic|spark ads?|ugc ads?)\b", re.I)),
    ("ads_google",        re.compile(r"\b(?:google ads?|google shopping|pmax|performance max|youtube ads?)\b", re.I)),
    ("email_retention",   re.compile(r"\b(?:klaviyo|email marketing|sms marketing|postscript|attentive|retention|abandoned cart|email flow|welcome flow)\b", re.I)),
    ("shopify_setup",     re.compile(r"\b(?:shopify (?:store|theme|setup|tutorial|app|plus)|how to set up shopify|build a shopify|shopify for beginners)\b", re.I)),
    ("product_sourcing",  re.compile(r"\b(?:alibaba|aliexpress|supplier|sourcing|manufacturer|product idea|niche|winning product|product research)\b", re.I)),
    ("branding_creative", re.compile(r"\b(?:branding|brand identity|packaging design|logo design|landing page|product page|creative strategy)\b", re.I)),
    ("metrics_finance",   re.compile(r"\b(?:cac\b|ltv|aov\b|roas|gross margin|cash flow|p&l|profit margin|unit economics|contribution margin)\b", re.I)),
    ("founder_vlog",      re.compile(r"\b(?:day in the life|vlog|behind the scenes|inside (?:my|our) (?:office|warehouse|business)|q&a|ask me anything)\b", re.I)),
    ("interview_pod",     re.compile(r"\b(?:interview|podcast|sat down with|talks with|on the pod|the (?:founder|ceo) of|episode \d+)\b", re.I)),
    ("news_macro",        re.compile(r"\b(?:tiktok ban|tariff|china tariff|recession|trump|amazon news|shopify (?:news|earnings)|temu|shein)\b", re.I)),
    ("tools_ai",          re.compile(r"\b(?:chatgpt|ai tool|automation|scraper|claude|midjourney|ai for (?:ecom|business|marketing)|n8n|zapier)\b", re.I)),
    ("dropshipping",      re.compile(r"\b(?:drop ?shipping|dropship|print on demand|pod\b|alidropship)\b", re.I)),
    ("amazon_pivot",      re.compile(r"\b(?:amazon (?:fba|seller|to shopify)|amazon fba|fba to shopify|leaving amazon|off amazon)\b", re.I)),
]


def classify_content(title: str, description: str) -> str:
    pool = (title or "") + " " + (description or "")
    for tag, pat in TYPE_KEYWORDS:
        if pat.search(pool):
            return tag
    return "other"


def parse_duration_seconds(iso: str) -> int:
    """ISO 8601 PT#M#S → seconds(简化)。"""
    if not iso:
        return 0
    pat = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
    if not pat:
        return 0
    h = int(pat.group(1) or 0)
    m = int(pat.group(2) or 0)
    s = int(pat.group(3) or 0)
    return h * 3600 + m * 60 + s


def main():
    channels = list(csv.DictReader((OUT / "channel_pool.csv").open(encoding="utf-8")))
    print(f"将处理 {len(channels)} 个 channel,每个抓 {PER_CHANNEL_VIDEOS} 个最近视频")

    out_path = OUT / "videos.csv"
    fp = out_path.open("w", newline="", encoding="utf-8")
    writer = csv.DictWriter(fp, fieldnames=[
        "video_id", "channel_id", "channel_title",
        "title", "published_at", "duration_iso", "duration_sec",
        "view_count", "like_count", "comment_count",
        "definition", "content_type_guess", "description_head",
    ])
    writer.writeheader()

    total_videos = 0
    for i, ch in enumerate(channels, 1):
        cid = ch["channel_id"]
        ctitle = ch["title"]
        upl = ch.get("uploads_playlist_id", "")
        if not upl:
            continue
        ids = list_uploads(upl, PER_CHANNEL_VIDEOS)
        if not ids:
            continue
        details = videos_detail(ids)
        for v in details:
            sn = v["snippet"]
            st = v.get("statistics", {})
            cd = v.get("contentDetails", {})
            dur_iso = cd.get("duration", "")
            row = {
                "video_id": v["id"],
                "channel_id": cid,
                "channel_title": ctitle,
                "title": sn.get("title", "")[:300],
                "published_at": sn.get("publishedAt", "")[:10],
                "duration_iso": dur_iso,
                "duration_sec": parse_duration_seconds(dur_iso),
                "view_count": st.get("viewCount", "0"),
                "like_count": st.get("likeCount", "0"),
                "comment_count": st.get("commentCount", "0"),
                "definition": cd.get("definition", ""),
                "content_type_guess": classify_content(sn.get("title", ""), sn.get("description", "")),
                "description_head": (sn.get("description", "") or "").replace("\n", " ")[:200],
            }
            writer.writerow(row)
            total_videos += 1
        fp.flush()
        if i % 10 == 0 or i == len(channels):
            print(f"  [{i}/{len(channels)}] {ctitle[:30]:<30}  total_videos={total_videos}")
        time.sleep(0.15)

    fp.close()
    print(f"\n✅ {out_path}")
    print(f"   共 {total_videos} 个视频,跨 {len(channels)} 个 channel")


if __name__ == "__main__":
    main()
