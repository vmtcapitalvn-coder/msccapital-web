#!/usr/bin/env python3
"""Lay danh sach video moi nhat cua 2 kenh YouTube MSC (qua RSS),
tai anh bia ve thu muc thumbs/, ghi data/videos.json.

Anh bia rieng: dat file vao covers/<videoId>.jpg (hoac .png/.webp)
-> web se dung anh do thay cho anh bia YouTube.
Chay tu dong bang GitHub Actions (.github/workflows/update-videos.yml).
"""
import json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANNELS = {
    "capital": {
        "id": "UCCEsOKFiv8Sfsm987pvfnOQ",
        "name": "MSC Capital",
        "url": "https://www.youtube.com/@MSCcapital668",
    },
    "hocvien": {
        "id": "UC0PfODkbilmEgyQegCIcB_Q",
        "name": "Học Viện MSC",
        "url": "https://www.youtube.com/@H%E1%BB%8DcVi%E1%BB%87nMSC",
    },
}
NS = {
    "a": "http://www.w3.org/2005/Atom",
    "yt": "http://www.youtube.com/xml/schemas/2015",
    "media": "http://search.yahoo.com/mrss/",
}
UA = {"User-Agent": "Mozilla/5.0 (msccapital.vn video updater)"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()


def clean_title(t, key):
    t = re.sub(r"\s*\|\s*Học viện MSC\s*$", "", t, flags=re.I).strip()
    if key == "capital":
        # "03/11/2026 | ABC" -> "ABC"
        t = re.sub(r"^\d{1,2}/\d{1,2}/\d{4}\s*\|?\s*", "", t).strip()
    return t


def cover_for(vid):
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = f"covers/{vid}.{ext}"
        if os.path.exists(os.path.join(ROOT, p)):
            return p
    return None


def fetch_thumb(vid):
    rel = f"thumbs/{vid}.jpg"
    path = os.path.join(ROOT, rel)
    if os.path.exists(path):
        return rel
    for q in ("maxresdefault", "sddefault", "hqdefault"):
        try:
            st, data = get(f"https://i.ytimg.com/vi/{vid}/{q}.jpg")
            if st == 200 and len(data) > 3000:
                with open(path, "wb") as f:
                    f.write(data)
                return rel
        except Exception:
            continue
    return f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"


def main():
    os.makedirs(os.path.join(ROOT, "thumbs"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    out_path = os.path.join(ROOT, "data", "videos.json")
    old = {}
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as f:
            old = json.load(f)

    result = {"channels": {}}
    keep = set()
    for key, ch in CHANNELS.items():
        try:
            _, xml = get(f"https://www.youtube.com/feeds/videos.xml?channel_id={ch['id']}")
            root = ET.fromstring(xml)
        except Exception as e:
            print(f"[{key}] loi tai RSS: {e}", file=sys.stderr)
            if key in old.get("channels", {}):
                result["channels"][key] = old["channels"][key]
                keep.update(v["id"] for v in old["channels"][key]["videos"])
            continue
        videos = []
        for e in root.findall("a:entry", NS):
            vid = e.find("yt:videoId", NS).text
            title = e.find("a:title", NS).text or ""
            link = e.find("a:link", NS).get("href")
            stats = e.find("media:group/media:community/media:statistics", NS)
            views = int(stats.get("views")) if stats is not None else 0
            if views == 0 and "trực tiếp" in title.lower():
                continue  # bo cac buoi live da len lich/khong co noi dung
            thumb = cover_for(vid) or fetch_thumb(vid)
            keep.add(vid)
            videos.append({
                "id": vid,
                "title": clean_title(title, key),
                "published": e.find("a:published", NS).text[:10],
                "views": views,
                "short": "/shorts/" in link,
                "url": link,
                "thumb": thumb,
            })
        result["channels"][key] = {**ch, "videos": videos}
        print(f"[{key}] {len(videos)} video")

    # don anh bia cu khong con dung
    tdir = os.path.join(ROOT, "thumbs")
    for fn in os.listdir(tdir):
        if fn.endswith(".jpg") and fn[:-4] not in keep:
            os.remove(os.path.join(tdir, fn))

    # chi ghi lai khi noi dung thay doi (tranh commit thua)
    same = {k: v for k, v in old.items() if k != "updated"} == result
    if same:
        print("Khong co thay doi")
        return
    vn = timezone(timedelta(hours=7))
    result["updated"] = datetime.now(vn).strftime("%Y-%m-%d %H:%M")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("Da cap nhat data/videos.json")


if __name__ == "__main__":
    main()
