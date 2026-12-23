# Câu lệnh mẫu: Lập mô hình tối ưu từ mô tả bằng lời

**Dùng ở:** Chương 9, mục “Phân tích đề xuất trong kỷ nguyên AI”

**Mục đích:** nhờ AI chuyển một quyết định kinh doanh thành mô hình tối ưu (biến, mục tiêu, ràng buộc, giả định, phép thử hợp lý) trước khi viết mã.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn giúp tôi chuyển một quyết định kinh doanh thành mô hình tối ưu. Không đưa
ra khuyến nghị cuối cùng.

Quyết định. [ví dụ: phân bổ ngân sách quảng cáo 500 triệu đồng mỗi tháng cho bốn
kênh]. Mục tiêu: [ví dụ: tối đa hóa doanh thu kỳ vọng]. Ràng buộc cứng: [ví dụ: mỗi
kênh tối thiểu 50 triệu đồng theo hợp đồng; tổng không vượt 500 triệu đồng]. Ràng buộc
mềm: [ ]. Dữ liệu đã có: [ví dụ: doanh thu và chi phí theo kênh trong 12 tháng qua].

Yêu cầu. (1) Trình bày mô hình thành bảng: biến quyết định; hàm mục tiêu; từng ràng
buộc kèm ý nghĩa và đơn vị. (2) Liệt kê mọi giả định bạn tự thêm, nhất là dạng quan hệ
giữa chi phí và kết quả (tuyến tính hay bão hòa) và các đầu vào ngẫu nhiên. (3) Đề
xuất ba phép thử hợp lý cho mô hình, mỗi phép thử ghi rõ kết quả đúng phải như thế
nào. (4) Viết mã [Solver / Python] cho mô hình và nói rõ phương pháp giải có bảo đảm
tìm được phương án tốt nhất không, hay chỉ cho một phương án đủ tốt. (5) Nêu những yếu tố của quyết định
không nằm trong mô hình.
```

## Kết quả kỳ vọng

Với bài toán ngân sách quảng cáo giả định ở trên, kết quả tốt phải nêu ra giả định quan trọng nhất: doanh thu tăng theo chi phí kiểu bão hòa, chẳng hạn theo căn bậc hai của chi phí, hay kiểu tuyến tính. Nếu AI ngầm giả định tuyến tính, lời giải sẽ dồn mọi đồng vượt mức tối thiểu vào kênh có tỷ suất cao nhất; một phép thử hợp lý như “nhân đôi ngân sách thì doanh thu có nhân đôi không?” làm lộ ngay giả định ấy. Phần “yếu tố ngoài mô hình” nên nêu được những thứ như nhận diện thương hiệu dài hạn hay rủi ro phụ thuộc vào một kênh. Bộ dữ liệu luyện tập về chiến dịch tiếp thị của dự án vận dụng Sáu Phố cho phép thử đúng tình huống này.

## Lưu ý kiểm chứng

Mã tối ưu chạy được chưa chắc giải đúng bài toán. Kiểm lời giải có thỏa từng ràng buộc không; với bài toán phi tuyến, thử nhiều điểm xuất phát vì bộ giải có thể dừng ở nghiệm cục bộ. Nếu mã dùng một quy tắc kinh nghiệm hay một thuật toán tìm kiếm, hãy gọi kết quả là “phương án tốt nhất tìm được”, đừng gọi là “tối ưu”.

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
