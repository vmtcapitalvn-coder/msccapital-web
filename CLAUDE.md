# Website MSC Capital (msccapital.vn)

Website team MSC Capital, host trên GitHub Pages (tên miền trong `CNAME`), repo `vmtcapitalvn-coder/msccapital-web`. Trả lời người dùng bằng tiếng Việt.

## Cấu trúc
- **Trang theo thành viên (từ 29/11/2026):** mỗi thành viên MSC một thư mục con, vd `ducxoan/` → msccapital.vn/ducxoan. `index.html` ở gốc hiện chỉ CHUYỂN HƯỚNG về `/ducxoan/` (giữ nguyên `#...`). Thêm thành viên: chép thư mục, sửa nội dung. Trong trang con dùng đường dẫn tuyệt đối (`/assets/…`, `/data/…`); ảnh trong `data/*.json` là đường dẫn từ gốc nên bọc bằng hàm `abs()`.
- `ducxoan/index.html`: toàn bộ giao diện (HTML + CSS + JS trong 1 file). Các mục: header (logo + nút Zalo) → nhận định (video MSC Capital mới nhất; nút "Xem thêm nhận định" mở 7 video trước đó NGAY BÊN CẠNH trên màn ngang — bỏ cột "Mới trên Học Viện MSC" và mục "Chiến lược theo chu kỳ" từ 29/11) → `#bai-hoc` (lưới bài học, sắp theo lượt xem/mới nhất) → `#cach-giao-dich` (1–3 vị thế swing mỗi năm) → `#ket-noi` (khóa học MSC Pro Trend I + liên kết) → footer (miễn trừ trách nhiệm). JS đọc `data/videos.json` rồi dựng nội dung; video Shorts bị lọc bỏ.
- `assets/`: logo MSC (`msc_logo.png`), favicon, apple-touch-icon.
- `covers/`: ảnh bìa riêng, đặt tên theo mã video YouTube (vd `aPYV93omc-Q.jpg`, nhận .jpg/.jpeg/.png/.webp, tỉ lệ 16:9), ưu tiên hơn ảnh YouTube.
- `data/videos.json`, `thumbs/`: do GitHub Actions tự cập nhật mỗi 3 giờ — **KHÔNG sửa tay**.
- `scripts/update_videos.py` + `.github/workflows/update-videos.yml`: lấy video từ RSS 2 kênh YouTube rồi đăng web.
  - MSC Capital (`@MSCcapital668`) = nhận định, chiến lược theo tháng/năm.
  - Học Viện MSC (`@HọcViệnMSC`) = bài học thị trường.
  - Workflow chạy theo lịch (phút 17 mỗi 3 giờ), khi bấm "Run workflow", và mỗi lần push lên `main` — tức là push là web tự đăng lại.
- `scripts/update_posts.py`: lấy bài trên trang Facebook MSC Capital qua Graph API (secret `FB_PAGE_TOKEN` = mã truy cập Trang, quyền `pages_read_engagement`), chọn top 10 bài có ảnh/video nhiều cảm xúc nhất trong 60 ngày, lưu toàn văn vào `data/posts.json` + ảnh vào `fbimg/` (cũng KHÔNG sửa tay). Từ 29/11/2026 trang `ducxoan/` KHÔNG hiện mục bài phân tích Facebook nữa (người dùng bỏ); script vẫn chạy, dữ liệu để dành nếu cần lại (bản giao diện cũ có trong lịch sử git, commit 97a1327).
- `.nojekyll`: để GitHub Pages phục vụ file nguyên trạng.

## Quy tắc
- **Luôn chạy `git pull` trước khi sửa** (bot `msc-bot` tự commit video mới).
- Sửa xong: xem thử bằng `python -m http.server` rồi mở `http://localhost:8000`, sau đó commit + push là web tự đăng lại.
- Màu: navy `#0b1f3f` + vàng `#f7b500` / cam `#f39220` theo logo; giữ nguyên màu logo. Biến màu nằm ở `:root` trong `index.html`.
- Phông: trang `ducxoan/` dùng **toàn bộ Be Vietnam Pro** (tít 700–800) — người dùng chốt 29/11/2026, bỏ Barlow Condensed.
- **Giao diện `ducxoan/` từ 29/11/2026 theo phong cách TradingView** (người dùng duyệt): đầu trang + chân trang nền tối #0a0e17, tít rất to, nút bo tròn (pill), thẻ bo 16px viền #e0e3eb, tiêu đề mục có dấu "›", hàng thẻ trượt ngang có nút mũi tên tròn, tab dạng viên thuốc. Quy tắc cũ "không thẻ bo tròn/gradient" KHÔNG áp cho trang này nữa — từ 29/11 người dùng yêu cầu GRADIENT MƯỢT: nút vàng→cam (`--g-gold`), chữ nhấn tô gradient, nền đầu/cuối trang navy→đen có quầng xanh + vàng, viền thẻ ưu đãi gradient. Thân trang cũng NỀN TỐI gradient (navy→đen, quầng xanh/vàng), thẻ tối viền #222c44 — người dùng chê nền trắng (29/11). Dòng đầu ghi "Duc Xoan - MSC Capital" (không dấu). Thẻ ưu đãi: "Mở tài khoản chứng khoán MBS, tặng khóa học 5 buổi PTKT – do MSC Capital trực tiếp đào tạo." NỀN: MỘT gradient trải dọc cả trang đặt trên `body` (các quầng sáng xanh/vàng theo chiều dọc), các phần KHÔNG tự tô nền riêng để không có đường cắt; đầu trang chỉ phủ thêm `assets/bg/chart-lines.svg` (biểu đồ trong suốt, tự mờ trái/dưới). Các bản `chart-bg-dark.svg`, `chart-bg.svg` (có màu nền) vẽ bằng `python scripts/make_bg.py` — chỉ trang trí, không phải số liệu. Biểu đồ VN-Index nhúng của TradingView KHÔNG dùng được (mã HOSE không cho nhúng).
- Phong cách: kiểu bản tin thị trường. **KHÔNG** dùng emoji, thẻ bo tròn, gradient, chữ nhỏ viết hoa giãn cách — tránh giao diện "trông như AI làm".
- Trang `ducxoan/` (chốt 29/11/2026): đầu trang NGẮN GỌN, chuyên nghiệp — 1 câu tít, 1 câu phụ, nút Vào nhóm Zalo / Nhắn Zalo / Facebook, thẻ nhỏ "Mở tài khoản MBS – tặng khóa Begin". KHÔNG làm mục giới thiệu khóa học dài, KHÔNG ghi "môi giới MBS", tránh giọng bán khóa học (người dùng chê "giống lùa gà"). Nhận định, video, bài viết để phía sau. Liên hệ: nhóm Zalo `zalo.me/g/ux8l6ptfvc6hzdsjsury`, Zalo cá nhân `zalo.me/0869127908` (chỉ để trong nút, KHÔNG in số), Facebook `facebook.com/DXchungkhoan`, mở TK MBS `mbs.com.vn/mo-tai-khoan/?broker=TUUV`. Logo ở `assets/icons/` (zalo.png, facebook.png, tiktok.png do người dùng gửi; youtube.svg; mbs-logo.png). Nhãn liên hệ: "Nhóm chia sẻ góc nhìn về thị trường" (logo Zalo), "Nhắn tin trực tiếp" (logo Zalo), "Facebook Duc Xoan MSC Capital", "TikTok Duc Xoan MSC Capital" (tiktok.com/@ducxoanchungkhoan), "YouTube Học Viện MSC", "YouTube MSC Capital".
- Không bịa số liệu, kết quả đầu tư hay lời chứng thực; luôn giữ đoạn miễn trừ trách nhiệm ở cuối trang.
- Viết tiếng Việt có dấu đầy đủ.
