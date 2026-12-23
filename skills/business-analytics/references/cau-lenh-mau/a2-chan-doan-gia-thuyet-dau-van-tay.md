# Prompt 02 — Liệt kê giả thuyết cạnh tranh và "dấu vân tay" của từng giả thuyết

**Dùng ở:** Dự án vận dụng Sáu Phố, Chặng 2 – Chẩn đoán.

**Mục đích:** trước khi nhìn số, buộc mình (và AI) nói ra *mỗi giả thuyết sẽ để
lại dấu vết gì trên dữ liệu*. Một giả thuyết không chỉ ra được dấu vết nào thì
không kiểm định được.

## Prompt

```
Tôi đang chẩn đoán một hiện tượng kinh doanh. Hãy đóng vai người phản biện.

HIỆN TƯỢNG: [mô tả bằng số, ví dụ: doanh thu bình quân mỗi ngày của cửa hàng CH03
giảm 3,9% trong quý III so với nửa đầu năm, trong khi bốn cửa hàng khác tăng]
DỮ LIỆU TÔI CÓ: [liệt kê bảng và cột, ví dụ: bảng ca làm việc theo cửa hàng × ngày × ca
có số nhân viên, ly bán, đơn đặt, đơn hủy, thời gian pha; bảng thời tiết theo ngày;
bảng từng đơn ứng dụng của CH03 có thời gian chờ]
CÁC GIẢ THUYẾT TÔI ĐÃ NGHĨ RA: [ví dụ: mưa; nhu cầu giảm vì đối thủ; thiếu người]

Hãy:
1. Bổ sung tối đa 3 giả thuyết khác đáng xét mà tôi bỏ sót.
2. Với MỖI giả thuyết, viết "dấu vân tay": nếu giả thuyết đúng thì trên dữ liệu
   phải thấy điều gì, ở ca nào, ở cửa hàng nào, từ khi nào và điều gì KHÔNG được
   xảy ra.
3. Đề xuất một phép so sánh có nhóm đối chứng để tách phần thay đổi riêng của CH03
   khỏi phần thay đổi chung của thị trường. Nói rõ nên chọn cửa hàng nào làm đối
   chứng và cửa hàng nào nên loại, vì sao.
4. Nêu một cách khiến phép so sánh ở bước 3 cho kết luận sai.

Trình bày bước 2 thành bảng: Giả thuyết | Dấu vân tay dự kiến | Dữ liệu dùng để kiểm.
```

## Kết quả kỳ vọng

- Giả thuyết **mưa** dự báo ca Chiều và Tối chịu ảnh hưởng, ở mọi cửa hàng, từ mùa
  mưa, không riêng ca Trưa của một cửa hàng.
- Giả thuyết **nhu cầu giảm** dự báo số đơn *đặt* giảm, không chỉ số đơn *giao*.
- Giả thuyết **thiếu người** dự báo: số nhân viên ca Trưa giảm đúng từ một ngày cụ
  thể, mức tải và thời gian pha tăng theo, tỷ lệ hủy tăng ở đúng ca đó.
- Bước 3 nên loại CH05 (nghỉ hè tháng 7–8) khỏi nhóm đối chứng.

## Lưu ý kiểm chứng

- AI có thể "chọn hộ" giả thuyết đúng bằng giọng rất tự tin. Đừng nhận kết luận;
  chỉ nhận **danh sách dấu vân tay**, rồi tự kiểm từng dấu bằng `02-chan-doan.py`
  hoặc sheet `ChanDoan`.
- Kiểm tra xem dấu vân tay AI viết có loại trừ được nhau không. Nếu hai giả thuyết
  có cùng dấu vân tay thì dữ liệu hiện có không phân biệt được chúng. Ghi rõ điều
  đó trong báo cáo.
