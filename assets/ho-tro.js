/* NUT HO TRO NOI (06/12/2026) - goc duoi ben phai, bam mo: Nhan Zalo / Goi dien truc tiep.
   Gan vao trang: <script src="/assets/ho-tro.js" data-kieu="truyen" defer></script>
   data-kieu="truyen" = kieu truyen tranh (/hocvienmsc), bo trong = kieu toi vang (/ducxoan).
   Trang co thanh .dock day man hinh (dien thoai) thi nut tu nang len. */
(function () {
  var me = document.currentScript, kieu = (me && me.getAttribute('data-kieu')) || '';
  var d = function (k, v) { return (me && me.getAttribute('data-' + k)) || v; };
  /* Trang thanh vien co the doi lien he: data-zalo, data-nhom, data-tel, data-so (vd /tienphat/) */
  var ZALO = d('zalo', 'https://zalo.me/0869127908'), NHOM = d('nhom', 'https://zalo.me/g/ux8l6ptfvc6hzdsjsury'), TEL = d('tel', 'tel:0869127908'), SO = d('so', '0869 127 908');
  var css = '' +
    '.ht{position:fixed;right:18px;bottom:18px;z-index:60;font-family:"Be Vietnam Pro",system-ui,sans-serif}' +
    '.ht-b{display:flex;align-items:center;gap:8px;height:52px;padding:0 20px 0 16px;border:0;border-radius:999px;background:#f5b400;color:#14110a;font-family:inherit;font-size:15px;font-weight:600;line-height:1;cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.28)}' +
    '.ht-b svg{width:22px;height:22px}' +
    '.ht-p{position:absolute;right:0;bottom:64px;width:260px;background:#fff;color:#14110a;border-radius:14px;box-shadow:0 12px 36px rgba(0,0,0,.3);padding:8px;display:none}' +
    '.ht.on .ht-p{display:block}' +
    '.ht-p p{font-size:13px;color:#6b6f7a;padding:8px 10px 6px}' +
    '.ht-p a{display:flex;align-items:center;gap:12px;padding:10px;border-radius:10px;text-decoration:none;color:inherit}' +
    '.ht-p a:hover{background:#f4f1e8}' +
    '.ht-p a .bx{display:flex;align-items:center;gap:12px;width:100%}' +
    '.ht-p img,.ht-p .ic{width:38px;height:38px;border-radius:50%;flex:none}' +
    '.ht-p .ic{display:grid;place-items:center;background:#16a34a;color:#fff}.ht-p .ic svg{width:19px;height:19px}' +
    '.ht-p b{display:block;font-size:15px;font-weight:600}.ht-p small{display:block;font-size:12.5px;color:#6b6f7a;margin-top:2px}' +
    /* kieu truyen tranh */
    '.ht.truyen .ht-b{border-radius:0;border:2px solid #1b1a17;background:#f2c21b;box-shadow:4px 4px 0 #1b1a17}' +
    '.ht.truyen .ht-p{border-radius:0;border:2px solid #1b1a17;box-shadow:4px 4px 0 #1b1a17;background:#fbf6e8}' +
    '.ht.truyen .ht-p a{border-radius:0}.ht.truyen .ht-p a:hover{background:#f2ead6}' +
    '@media(max-width:640px){.ht{right:12px;bottom:12px}.ht-b{height:48px;padding:0 16px 0 13px;font-size:14px}.ht.cd{bottom:84px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var w = document.createElement('div'); w.className = 'ht' + (kieu ? ' ' + kieu : '');
  w.innerHTML =
    '<div class="ht-p" role="dialog" aria-label="Hỗ trợ">' +
      '<p>Cần hỗ trợ? Chọn cách liên hệ:</p>' +
      '<a href="' + ZALO + '" target="_blank" rel="noopener"><span class="bx"><img src="/assets/icons/tron-zalo.png" alt=""><span><b>Nhắn Zalo</b><small>Trả lời trong giờ làm việc</small></span></span></a>' +
      '<a href="' + NHOM + '" target="_blank" rel="noopener"><span class="bx"><img src="/assets/msc-icon.svg" alt=""><span><b>Tham gia nhóm của chúng tôi</b><small>Nhóm cộng đồng trên Zalo</small></span></span></a>' +
      '<a href="' + TEL + '"><span class="bx"><span class="ic"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg></span><span><b>Gọi điện trực tiếp</b><small>' + SO + '</small></span></span></a>' +
    '</div>' +
    '<button class="ht-b" type="button" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.8 7L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>Hỗ trợ</button>';
  document.body.appendChild(w);
  var b = w.querySelector('.ht-b');
  b.onclick = function (e) { e.stopPropagation(); var on = w.classList.toggle('on'); b.setAttribute('aria-expanded', on); };
  document.addEventListener('click', function (e) { if (!w.contains(e.target)) { w.classList.remove('on'); b.setAttribute('aria-expanded', false); } });
  var dock = document.getElementById('dock');
  if (dock) {
    var up = function () { w.classList.toggle('cd', dock.classList.contains('on') && getComputedStyle(dock).display !== 'none'); };
    new MutationObserver(up).observe(dock, { attributes: true, attributeFilter: ['class'] }); up();
  }
})();
