# Câu lệnh mẫu: Kiểm mức chắc chắn của một bản nháp báo cáo

**Dùng ở:** Chương 10, mục “Trực quan hóa và báo cáo trong kỷ nguyên AI”

**Mục đích:** giao cho AI vai biên tập viên kiểm tra sự thật: đối chiếu từng con số với bảng kết quả và đánh dấu câu nào khẳng định mạnh hơn bằng chứng.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn là biên tập viên kiểm tra sự thật của một báo cáo phân tích. Không viết
lại cho hay hơn; chỉ kiểm.

Đầu vào. Bản nháp: [dán]. Bảng kết quả phân tích mà bản nháp dựa vào: [dán]. Các phép
phân tích đã làm: [ví dụ: so sánh trước – sau; hồi quy; thử nghiệm A/B].

Yêu cầu. Lập bảng, mỗi câu có số liệu hoặc có kết luận là một dòng: câu | con số và vị
trí của nó trong bảng kết quả (ghi “không tìm thấy” nếu không có) | loại hình và mức
kết luận của câu (liên hệ, đóng góp, nhân quả, dự đoán, đề xuất) | đánh giá: đúng mức
/ mạnh hơn bằng chứng / thiếu nguồn / con số lệch | cách viết lại đúng mức. Chú ý các
thay đổi tinh vi: làm tròn khác bảng gốc, đổi đơn vị, đổi kỳ so sánh và từ ngữ nhân
quả như “nhờ”, “do”, “đã giúp”. Với mỗi câu có giá trị p, kiểm xem câu có đọc nó thành
“xác suất giả thuyết đúng” hay thành “tác động lớn” không. Với mỗi tỷ lệ phần trăm, hỏi
phần trăm của tổng nào.
```

## Kết quả kỳ vọng

Câu giả định “Chương trình khách hàng thân thiết đã giúp doanh thu tăng 12%” phải bị đánh dấu “mạnh hơn bằng chứng” nếu bằng chứng chỉ là so sánh trước – sau, vì “đã giúp” là một khẳng định nhân quả. Cách viết lại đúng mức: “Doanh thu tăng 12% trong sáu tháng kể từ khi triển khai chương trình khách hàng thân thiết; phân tích hiện có chưa tách được phần tăng do chương trình.” Nếu bảng gốc (cũng giả định) ghi 11,6% mà bản nháp ghi “gần 12%” thì đúng; nếu ghi “hơn 12%” thì đó là con số lệch.

## Lưu ý kiểm chứng

Bảng kiểm do AI lập giúp không bỏ sót câu nào, nhưng việc đối chiếu con số với bảng gốc vẫn phải tự làm, vì AI kiểm tra cũng có thể đọc nhầm. Câu lệnh viết nháp tóm tắt điều hành có trong học liệu dự án vận dụng Sáu Phố (hoc-lieu/du-an-sau-pho/prompt/05-tom-tat-dieu-hanh.md).

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
