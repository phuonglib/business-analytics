# Dữ liệu ví dụ — Chương 4

Tệp `Du-lieu-vi-du-Chuong-4.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 4, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H3 Gia nha` | Hình 4.3 | Mười hai giá nhà: (a) biểu đồ hộp với hàng rào trên và một ngoại lai; (b) trung bình và trung vị trước và sau khi căn đắt nhất được thay bằng một biệt thự 1,5 triệu USD. | Đổi giá căn đắt nhất thành 1.500.000 và xem trung bình, trung vị thay đổi ra sao. |
| `H6 So khoang chia` | Hình 4.6 | Cùng 30 quan sát tuổi khi mất, ba cách chia khoảng, ba hình dạng. Cột cam là khoảng đông nhất. | Vẽ ba tổ chức đồ cạnh nhau; chỉ ra khoảng trống ở cách chia 8 khoảng là thật hay do cách chia. |
| `H8 Phan phoi mau` | Hình 4.8 | Phân phối mẫu và khoảng tin cậy: (a) 500 trung bình mẫu với n = 30 và n = 100 cùng tụ quanh tham số, cỡ mẫu lớn hơn thì hẹp hơn; (b) 25 khoảng tin cậy 95% từ 25 mẫu, khoảng màu cam không chứa tham số. | So độ lệch chuẩn của hai cột với σ/√n; vẽ tổ chức đồ hai cột trên cùng một trục. |
| `H11 Tuong quan` | Hình 4.11 | Hệ số tương quan chỉ đo phần quan hệ thẳng: (a) nước đóng chai theo nhiệt độ, r = 0,93; (b) hóa đơn điện theo nhiệt độ, quan hệ chữ U rõ rệt nhưng r = 0,01. | Tính r cho từng cặp cột; vẽ biểu đồ tán xạ cặp thứ hai để thấy r nhỏ không có nghĩa là không có liên hệ. Cặp (b) đọc gần đúng từ biểu đồ nên r ra khoảng 0,03 thay vì 0,01 của số liệu gốc. |
| `B3 Loi suat quy` | Bảng 4.3 | Lợi suất mười năm của một quỹ: trung bình cộng 5,04% nhưng tăng trưởng thực chỉ 2,9% mỗi năm | Tính trung bình cộng và trung bình nhân (GEOMEAN của 1 + lợi suất) để thấy vì sao hai con số khác nhau. |
| `B8 Ghep cap` | Bảng 4.8 | Kiểm định ghép cặp và kiểm định độc lập trên cùng điểm của 60 công nhân | So sai số chuẩn và thống kê t của hai cách kiểm định; giải thích vì sao ghép cặp cho t lớn hơn. |
| `B9 Gia tri p co mau` | Bảng 4.9 | Cùng một khác biệt 0,1 giây, giá trị p thay đổi theo cỡ mẫu | Đổi khác biệt (ô B12) hoặc thêm cỡ mẫu khác. Khác biệt 0,1 giây không đổi mà giá trị p đổi hẳn khi n tăng. |
| `VD Co mau` | Trong bài | Tính cỡ mẫu cho khảo sát và thử nghiệm A/B; rủi ro khi chạy nhiều kiểm định | Đổi biên sai số từ 0,05 xuống 0,03 rồi 0,01. Ở khối (2), giảm khác biệt cần thấy còn một nửa thì số người tăng gấp mấy lần? |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-4.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
