# Câu lệnh mẫu 1: Đặt câu hỏi theo bốn lớp (bước S của SOAR)

**Dùng ở:** Chương 2, mục “Xác định câu hỏi trong kỷ nguyên trí tuệ nhân tạo tạo sinh”; dự án vận dụng Sáu Phố, mục “Dự án của riêng bạn”.

**Mục đích:** nhờ AI thu hẹp một vấn đề kinh doanh qua bốn lớp câu hỏi (vấn đề kinh doanh, câu hỏi kinh doanh, câu hỏi phân tích, câu hỏi thống kê) trong một khuôn mà con người kiểm tra được từng ô. AI **không** phân tích dữ liệu và **không** đưa số liệu.

## Trước khi chạy

1. Tải dữ liệu và **tự tính** sự kiện ở lớp 1 (thường chỉ cần vài phép đếm, tỷ lệ). Không nhờ AI tạo con số này.
2. Ghi đúng tên các cột của dữ liệu.
3. Viết câu hỏi quyết định trong một câu: *[ai] cần quyết định [điều gì] trước [khi nào], dựa trên [KPI nào], trong [ràng buộc nào]*.

## Câu lệnh

```
VAI TRÒ CỦA AI
Bạn là chuyên gia phân tích kinh doanh, hỗ trợ tôi thực hiện bước S (Specify the
question) của mô hình SOAR. Ở bước này chỉ giúp tôi đặt đúng câu hỏi: KHÔNG phân tích
dữ liệu, KHÔNG đưa ra số liệu hay kết luận.

BỐI CẢNH
Tôi là [VAI TRÒ/CHỨC VỤ] tại [TÊN DOANH NGHIỆP/PHÒNG BAN — nếu là giả định, ghi rõ "giả định"].

LỚP 1) VẤN ĐỀ KINH DOANH — sự kiện đã biết (có số liệu và mốc so sánh)
"[Mô tả hiện tượng có so sánh thời gian hoặc mốc chuẩn. VD: Lợi nhuận quý III giảm 12% so với quý II]"
Nguồn của sự kiện: [tính từ dữ liệu (ghi phép tính) / báo cáo nội bộ / giả định].

QUYẾT ĐỊNH cần đưa ra sau phân tích
"[Ai quyết định điều gì, trước thời điểm nào]"
KPI đánh giá quyết định: [...]
Ràng buộc: [ngân sách, năng lực, thời gian, quy định...]

PHẠM VI phân tích
- Chỉ tập trung vào: [...]
- KHÔNG xét đến: [...]

DỮ LIỆU TÔI ĐANG CÓ
- Tên bộ dữ liệu/nguồn: [...]
- Đơn vị quan sát (mỗi dòng là gì): [...]
- Quy mô và khung thời gian: [...]
- Các cột dữ liệu (ghi đúng tên cột): [...]
- Hạn chế đã biết: [...]

PHẦN A — BỐN LỚP CÂU HỎI (vấn đề kinh doanh -> câu hỏi kinh doanh -> câu hỏi phân tích -> câu hỏi thống kê)
LỚP 2) CÂU HỎI KINH DOANH — đặt 5–7 câu, xếp theo ưu tiên
- Câu hỏi mở, ngôn ngữ quản lý, KHÔNG gắn số liệu; chỉ trong PHẠM VI.
- Ưu tiên = mức ảnh hưởng tới QUYẾT ĐỊNH × khả năng trả lời bằng dữ liệu đang có.
LỚP 3) CÂU HỎI PHÂN TÍCH — tương ứng mỗi câu hỏi kinh doanh
- Gắn cụ thể: đơn vị/phạm vi, kỳ so sánh, chỉ số kèm công thức.
LỚP 4) CÂU HỎI THỐNG KÊ — tương ứng mỗi câu hỏi phân tích
- Trả lời được bằng một phép tính cụ thể trên dữ liệu; ghi (i) các cột dùng, đúng tên;
  (ii) phép tính/kỹ thuật; (iii) đơn vị đo của kết quả.

LOẠI HÌNH CÂU HỎI (thuộc tính của mỗi chuỗi, không phải một lớp)
- Gắn mỗi chuỗi với: Mô tả / Chẩn đoán / Dự đoán / Đề xuất.
- Câu "nếu... thì..." không kèm phương án và tiêu chí chọn là DỰ ĐOÁN, không phải đề xuất.
- Ít nhất một câu phải trả lời trực tiếp QUYẾT ĐỊNH. Không bắt buộc đủ bốn loại hình;
  loại hình nào không cần thì nêu lý do.

PHẦN B — HAI YÊU CẦU BỔ SUNG
1) DỮ LIỆU CẦN THU THẬP THÊM — cho từng câu hỏi thống kê
- Đủ: ghi "Đủ dữ liệu hiện có".
- Chưa đủ: tên trường còn thiếu; nguồn có thể thu thập; mức ưu tiên (Cao/Trung bình/Thấp);
  nếu không thu thập được, đề xuất biến thay thế hoặc giả định có căn cứ và cách kiểm tra độ nhạy.
2) HÀNH ĐỘNG DỰ KIẾN — cho từng câu hỏi kinh doanh
- "Nếu [chỉ số] [>/<] [ngưỡng] thì [hành động A]; ngược lại [hành động B]".
- Chưa biết ngưỡng: ghi ngưỡng là tham số cần xác định và cách xác định.

QUY TẮC CHO AI
- Không bịa trường dữ liệu: chỉ dùng các cột đã liệt kê; mọi trường khác đưa vào cột
  "Dữ liệu cần thu thập thêm".
- Không trả lời các câu hỏi; không đưa số liệu giả định như thể là kết quả.
- Nếu bối cảnh hoặc dữ liệu chưa đủ, nêu điểm thiếu ở đầu câu trả lời, rồi vẫn lập bảng
  với giả định tạm thời được ghi rõ.

TRÌNH BÀY
1. Nhắc lại LỚP 1, sau đó lập bảng 6 cột:
   [Câu hỏi kinh doanh | Câu hỏi phân tích | Câu hỏi thống kê | Loại hình | Dữ liệu cần thu thập thêm | Hành động dự kiến]
2. Dưới bảng: (a) CÂU HỎI QUYẾT ĐỊNH CHỐT trong một câu; (b) tự kiểm tra: số câu theo
   từng loại hình, số câu thống kê "Đủ dữ liệu hiện có", các câu dựa vào giả định;
   (c) mức khả thi của đề tài với dữ liệu hiện có (Cao/Trung bình/Thấp) và lý do.
```

## Kết quả kỳ vọng

Một bảng sáu cột, mỗi dòng đi trọn từ câu hỏi quản lý tới một phép tính trên cột có thật. Xem Chương 2 (bảng hai dòng về khách hàng rời bỏ của một nhà mạng) để hình dung một kết quả tốt.

## Lưu ý kiểm chứng

- Đối chiếu **từng tên cột** với dữ liệu thật; mô hình ngôn ngữ có thể bịa một trường nghe rất hợp lý.
- Thử tính ngay một hai câu hỏi thống kê: nếu không tính được, câu hỏi chưa khả thi.
- Rà các câu được gắn nhãn "Đề xuất": có phương án, tiêu chí và quy tắc chọn không, hay chỉ là "nếu… thì…"?
- Không đưa dữ liệu cá nhân thật vào công cụ AI công cộng.
- Lưu **nhật ký dùng AI**: câu lệnh, phản hồi, những gì giữ/sửa/bỏ và lý do.
