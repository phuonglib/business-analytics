# business-analytics

Skill phân tích kinh doanh trọn vòng **SOAR**: xác định câu hỏi → thu thập dữ liệu → phân tích → báo cáo. Skill dựa trên giáo trình *Phân tích kinh doanh — Từ dữ liệu đến quyết định* (Nguyễn Ngọc Bình Phương, bản V5) và học liệu đi kèm. Dùng chung cho **Claude Code, Codex và Antigravity**.

Skill dẫn tác tử:
- biến một nỗi lo mơ hồ của quản lý thành câu hỏi quyết định và bảng sáu cột;
- chọn đúng loại hình phân tích (mô tả, chẩn đoán, dự đoán, đề xuất, thích ứng) và kết luận đúng mức bằng chứng;
- làm sạch, phân tích bằng các câu lệnh mẫu có phép kiểm, kèm phiếu chặng và sổ giả định;
- dựng dashboard, viết tóm tắt điều hành, kể chuyện bằng dữ liệu;
- tự kiểm từng con số và từng câu kết luận trước khi giao, ghi nhật ký dùng AI.

## Nguồn

| Nguồn | Đóng góp |
|---|---|
| Giáo trình (Ch.1–11) | SOAR, phễu 4 lớp, câu hỏi quyết định, phiếu thiết kế 11 dòng, năm loại hình và giới hạn kết luận, chọn biểu đồ, 7 lỗi thiết kế, dashboard theo cấp, KPI theo chức năng, kể chuyện 4 bước, kiểm tra trung thực |
| Học liệu đi kèm | 14 câu lệnh mẫu theo bước SOAR, mẫu nhật ký dùng AI; dự án Sáu Phố: phiếu chặng, sổ giả định, mốc nộp, bảy lỗi hay gặp, tiêu chí đánh giá, ví dụ mẫu 5 chặng có số thật, mẫu tóm tắt điều hành |
| `dashboard-builder` (affaan-m/ecc) | Bắt đầu từ câu hỏi người vận hành, cắt panel trang trí, bộ panel Grafana/Kafka/Elasticsearch/API |
| `data-storytelling` (wshobson/agents) | Khung câu chuyện, bóc lớp dần, mẫu slide và báo cáo một trang, công thức tiêu đề, cách nói về bất định |

## Cấu trúc

```
business-analytics/
├── SKILL.md                          # quy trình chính Bước 0 → 6 + checklist
├── references/
│   ├── cau-hoi-va-loai-hinh.md       # S: phễu 4 lớp, câu hỏi quyết định, 5 loại hình, mức kết luận
│   ├── quy-trinh-du-an.md            # phiếu chặng, sổ giả định, nhật ký AI, mốc nộp, 7 lỗi, tiêu chí
│   ├── vi-du-sau-pho.md              # ví dụ mẫu 5 chặng với số liệu thật (dữ liệu mô phỏng)
│   ├── chon-bieu-do.md               # chọn biểu đồ/bảng, 7 lỗi, tinh giản, tiêu đề hành động
│   ├── bang-dieu-khien.md            # dashboard 7 bước, KPI theo chức năng, mẫu đặc tả, nền tảng
│   ├── ke-chuyen-du-lieu.md          # tóm tắt điều hành, báo cáo, MBR, slide, câu chuyện
│   ├── kiem-tra-trung-thuc.md        # đối chiếu số, mức kết luận, bẫy AI, khối "Giới hạn"
│   └── cau-lenh-mau/                 # 14 câu lệnh mẫu (s-, o-, a1…a5-, r-) + nhật ký AI
├── demo/                             # demo minh họa trên dự án Sáu Phố (không được cài)
│   ├── README.md
│   ├── bao-cao-mau.md                # sản phẩm tác tử giao, đi đủ Bước 0 → 6
│   ├── dashboard-ch03.html           # dashboard có thanh trượt thử giả định
│   └── tao-dashboard.py              # tự tính lại từ CSV, đối chiếu 7 con số kiểm soát
├── install.ps1
└── README.md
```

## Cài đặt

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Chạy trong thư mục `business-analytics`. Lệnh này chép `SKILL.md` và `references/` (không chép `demo/`) vào các thư mục sau:

| Công cụ | Cấp người dùng | Cấp dự án (`-Project <thư mục>`) |
|---|---|---|
| Claude Code | `%USERPROFILE%\.claude\skills\` | `<dự án>\.claude\skills\` |
| Codex | `%USERPROFILE%\.codex\skills\` và `%USERPROFILE%\.agents\skills\` | `<dự án>\.agents\skills\` |
| Antigravity | `%USERPROFILE%\.gemini\config\skills\` và `%USERPROFILE%\.gemini\antigravity\skills\` | `<dự án>\.agents\skills\` |

Codex và Antigravity đã đổi đường dẫn qua các phiên bản, nên script chép vào cả hai vị trí. Nếu skill hiện hai lần trong công cụ, xóa một bản. Chỉ cài cho một công cụ: thêm `-Target claude`, `-Target codex` hoặc `-Target antigravity`.

Trên macOS hoặc Linux, chép bằng tay, ví dụ cho Claude Code:

```bash
mkdir -p ~/.claude/skills/business-analytics && cp -R SKILL.md references ~/.claude/skills/business-analytics/
```

Trên Claude.ai (web/desktop): nén thư mục (bỏ `demo/`) thành `.zip` rồi tải lên ở Settings → Capabilities → Skills.

Nếu đã cài bản cũ tên `phan-tich-bao-cao-soar`, xóa thư mục đó trong các vị trí trên để tránh hai skill trùng việc.

## Thay đổi ở bản 3.0.0

Cập nhật theo bản V5 của giáo trình:
- dự đoán là ước lượng điều chưa biết, không chỉ điều sẽ xảy ra; thêm bảng câu dễ xếp nhầm và phiếu thiết kế câu hỏi 11 dòng;
- cách đọc giá trị p, cỡ mẫu, khoảng tin cậy và khoảng dự đoán, phần trăm và điểm phần trăm, Tết khi so cùng kỳ, 34 tỉnh thành từ 01/7/2025;
- "chênh lệch kép" đổi tên thành "sai biệt-trong-sai biệt"; thêm phép kiểm xu hướng song song theo từng kỳ và phép thử giả dược;
- sửa ví dụ sai số (lỗi thanh toán iOS, công ty điện máy) và mốc thời gian trong ví dụ Sáu Phố.

## Demo

Xem [`demo/README.md`](demo/README.md). Tóm tắt: từ tin nhắn *"có cửa hàng đi xuống, nhân viên bảo chắc tại mưa"*, skill dẫn tới:
- chẩn đoán bằng dấu vân tay và nhóm đối chứng: ca Trưa CH03 thiếu người, tỷ lệ hủy +18,9 điểm %, thiệt hại 5,03 triệu đồng/tuần;
- một dashboard có thanh trượt thử giả định;
- một tóm tắt điều hành có hạn chót.

Mọi con số đã đối chiếu với học liệu.

## Thử nhanh

- "Sếp bảo doanh số chuỗi dạo này yếu. Tôi nên phân tích gì?"
- "Đây là từ điển dữ liệu của tôi, nên tính chỉ số nào trước?"
- "Vì sao chi nhánh Đà Nẵng giảm 15% quý III?" (skill phải đòi giả thuyết cạnh tranh và nhóm đối chứng)
- "Dựng dashboard Power BI cho giám đốc tài chính, theo dõi theo quý."
- "Viết tóm tắt điều hành từ các kết quả này: [dán]"
- "Rà giúp báo cáo này có kết luận quá tay không: [dán]"
- "Tôi cần làm đồ án phân tích cho môn học, bắt đầu thế nào?"
