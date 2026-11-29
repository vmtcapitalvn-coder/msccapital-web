#!/usr/bin/env python3
"""Lay cac bai phan tich tren trang Facebook MSC Capital (qua Graph API),
giu TOP 10 bai CO ANH HOAC VIDEO nhieu luot cam xuc nhat trong DAYS ngay gan day,
luu toan van (web hien chi tiet ngay tren trang), tai anh ve fbimg/, ghi data/posts.json.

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
KEEP = 10               # top 10 bai nhieu luot cam xuc nhat (like + yeu thich + haha...)
PAGE_ID = "1028103783715218"   # id Trang "MSC Capital" trong Graph API (KHONG phai trang Duc Xoan / Triet Ly Co Ban)
PAGE_NAME = "MSC Capital"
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
              "attachments{media_type,url},"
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
    """Dong dau = tieu de; phan con lai = toan van (giu xuong dong) + doan trich ngan."""
    lines = [l.rstrip() for l in msg.strip().splitlines()]
    title = lines[0].strip() if lines else ""
    body = "\n".join(lines[1:]).strip().lstrip("-—_ \n")
    excerpt = " ".join(l.strip() for l in lines[1:] if l.strip() and set(l.strip()) != {"-"})
    if len(excerpt) > 280:
        excerpt = excerpt[:277].rsplit(" ", 1)[0] + "…"
    return title, body, excerpt


def video_of(p):
    """Bai co video/reel -> tra ve link de nhung trinh phat Facebook."""
    for a in p.get("attachments", {}).get("data", []):
        if "video" in (a.get("media_type") or "").lower():
            return a.get("url") or p.get("permalink_url")
    return None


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

    # "check": ghi lai ma dang doc duoi ten ai + dem bai, de soat loi ma khong can xem log
    check = {}
    try:
        me = get_json(f"{API}/me?" + urllib.parse.urlencode({"fields": "id,name", "access_token": token}))
        check["account"] = f"{me.get('name')} ({me.get('id')})"
        if me.get("id") != PAGE_ID:
            # ma ca nhan -> tu doi sang ma cua Trang (can quyen pages_show_list)
            acc = get_json(f"{API}/me/accounts?" + urllib.parse.urlencode(
                {"fields": "id,name,access_token", "limit": 100, "access_token": token}))
            pages = acc.get("data", [])
            check["pages_seen"] = [f"{x.get('name')} ({x.get('id')})" for x in pages]
            page = next((x for x in pages if x.get("id") == PAGE_ID), None)                 or next((x for x in pages if (x.get("name") or "").strip() == PAGE_NAME), None)
            if not page:
                raise RuntimeError("Ma ca nhan khong thay Trang MSC Capital trong me/accounts")
            token = page["access_token"]
            check["account"] += f" -> Trang {page.get('name')} ({page.get('id')})"
        raw = fetch_posts(token)
    except Exception as e:
        print(f"[facebook] loi: {e}", file=sys.stderr)
        check["error"] = str(e)[:300]
        if old.get("check") != check:  # ghi loi lai, giu nguyen bai cu
            old["check"] = check
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(old, f, ensure_ascii=False, indent=1)
        return

    since = (datetime.now(VN) - timedelta(days=DAYS)).strftime("%Y-%m-%d")
    check.update(scanned=len(raw), in_days=0, long_text=0, with_media=0)
    posts = []
    for p in raw:
        msg = p.get("message") or ""
        reacts = p.get("reactions", {}).get("summary", {}).get("total_count", 0)
        published = (datetime.fromisoformat(p["created_time"].replace("+0000", "+00:00"))
                     .astimezone(VN).strftime("%Y-%m-%d"))
        if published < since:
            continue
        check["in_days"] += 1
        if len(msg) < MIN_CHARS:
            continue  # bai ngan: thong bao, tin nhanh
        check["long_text"] += 1
        if not p.get("full_picture"):
            continue  # chi lay bai phan tich co anh hoac video
        check["with_media"] += 1
        title, body, excerpt = split_message(msg)
        posts.append({
            "_reacts": reacts,
            "id": p["id"],
            "title": title,
            "excerpt": excerpt,
            "body": body,
            "published": published,
            "url": p.get("permalink_url") or FB_PAGE,
            "video": video_of(p),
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

    result = {"page": FB_PAGE, "days": DAYS, "check": check, "posts": posts}
    if {k: v for k, v in old.items() if k != "updated"} == result:
        print("Khong co thay doi")
        return
    result["updated"] = datetime.now(VN).strftime("%Y-%m-%d %H:%M")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    print("Da cap nhat data/posts.json")


if __name__ == "__main__":
    main()
