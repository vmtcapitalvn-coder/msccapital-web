#!/usr/bin/env python3
"""Lay cac bai phan tich tren trang Facebook MSC Capital (qua Graph API),
giu TOP 5 bai nhieu luot cam xuc nhat trong DAYS ngay gan day, tai anh ve fbimg/,
ghi data/posts.json.

Can bien moi truong FB_PAGE_TOKEN (ma truy cap TRANG, quyen pages_read_engagement),
dat trong GitHub: Settings -> Secrets and variables -> Actions -> FB_PAGE_TOKEN.
Khong co ma -> bo qua, giu nguyen data/posts.json cu.
Chay tu dong bang GitHub Actions (.github/workflows/update-videos.yml).
"""
import json, os, sys, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://graph.facebook.com/v23.0"
DAYS = 60               # chi xet bai trong 60 ngay gan day
MIN_CHARS = 200         # bai ngan hon = thong bao/video ngan, khong phai bai phan tich
SCAN = 100              # so bai moi nhat duoc quet
KEEP = 5                # top 5 bai nhieu luot cam xuc nhat (like + yeu thich + haha...)
FB_PAGE = "https://www.facebook.com/profile.php?id=61587599242203"
UA = {"User-Agent": "Mozilla/5.0 (msccapital.vn post updater)"}
VN = timezone(timedelta(hours=7))


def get_json(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        # in loi cua Facebook nhung KHONG in URL (co chua ma truy cap)
        try:
            msg = json.load(e).get("error", {}).get("message", "")
        except Exception:
            msg = ""
        raise RuntimeError(f"HTTP {e.code}: {msg}") from None


def fetch_posts(token):
    fields = ("id,message,created_time,permalink_url,full_picture,"
              "reactions.summary(total_count).limit(0)")
    url = f"{API}/me/posts?" + urllib.parse.urlencode(
        {"fields": fields, "limit": 50, "access_token": token})
    posts = []
    while url and len(posts) < SCAN:
        page = get_json(url)
        posts += page.get("data", [])
        url = page.get("paging", {}).get("next")
    return posts[:SCAN]


def save_image(post_id, src):
    """Anh fbcdn het han sau vai ngay -> tai ve repo."""
    if not src:
        return None
    rel = f"fbimg/{post_id}.jpg"
    path = os.path.join(ROOT, rel)
    if os.path.exists(path):
        return rel
    try:
        req = urllib.request.Request(src, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
        if len(data) > 3000:
            with open(path, "wb") as f:
                f.write(data)
            return rel
    except Exception as e:
        print(f"loi tai anh {post_id}: {e}", file=sys.stderr)
    return None


def split_message(msg):
    """Dong dau = tieu de, phan con lai = doan trich."""
    lines = [l.strip() for l in msg.strip().splitlines() if l.strip()]
    title = lines[0] if lines else ""
    body = " ".join(lines[1:])
    if len(title) > 160:
        title = title[:157].rsplit(" ", 1)[0] + "…"
    if len(body) > 280:
        body = body[:277].rsplit(" ", 1)[0] + "…"
    return title, body


def main():
    token = os.environ.get("FB_PAGE_TOKEN", "").strip()
    if not token:
        print("Chua co FB_PAGE_TOKEN -> bo qua bai Facebook")
        return
    os.makedirs(os.path.join(ROOT, "fbimg"), exist_ok=True)
    out_path = os.path.join(ROOT, "data", "posts.json")
    old = {}
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as f:
            old = json.load(f)

    try:
        raw = fetch_posts(token)
    except Exception as e:
        print(f"[facebook] loi: {e}", file=sys.stderr)
        return  # giu du lieu cu, khong lam hong web

    since = (datetime.now(VN) - timedelta(days=DAYS)).strftime("%Y-%m-%d")
    posts = []
    for p in raw:
        msg = p.get("message") or ""
        reacts = p.get("reactions", {}).get("summary", {}).get("total_count", 0)
        published = (datetime.fromisoformat(p["created_time"].replace("+0000", "+00:00"))
                     .astimezone(VN).strftime("%Y-%m-%d"))
        if published < since or len(msg) < MIN_CHARS:
            continue
        title, body = split_message(msg)
        posts.append({
            "_reacts": reacts,
            "id": p["id"],
            "title": title,
            "excerpt": body,
            "published": published,
            "url": p.get("permalink_url") or FB_PAGE,
            "full_picture": p.get("full_picture"),
        })
    # xep theo luot cam xuc, lay top KEEP (khong luu so luot de tranh commit thua moi 3 gio)
    posts.sort(key=lambda x: x["_reacts"], reverse=True)
    posts = posts[:KEEP]
    for x in posts:
        del x["_reacts"]
        x["image"] = save_image(x["id"], x.pop("full_picture"))
    print(f"[facebook] quet {len(raw)} bai, giu top {len(posts)} trong {DAYS} ngay")

    # don anh khong con dung
    keep = {p["id"] for p in posts}
    idir = os.path.join(ROOT, "fbimg")
    for fn in os.listdir(idir):
        if fn.endswith(".jpg") and fn[:-4] not in keep:
            os.remove(os.path.join(idir, fn))

    result = {"page": FB_PAGE, "days": DAYS, "posts": posts}
    if {k: v for k, v in old.items() if k != "updated"} == result:
        print("Khong co thay doi")
        return
    result["updated"] = datetime.now(VN).strftime("%Y-%m-%d %H:%M")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("Da cap nhat data/posts.json")


if __name__ == "__main__":
    main()
