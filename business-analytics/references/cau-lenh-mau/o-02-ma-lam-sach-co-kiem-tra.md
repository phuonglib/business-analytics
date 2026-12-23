# Câu lệnh mẫu: Viết mã làm sạch kèm phép kiểm (bước O)

**Dùng ở:** Chương 3, mục “Thu thập và chuẩn bị dữ liệu với AI”

**Mục đích:** nhờ AI viết mã làm sạch theo đúng các quy tắc do người phân tích đặt ra, kèm phép kiểm trước – sau và nhật ký các dòng bị đụng tới. AI không trực tiếp sửa dữ liệu.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn là kỹ sư dữ liệu. Hãy viết mã Python (pandas) làm sạch một tệp dữ liệu;
không tự phân tích hay kết luận gì về dữ liệu.

Dữ liệu. Tệp [tên tệp], mỗi dòng là [đơn vị quan sát]. Các cột: [tên cột, kiểu dữ
liệu, đơn vị]. Ngày tháng ghi dạng [ngày/tháng/năm]; số thập phân dùng dấu [phẩy];
hàng nghìn ngăn bằng dấu [chấm]. Các cột mã phải đọc dạng văn bản để giữ số 0 ở đầu:
[ví dụ: số điện thoại, mã số thuế, mã đơn vị hành chính]. Mười dòng mẫu đã ẩn danh: [dán].

Quy tắc làm sạch. (1) [ví dụ: chuẩn hóa tên cửa hàng theo danh sách cho trước]; (2) [ví
dụ: dòng thiếu mã khách hàng thì loại]; (3) [ví dụ: số lượng âm là hàng trả lại, giữ
nguyên và gắn cờ]. Không áp dụng quy tắc nào khác; nếu thấy vấn đề ngoài các quy tắc
trên, chỉ liệt kê, không tự sửa.

Đầu ra. In ra trước và sau khi làm sạch: số dòng, tổng [cột tiền], số giá trị thiếu ở
mỗi cột. Ghi mọi dòng bị loại hoặc bị sửa ra tệp [tên tệp nhật ký], kèm cột lý do.
Không điền giá trị thiếu bằng trung bình hay bất kỳ giá trị ước lượng nào, trừ khi quy
tắc yêu cầu.
```

## Kết quả kỳ vọng

Mã chạy được, một bảng so sánh trước – sau và một tệp nhật ký các dòng bị đụng tới. Con số kiểm soát quan trọng nhất là tổng tiền: nếu nó đổi mà không quy tắc nào giải thích được, mã đã làm một việc bạn không yêu cầu.

## Lưu ý kiểm chứng

Mở tệp nhật ký và đọc ít nhất hai mươi dòng bị sửa; chạy mã trên một tệp nhỏ mà bạn đã biết đáp án trước khi chạy trên toàn bộ dữ liệu. Nếu dữ liệu có địa chỉ và kéo dài qua ngày 01/7/2025, đừng để AI tự đổi tên tỉnh, thành cũ sang mới: hãy đưa cho nó bảng đối chiếu bạn đã kiểm và giữ lại cột địa chỉ gốc.

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
