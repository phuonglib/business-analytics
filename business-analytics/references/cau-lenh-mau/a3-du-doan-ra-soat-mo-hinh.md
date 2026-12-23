# Câu lệnh mẫu: Rà soát một quy trình dựng mô hình dự đoán

**Dùng ở:** Chương 8, mục “Phân tích dự đoán trong kỷ nguyên AI”

**Mục đích:** giao cho AI vai người kiểm tra mô hình: tìm rò rỉ dữ liệu, lỗi định nghĩa biến mục tiêu, lỗi chia dữ liệu, lỗi đánh giá, chênh lệch sai số giữa các nhóm.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn là người kiểm tra mô hình. Hãy tìm lỗi trong quy trình dưới đây; không
cải thiện độ chính xác, không viết lại mô hình.

Bối cảnh. Điều cần dự đoán: [ví dụ: khách vay sẽ trễ hạn trên 30 ngày trong 6 tháng
tới]. Thời điểm dự đoán: [lúc duyệt hồ sơ]. Mô hình dùng để: [quyết định nào]. Tỷ lệ
lớp dương trong dữ liệu: [ ]%. Danh sách biến đầu vào và cách tạo: [ ]. Mã: [dán].

Kiểm theo sáu điểm. (1) Biến mục tiêu có đo đúng điều cần dự đoán không, hay đo một
thứ đã bị chính quyết định cũ cắt bớt? (2) Có biến nào chỉ biết được sau thời điểm dự
đoán không? (3) Dữ liệu có được chia theo thời gian khi bài toán là dự đoán tương lai
không? Các bước chuẩn hóa, điền giá trị thiếu, chọn biến có chỉ dùng tập huấn luyện
không? (4) Có mô hình cơ sở để so không? (5) Thước đo có phù hợp với dữ liệu mất cân
bằng và chi phí sai lầm không? Nếu quyết định dùng thẳng con số xác suất, xác suất ấy
đã được hiệu chuẩn chưa? (6) Sai số có khác nhau giữa các nhóm khách hàng không,
và có biến nào là đại diện cho một đặc điểm không được phép dùng không? Với mỗi điểm:
nêu dòng mã liên quan, mức nghiêm trọng và cách sửa.
```

## Kết quả kỳ vọng

Với một mô hình giả định dự đoán khách vay trễ hạn có biến “số lần nhân viên gọi nhắc nợ”, một rà soát tốt chỉ ra ngay đây là rò rỉ dữ liệu: cuộc gọi nhắc nợ chỉ xảy ra khi khách đã trễ hạn, nên biến này “biết trước” đáp án và làm độ chính xác trên tập kiểm tra cao giả tạo, còn lúc duyệt hồ sơ thật, biến ấy luôn bằng 0. Rà soát tốt cũng hỏi lại: nếu tỷ lệ trễ hạn trong dữ liệu là 3% (con số giả định), độ chính xác 97% có ý nghĩa gì?

## Lưu ý kiểm chứng

Rà soát của AI là một danh sách điểm nghi vấn, không phải giấy chứng nhận mô hình đúng; mỗi điểm phải được tự kiểm trên mã và dữ liệu. Câu lệnh viết mã dự báo cuộn có chặn rò rỉ trong học liệu dự án vận dụng Sáu Phố là ví dụ cho bước AI viết mã.

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
