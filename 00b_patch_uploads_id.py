"""00b_patch_uploads_id.py — 补抓 uploads_playlist_id 字段(00 漏了 contentDetails part)"""
import csv, json, os, time, urllib.parse, urllib.request, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
API_KEY = open(os.path.expanduser("~/.youtube_api_key")).read().strip()
API = "https://www.googleapis.com/youtube/v3"


def api_get(endpoint, params):
    params = {**params, "key": API_KEY}
    qs = urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(f"{API}/{endpoint}?{qs}", timeout=25) as r:
            return json.loads(r.read())
    except Exception as e:
        print(f"  [ERR] {e}", file=sys.stderr)
        return {}


def main():
    csv_path = OUT / "channel_pool.csv"
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
    print(f"补抓 {len(rows)} 个 channel 的 uploads_playlist_id...")

    ids = [r["channel_id"] for r in rows]
    upl_map: dict[str, str] = {}
    for i in range(0, len(ids), 50):
        batch = ids[i:i + 50]
        data = api_get("channels", {"part": "contentDetails", "id": ",".join(batch)})
        for item in data.get("items", []):
            cid = item["id"]
            upl = item.get("contentDetails", {}).get("relatedPlaylists", {}).get("uploads", "")
            upl_map[cid] = upl
        time.sleep(0.2)

    # 更新 row
    fixed = 0
    for r in rows:
        upl = upl_map.get(r["channel_id"], "")
        if upl:
            r["uploads_playlist_id"] = upl
            fixed += 1
    print(f"已补 {fixed}/{len(rows)} 条 uploads_playlist_id")

    # 写回
    with csv_path.open("w", newline="", encoding="utf-8") as fp:
        w = csv.DictWriter(fp, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"✅ 已更新 {csv_path}")


if __name__ == "__main__":
    main()
