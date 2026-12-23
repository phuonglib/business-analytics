# Câu lệnh mẫu: Soạn bản đặc tả vận hành cho một tác tử phân tích

**Dùng ở:** Chương 11, mục “Đưa AI tác tử vào một quy trình phân tích”

**Mục đích:** nhờ AI soạn nháp bảy thành phần của bản đặc tả vận hành (nhiệm vụ, quyền, ngưỡng tự thực thi, ngưỡng dừng, nhật ký, bộ kiểm thử, giám sát) và chỉ ra rủi ro của từng quyền.

## Câu lệnh

Điền thông tin của bạn vào các chỗ trong ngoặc vuông.

```
Vai trò. Bạn giúp tôi soạn bản đặc tả vận hành cho một tác tử AI sẽ tự chạy một quy
trình phân tích. Bạn soạn nháp và chỉ ra rủi ro; các ngưỡng cuối cùng do tôi quyết
định.

Quy trình. [ví dụ: mỗi sáng thứ Hai, đọc doanh số tuần trước của 40 cửa hàng, dự báo
tuần tới, đề xuất lượng hàng đặt cho từng cửa hàng]. Công cụ mà tác tử được nối: [cơ
sở dữ liệu, công cụ chạy mã, email]. Người phụ trách: [ ]. Hậu quả của một đề xuất
sai: [ ].

Yêu cầu. (1) Soạn bảng bảy thành phần: nhiệm vụ, công cụ và quyền, ngưỡng tự thực thi,
ngưỡng dừng, nhật ký, bộ kiểm thử, giám sát sau triển khai. (2) Với mỗi quyền đọc hoặc
ghi, nêu điều xấu nhất có thể xảy ra nếu tác tử dùng sai quyền đó. (3) Đề xuất mười
tình huống kiểm thử, trong đó ít nhất ba tình huống dữ liệu đầu vào bất thường và một
tình huống dữ liệu bên ngoài có chứa câu lệnh lạ. (4) Nêu những quyết định trong bản
đặc tả mà chỉ người phụ trách mới được chốt.
```

## Kết quả kỳ vọng

Một bảng bảy dòng, một danh sách rủi ro theo từng quyền, mười tình huống kiểm thử và danh sách những điều bạn phải tự chốt. Với quy trình đặt hàng cho 40 cửa hàng ở ví dụ trên, một bản nháp tốt tách quyền đọc doanh số khỏi quyền gửi đơn đặt hàng, để quyền thứ hai chờ người duyệt trong giai đoạn đầu, đồng thời có tình huống “một cửa hàng gửi doanh số bằng 0 vì mất mạng” trong bộ kiểm thử. Bản nháp trao mọi quyền cho tác tử ngay từ đầu là bản nháp phải trả lại.

## Lưu ý kiểm chứng

Bản đặc tả do AI soạn thường đặt ngưỡng rất hợp lý trên giấy nhưng chưa được thử trên dữ liệu của bạn. Cho tác tử chạy song song với quy trình cũ trong vài kỳ trước khi giao quyền thật. Dự án vận dụng Sáu Phố có một ví dụ: phép kiểm chứng ngược 11 tuần ở Chặng 5.

- Ghi lần dùng câu lệnh này vào nhật ký dùng AI (mẫu: `hoc-lieu/chuong-05/mau-nhat-ky-dung-ai.md`).
- Không dán dữ liệu cá nhân thật vào công cụ AI công cộng. Chỉ dùng vài dòng mẫu đã ẩn danh.
