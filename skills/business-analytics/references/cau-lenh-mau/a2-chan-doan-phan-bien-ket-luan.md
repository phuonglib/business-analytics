# Câu lệnh mẫu: Phản biện một kết luận chẩn đoán

**Dùng ở:** Chương 7, mục “Phân tích chẩn đoán trong kỷ nguyên AI”

**Mục đích:** giao cho AI vai người phản biện: xếp mức kết luận theo bằng chứng, nêu lời giải thích thay thế và phép kiểm để loại trừ từng lời giải thích.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn là người phản biện độc lập. Nhiệm vụ của bạn là tìm điểm yếu của kết luận
dưới đây, không phải đồng tình hay viết lại cho hay hơn.

Kết luận cần phản biện. “[câu kết luận]”. Bằng chứng đã có: [liệt kê phép phân tích và
con số, ví dụ: so sánh trước – sau trên một chi nhánh; hệ số tương quan; kết quả kiểm
định]. Dữ liệu đang có nhưng chưa dùng: [ ].

Yêu cầu. (1) Xếp kết luận vào một trong ba mức (liên hệ, đóng góp, nhân quả) theo
bằng chứng đã có, không theo câu chữ. (2) Nêu ít nhất bốn lời giải thích thay thế, mỗi
lời giải thích thuộc một loại: biến gây nhiễu; chiều nhân quả ngược; chọn mẫu hoặc
thay đổi cách đo; mùa vụ hoặc hồi quy về trung bình. (3) Với mỗi lời giải thích, nêu
một phép kiểm làm được trên dữ liệu đã liệt kê để loại trừ nó. (4) Viết lại kết luận ở
đúng mức mà bằng chứng hiện có cho phép.
```

## Kết quả kỳ vọng

Với kết luận giả định “Doanh thu chi nhánh Đà Nẵng giảm 15% trong quý III vì đối thủ mở chương trình khuyến mãi từ tháng 7”, một phản biện tốt xếp nó ở mức liên hệ, vì bằng chứng chỉ là hai sự kiện cùng thời điểm. Nó nêu các khả năng như mùa du lịch kết thúc, một nhân sự chủ chốt nghỉ việc, cách ghi nhận doanh thu thay đổi hay quý II cao bất thường. Nó đề xuất so với cùng kỳ năm trước, so với một chi nhánh không chịu tác động của đối thủ và phân rã theo nhóm sản phẩm. Cuối cùng nó viết lại: “Doanh thu chi nhánh Đà Nẵng giảm 15% trong quý III, cùng thời điểm đối thủ khuyến mãi; chưa tách được phần do khuyến mãi.”

## Lưu ý kiểm chứng

AI không thấy dữ liệu của bạn, nên mọi phép kiểm nó đề xuất phải do bạn chạy. Một phản biện chỉ nêu ý chung chung như “cần thêm dữ liệu” là phản biện yếu, hãy yêu cầu lại.

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
