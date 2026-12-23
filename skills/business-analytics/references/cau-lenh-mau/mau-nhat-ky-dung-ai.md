# Mẫu nhật ký dùng AI

**Dùng ở:** Chương 5, mục “AI trong quy trình phân tích” (quy tắc thứ năm); dùng cho mọi dự án phân tích, kể cả dự án riêng làm theo khung của dự án vận dụng Sáu Phố.

**Mục đích:** ghi lại mỗi lần dùng AI trong dự án, để người khác kiểm lại được và để chính bạn biết phần nào của báo cáo do máy đề xuất.

## Bảng nhật ký

Mỗi lần dùng AI là một dòng. Chép bảng này vào bảng tính hoặc tài liệu của dự án.

| Ngày | Bước SOAR | Vai của AI | Công cụ, phiên bản | Câu lệnh (hoặc tên tệp câu lệnh) | Dữ liệu đã đưa cho AI | Kết quả nhận về (tóm tắt) | Giữ / sửa / bỏ | Lý do | Đã kiểm bằng cách nào |
|---|---|---|---|---|---|---|---|---|---|
| | S / O / A / R | Trợ lý thực hiện / Đối tác tư duy / Thành phần của mô hình | | | Chỉ cấu trúc? Dòng mẫu ẩn danh? Dữ liệu thật? | | | | |

## Ví dụ hai dòng

| Ngày | Bước | Vai | Công cụ | Câu lệnh | Dữ liệu đưa cho AI | Kết quả | Giữ/sửa/bỏ | Lý do | Kiểm bằng |
|---|---|---|---|---|---|---|---|---|---|
| 06/10/2026 | O | Trợ lý thực hiện | [tên công cụ, phiên bản] | `chuong-03/prompt/01-ma-lam-sach-co-kiem-tra.md` | Tên cột + 10 dòng mẫu đã ẩn danh | Mã pandas làm sạch | Sửa | Mã đọc ngày theo kiểu tháng/ngày; đã thêm `dayfirst=True` | So tổng doanh thu trước – sau; đọc 20 dòng trong tệp nhật ký |
| 08/10/2026 | A | Đối tác tư duy | [tên công cụ, phiên bản] | `chuong-07/prompt/01-phan-bien-ket-luan-chan-doan.md` | Câu kết luận + bảng kết quả (không có dữ liệu khách hàng) | 5 lời giải thích thay thế | Giữ 3, bỏ 2 | 2 giải thích đã bị loại bởi dữ liệu cùng kỳ năm trước | Chạy phép so sánh cùng kỳ |

## Ba câu hỏi trước khi nộp báo cáo

1. Mọi con số trong báo cáo có tái lập được bằng công thức hoặc mã mà người khác chạy lại được không?
2. Có câu kết luận nào do AI viết mà chưa gắn với một phép phân tích cụ thể không?
3. Có dữ liệu cá nhân nào đã được đưa vào công cụ AI ngoài danh sách công cụ mà tổ chức cho phép không?
