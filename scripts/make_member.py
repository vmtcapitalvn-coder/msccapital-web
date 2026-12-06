import json,sys,html
TPL=r'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} · MSC Capital</title>
<meta name="description" content="{name} – thành viên MSC Capital. Các kênh liên hệ và kết nối.">
<meta name="theme-color" content="#0b1220">
<meta property="og:title" content="{name} · MSC Capital">
<meta property="og:description" content="Thành viên MSC Capital. Các kênh liên hệ và kết nối.">
<meta property="og:image" content="https://msccapital.vn/assets/share.png">
<meta property="og:url" content="https://msccapital.vn/{slug}/">
<meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<script>{{let t=null;try{{t=localStorage.getItem('theme')}}catch(e){{}}if(t==='light')document.documentElement.classList.add('light');}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
/* KHUON TRANG LINK THANH VIEN MSC CAPITAL (05/12/2026).
   Them thanh vien: chep thu muc nay, sua khoi DU LIEU o cuoi trang (ten, chuc danh, anh, cac link).
   Mau va chu dong bo voi trang goc + /ducxoan/ (ban v2). */
:root{{--bg:#0b1220;--s1:#0f1829;--s2:#131d31;--line:rgba(255,255,255,.09);--line2:rgba(255,255,255,.16);--ink:#eef1f6;--ink2:#a9b2c2;--mute:#76819a;--acc:#c9a227;--acc-ink:#14110a;--acc-h:#d6b03c;--r:4px}}
html.light{{--bg:#f7f6f2;--s1:#fff;--s2:#efeee9;--line:rgba(13,27,51,.10);--line2:rgba(13,27,51,.18);--ink:#0d1b33;--ink2:#46516a;--mute:#727a8c;--acc:#9c7a0e;--acc-ink:#fff;--acc-h:#876a0b}}
*{{box-sizing:border-box;margin:0;padding:0;min-width:0}}
html{{background:var(--bg)}}
body{{font:400 16px/1.65 "Be Vietnam Pro",system-ui,sans-serif;color:var(--ink);min-height:100vh;-webkit-font-smoothing:antialiased;
  background:url(/assets/bg/dark-lines.svg) center 0/max(100%,1100px) auto no-repeat,radial-gradient(700px 520px at 0% 0%,rgba(41,98,255,.22),transparent 70%),radial-gradient(640px 520px at 100% 4%,rgba(247,181,0,.12),transparent 70%),linear-gradient(180deg,#0c1a36 0,#0b1220 620px)}}
html.light body{{background:url(/assets/bg/light-lines.svg) center 0/max(100%,1100px) auto no-repeat,radial-gradient(700px 520px at 0% 0%,rgba(41,98,255,.12),transparent 70%),radial-gradient(640px 520px at 100% 4%,rgba(247,181,0,.14),transparent 70%),linear-gradient(180deg,#eef2fa 0,#f7f6f2 620px)}}
a{{color:inherit;text-decoration:none;-webkit-touch-callout:default}}
img{{display:block;max-width:100%}}
.w{{max-width:520px;margin:0 auto;padding:20px 20px 40px}}
.tp{{display:flex;align-items:center;justify-content:space-between;height:44px}}
.tp img{{height:22px;width:auto}}
.tg{{width:34px;height:34px;border:1px solid var(--line2);border-radius:var(--r);background:none;color:var(--ink2);display:grid;place-items:center;cursor:pointer}}
.tg svg{{width:17px;height:17px}}.tg .sun{{display:none}}html.light .tg .sun{{display:block}}html.light .tg .moon{{display:none}}
.pf{{text-align:center;padding:40px 0 28px}}
.av{{width:112px;height:112px;margin:0 auto;border-radius:50%;overflow:hidden;border:1px solid var(--line2);background:var(--s2);display:grid;place-items:center;font-size:38px;font-weight:300;color:var(--acc);letter-spacing:-.02em}}
.av img{{width:100%;height:100%;object-fit:cover}}
.pf h1{{font-size:28px;line-height:1.2;font-weight:600;letter-spacing:-.02em;margin-top:20px}}
.pf .rl{{font-size:15.5px;color:var(--ink2);margin-top:6px}}
.pf .bio{{font-size:15.5px;color:var(--ink2);margin-top:14px;line-height:1.6}}
.soc{{display:flex;justify-content:center;gap:12px;margin-top:20px}}
.soc a{{width:34px;height:34px;border-radius:50%;overflow:hidden;opacity:.92}}
.soc a:hover{{opacity:1}}
.soc img{{width:100%;height:100%}}
.ls{{display:grid;gap:12px}}
.bt{{display:flex;align-items:stretch;min-height:58px;border:1px solid var(--line2);border-radius:var(--r);background:color-mix(in srgb,var(--s1) 70%,transparent);font-weight:500;transition:border-color .15s,background .15s}}
.bt .bx{{display:flex;flex-direction:column;justify-content:center;width:100%;padding:10px 18px}}
.bt small{{font-size:13px;font-weight:400;color:var(--mute);margin-top:1px}}
.bt:hover{{border-color:var(--acc)}}
.bt.pri{{background:var(--acc);border-color:var(--acc);color:var(--acc-ink)}}
.bt.pri small{{color:inherit;opacity:.75}}
.bt.pri:hover{{background:var(--acc-h)}}
.hint{{font-size:13px;line-height:1.5;color:var(--mute);margin-top:12px;text-align:center}}
.hint b{{color:var(--ink2);font-weight:500}}
.org{{margin-top:36px;padding-top:24px;border-top:1px solid var(--line)}}
.org h2{{font-size:14px;font-weight:500;color:var(--mute);margin-bottom:12px}}
.ft{{margin-top:36px;font-size:12.5px;line-height:1.6;color:var(--mute);text-align:center}}
.ft a{{border-bottom:1px solid var(--line2)}}
</style>
<!-- Đếm lượt truy cập (GoatCounter) – xem số liệu tại /quan-tri/ -->
<script>window.goatcounter={{path:function(){{return location.pathname}}}}</script>
<script data-goatcounter="https://msccapital.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>
<div class="w">
  <div class="tp">
    <a href="/" aria-label="Trang chủ MSC Capital"><img src="/assets/msc_logo_mark.png" alt="MSC Capital"></a>
    <button class="tg" id="tg" type="button" aria-label="Chuyển giao diện sáng/tối">
      <svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>
      <svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>
    </button>
  </div>
  <div class="pf">
    <div class="av" id="av"></div>
    <h1 id="nm"></h1>
    <p class="rl" id="rl"></p>
    <p class="bio" id="bio"></p>
    <div class="soc" id="soc"></div>
  </div>
  <div class="ls" id="ls"></div>
  <p class="hint">Mở từ TikTok? <b>Nhấn giữ nút 2 giây</b>, rồi chọn mở liên kết. Hoặc dán link <b>msccapital.vn/{slug}</b> lên trình duyệt Google, Safari,...</p>
  <div class="org">
    <h2>MSC Capital</h2>
    <div class="ls">
      <a class="bt" href="https://zalo.me/g/ux8l6ptfvc6hzdsjsury" target="_blank" rel="noopener"><span class="bx">Nhóm chiến lược MSC Capital<small>Nhóm Zalo miễn phí chia sẻ góc nhìn về thị trường</small></span></a>
      <a class="bt" href="/hocvienmsc/"><span class="bx">Học Viện MSC<small>Tặng khóa nhập môn phân tích kỹ thuật khi mở tài khoản</small></span></a>
      <a class="bt" href="/"><span class="bx">Về MSC Capital<small>msccapital.vn</small></span></a>
    </div>
  </div>
  <p class="ft">Nội dung chỉ nhằm mục đích tham khảo và giáo dục, không phải khuyến nghị mua bán chứng khoán. Đầu tư chứng khoán có rủi ro.<br>© 2026 <a href="/">MSC Capital</a> · <a href="/lien-he/">Các thành viên khác</a></p>
</div>
<script>
/* ===== DU LIEU THANH VIEN — chi can sua khoi nay ===== */
const M = {data};
/* ===================================================== */
{{
  const root = document.documentElement, meta = document.querySelector('meta[name=theme-color]');
  const sync = () => meta.setAttribute('content', root.classList.contains('light') ? '#f7f6f2' : '#0b1220'); sync();
  document.getElementById('tg').onclick = () => {{ const l = root.classList.toggle('light'); try {{ localStorage.setItem('theme', l ? 'light' : 'dark'); }} catch (e) {{}} sync(); }};
  const esc = s => String(s).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
  const $ = id => document.getElementById(id);
  $('av').innerHTML = M.photo ? `<img src="${{esc(M.photo)}}" alt="${{esc(M.name)}}">` : esc(M.initials || M.name.split(' ').map(w => w[0]).join('').slice(-2));
  $('nm').textContent = M.name + ' · MSC Capital';
  $('rl').textContent = M.role || '';
  if (M.bio) $('bio').textContent = M.bio; else $('bio').remove();
  const ICON = {{ facebook:'tron-facebook.png', youtube:'tron-youtube.png', tiktok:'tron-tiktok.png', zalo:'tron-zalo.png' }};
  const soc = (M.social || []).filter(s => s.url && ICON[s.type]);
  if (soc.length) $('soc').innerHTML = soc.map(s => `<a href="${{esc(s.url)}}" target="_blank" rel="noopener" aria-label="${{esc(s.type)}}"><img src="/assets/icons/${{ICON[s.type]}}" alt=""></a>`).join(''); else $('soc').remove();
  const ls = (M.links || []).filter(l => l.url);
  if (ls.length) $('ls').innerHTML = ls.map((l, i) => `<a class="bt${{i === 0 ? ' pri' : ''}}" href="${{esc(l.url)}}"${{/^https?:/.test(l.url) ? ' target="_blank" rel="noopener"' : ''}}><span class="bx">${{esc(l.label)}}${{l.note ? `<small>${{esc(l.note)}}</small>` : ''}}</span></a>`).join(''); else {{ $('ls').remove(); document.querySelector('.hint').remove(); }}
}}
</script>
</body>
</html>
'''
# Tao trang link cho 1 thanh vien MSC Capital (05/12/2026)
def make(slug,data,out):
    d=json.dumps(data,ensure_ascii=False,indent=2).replace('\n','\n')
    open(out,'w',encoding='utf-8').write(TPL.format(slug=html.escape(slug),name=html.escape(data['name']),data=d))
# Cach dung: python scripts/make_member.py vuthang "Vũ Thắng"
# -> tao vuthang/index.html; sau do sua khoi DU LIEU (const M) trong file: anh, chuc danh, cac link.
if __name__=="__main__":
    slug,name=sys.argv[1],sys.argv[2]
    import os
    os.makedirs(slug,exist_ok=True)
    ini="".join(w[0] for w in name.split())[-2:].upper()
    make(slug,{"name":name,"initials":ini,"role":"Thành viên MSC Capital","photo":"","bio":"",
      "social":[{"type":"facebook","url":""},{"type":"youtube","url":""},{"type":"tiktok","url":""},{"type":"zalo","url":""}],
      "links":[{"label":"Nhắn tin trực tiếp","note":"Zalo","url":""}]},slug+"/index.html")
    print("Da tao",slug+"/index.html")
    # Them trang moi vao bang dem luot truy cap /quan-tri/
    tp="quan-tri/trang.json"
    try:
        ds=json.load(open(tp,encoding="utf-8"))
        if not any(x["path"]=="/"+slug+"/" for x in ds):
            ds.append({"path":"/"+slug+"/","name":name})
            open(tp,"w",encoding="utf-8").write(json.dumps(ds,ensure_ascii=False,indent=2)+"\n")
            print("Da them vao",tp)
    except Exception as e:
        print("Chua them duoc vao",tp,e)
