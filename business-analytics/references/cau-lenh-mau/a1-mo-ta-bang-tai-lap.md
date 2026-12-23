# Câu lệnh mẫu: Bảng mô tả có kiểm tra tái lập

**Dùng ở:** Chương 6, mục “Phân tích mô tả với sự hỗ trợ của AI”

**Mục đích:** nhờ AI viết công thức hoặc mã cho một bảng mô tả, kèm con số kiểm soát để đối chiếu và một đoạn diễn giải không vượt phạm vi mô tả.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn hỗ trợ tôi làm một phân tích mô tả. Bạn viết công thức và mã; tôi tự
chạy. Không tự đưa ra con số nào từ dữ liệu.

Câu hỏi. [ví dụ: doanh thu thuần theo chi nhánh trong quý III so với quý II năm 2025].
Mỗi dòng dữ liệu là [một dòng hóa đơn]. Cấp báo cáo: [chi nhánh × quý]. Định nghĩa:
doanh thu thuần = [tổng thành tiền, trừ đơn hủy và hàng trả lại, chưa gồm thuế giá trị
gia tăng]. Các cột: [tên cột, ý nghĩa, đơn vị].

Yêu cầu. (1) Viết [công thức Excel / mã pandas] tạo bảng chi nhánh × quý gồm doanh thu
thuần, số hóa đơn, giá trị bình quân mỗi hóa đơn và phần trăm thay đổi. (2) Thêm hai
con số kiểm soát: tổng doanh thu thuần toàn công ty mỗi quý và số hóa đơn bị loại vì
hủy hoặc trả lại. (3) Đề xuất một loại biểu đồ và nêu lý do. (4) Sau khi tôi dán bảng
kết quả, viết một đoạn diễn giải không quá 80 từ: chỉ nêu điều đã quan sát; không
dùng các từ “do”, “vì”, “nhờ”, “cho thấy khách hàng…”.
```

## Kết quả kỳ vọng

Công thức hoặc mã, hai con số kiểm soát để đối chiếu với bộ phận kế toán và một đoạn diễn giải, chẳng hạn với số liệu giả định sau: “Doanh thu thuần của chi nhánh Cần Thơ giảm 12% trong quý III so với quý II; số hóa đơn giảm 9%, giá trị bình quân mỗi hóa đơn giảm 3%”. Đó là một câu mô tả đúng mức, đồng thời đã tách sẵn mức giảm thành hai thành phần để phân tích chẩn đoán đi tiếp.

## Lưu ý kiểm chứng

Chạy công thức trên dữ liệu thật và so hai con số kiểm soát với báo cáo kế toán trước khi đọc bất kỳ con số nào khác. Đọc lại định nghĩa doanh thu trong mã, không chỉ trong câu lệnh.

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
