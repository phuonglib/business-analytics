# Demo: dùng skill `business-analytics` trên dự án Sáu Phố

Demo cho thấy skill đi trọn một vòng SOAR trên dữ liệu **mô phỏng** của chuỗi cà phê giả định Sáu Phố (học liệu đi kèm giáo trình). Nó đi từ tin nhắn mơ hồ của giám đốc vận hành tới một dashboard và một trang tóm tắt điều hành.

| Tệp | Là gì |
|---|---|
| [`bao-cao-mau.md`](bao-cao-mau.md) | Sản phẩm tác tử giao, theo đúng Bước 0 → 6 của skill: bảng sáu cột, dấu vân tay, phiếu chặng, sổ giả định, tóm tắt điều hành, bảng kiểm từng câu, nhật ký AI |
| [`dashboard-ch03.html`](dashboard-ch03.html) | Dashboard cấp phân tích, tự chứa, mở bằng trình duyệt; có thanh trượt thử giả định |
| [`tao-dashboard.py`](tao-dashboard.py) | Script tự tính mọi con số từ CSV, đối chiếu 7 con số kiểm soát với học liệu (lệch thì dừng), rồi ghi dashboard |

## Chạy lại

Cần Python 3.9+ với pandas và numpy. Khi tải cả kho về, script tự đọc dữ liệu ở `hoc-lieu/du-an-sau-pho/du-lieu`. Chạy trong thư mục `skills/business-analytics`:

```bash
python3 demo/tao-dashboard.py
```

Nếu dữ liệu nằm ở chỗ khác, thêm đường dẫn thư mục dữ liệu vào cuối lệnh.

Trên Windows dùng `python` thay cho `python3`.

Kết quả kỳ vọng: bảy dòng `OK` rồi dòng `Đã ghi …dashboard-ch03.html`.

## Thử với tác tử

Sau khi cài skill, mở Claude Code, Codex hoặc Antigravity trong thư mục chứa dữ liệu và gõ:

> Tôi là giám đốc vận hành chuỗi Sáu Phố. Nửa cuối năm có cửa hàng đi xuống mà tôi chưa rõ là cửa hàng nào, nhân viên thì bảo chắc tại mưa. Dữ liệu năm 2025 ở thư mục `du-lieu/`. Giúp tôi tìm ra vấn đề và làm một dashboard cùng một trang tóm tắt để tôi ra quyết định trước kỳ xếp ca tuần 05/01/2026.

Đối chiếu kết quả của tác tử với `bao-cao-mau.md`. Những điểm cần có:
- **Không nhảy vào kết luận "mưa".** Mưa phải được ghi thành một giả thuyết riêng và kiểm bằng dấu vân tay.
- **Không báo động CH05 chỉ vì giảm mạnh nhất.**
- **Dùng nhóm đối chứng**, không chỉ so trước–sau và so từng tháng để kiểm hai nhóm đã đi cùng nhịp.
- **Tóm tắt điều hành:** khuyến nghị đứng đầu, có "Điều có thể sai" và "Cần anh/chị quyết định".
- **Mọi con số tái lập được** và có nhãn "dữ liệu mô phỏng".

Các bộ dữ liệu luyện tập (`hoc-lieu/du-an-sau-pho/du-lieu/luyen-tap/`) dùng để thử từng loại hình riêng, ví dụ:

> Dùng skill business-analytics: với `chien-dich-tiep-thi.csv`, tôi có 500 triệu/tháng cho các kênh. Nên phân bổ thế nào?

Ở câu này, tác tử phải nêu giả định tuyến tính hay bão hòa trước khi tối ưu.
