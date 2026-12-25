# Câu lệnh mẫu theo bước SOAR

Các câu lệnh trong thư mục này lấy từ học liệu đi kèm giáo trình *Phân tích kinh doanh — Từ dữ liệu đến quyết định*. Tên tệp được đặt lại theo bước SOAR. Nội dung giữ nguyên theo học liệu, nên vẫn còn các tham chiếu tới tệp của dự án Sáu Phố (sheet `MoTa`, `02-chan-doan.py`…). Các tham chiếu ấy chỉ là ví dụ.

Mỗi tệp có cùng bố cục: **Dùng ở**, **Mục đích**, **Câu lệnh** (chỗ điền trong `[ ]`), **Kết quả kỳ vọng**, **Lưu ý kiểm chứng**.

## Tác tử dùng các tệp này thế nào

1. **Làm thay vai trong câu lệnh.** Đọc phần *Câu lệnh* như quy trình của chính mình. Điền `[ ]` bằng thông tin người dùng đã cho. Làm đúng các việc được đánh số và giữ đúng *quy tắc cho AI* (không bịa cột, không đưa số, không trả lời thay câu hỏi). Đối chiếu kết quả với phần *Kết quả kỳ vọng*.
2. **Giao lại cho người dùng.** Khi người dùng muốn tự chạy với một công cụ AI khác, chép phần *Câu lệnh* đã điền sẵn.
3. **Luôn làm phần Lưu ý kiểm chứng.** Việc nào làm được thì tự làm (chạy mã, đối chiếu tên cột). Việc nào cần người dùng thì nêu rõ.
4. **Ghi nhật ký.** Mỗi lần dùng một câu lệnh là một dòng trong `mau-nhat-ky-dung-ai.md`.

## Danh mục

| Bước | Tệp | Việc |
|---|---|---|
| S | `s-01-dat-cau-hoi-bon-lop.md` | Thu hẹp vấn đề qua 4 lớp; bảng sáu cột; câu hỏi quyết định; tự kiểm |
| S | `s-02-phan-bien-cau-hoi.md` | Phản biện câu hỏi theo 6 điểm; liệt kê chỗ hiểu được theo hai cách |
| O | `o-01-kham-pha-du-lieu.md` | Đọc từ điển dữ liệu: đơn vị quan sát, ≤5 chỉ số đầu tiên, 3 chỗ dễ tính sai, so sánh công bằng |
| O | `o-02-ma-lam-sach-co-kiem-tra.md` | Mã làm sạch theo quy tắc, bảng trước–sau, nhật ký dòng bị sửa |
| A · Mô tả | `a1-mo-ta-bang-tai-lap.md` | Bảng mô tả bằng công thức/mã, hai con số kiểm soát, diễn giải ≤80 từ không dùng từ nhân quả |
| A · Chẩn đoán | `a2-chan-doan-gia-thuyet-dau-van-tay.md` | Giả thuyết cạnh tranh, dấu vân tay, nhóm đối chứng |
| A · Chẩn đoán | `a2-chan-doan-phan-bien-ket-luan.md` | Xếp mức kết luận, ≥4 giải thích thay thế kèm phép kiểm, viết lại đúng mức |
| A · Dự đoán | `a3-du-doan-ma-du-bao-cuon.md` | Mã dự báo cuộn có chặn rò rỉ tương lai |
| A · Dự đoán | `a3-du-doan-ra-soat-mo-hinh.md` | Rà mô hình theo 6 điểm: mục tiêu, rò rỉ, chia dữ liệu, mô hình cơ sở, thước đo và hiệu chuẩn, công bằng |
| A · Đề xuất | `a4-de-xuat-lap-mo-hinh-toi-uu.md` | Lập mô hình tối ưu từ mô tả bằng lời, giả định, 3 phép thử hợp lý |
| A · Đề xuất | `a4-de-xuat-phan-bien-mo-hinh.md` | Tìm giả định ngầm và hướng sai lệch (thừa/thiếu, phóng đại/đánh giá thấp) |
| A · Thích ứng | `a5-thich-ung-dac-ta-tac-tu.md` | Đặc tả vận hành tác tử 7 thành phần, 10 tình huống kiểm thử |
| R | `r-01-tom-tat-dieu-hanh.md` | Tóm tắt điều hành ≤350 từ, khuyến nghị đứng đầu |
| R | `r-02-kiem-muc-chac-chan.md` | Kiểm từng câu: nguồn con số, mức kết luận, cách đọc giá trị p, mẫu số của tỷ lệ |
| Mọi bước | `mau-nhat-ky-dung-ai.md` | Nhật ký dùng AI và ba câu hỏi trước khi nộp |
