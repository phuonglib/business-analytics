# Dữ liệu ví dụ — Chương 1

Tệp `Du-lieu-vi-du-Chuong-1.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 1, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H4 Dong xu` | Hình 1.4 | Thí nghiệm 1.000 đồng xu: (a) phân phối tỷ lệ ngày đoán đúng chiều thị trường trong năm 1, tô cam mười đồng xu cao nhất; (b) cũng mười đồng xu ấy trên dữ liệu năm 2. | Sắp xếp giảm dần theo cột Năm 1, lấy mười đồng đầu rồi xem cột Năm 2. Tính trung bình hai cột cho nhóm ấy. |
| `B4 Cat gio cong` | Bảng 1.4 | Bảy cửa hàng bị cắt giờ công: trung bình một buổi tối, trước và sau (số liệu giả định) | Đổi giá trị hóa đơn hoặc tỷ lệ lãi gộp (ô B14) rồi xem mỗi tối còn lãi thêm bao nhiêu. Phần do ít khách tính theo giá trị hóa đơn cũ, phần do mua ít tính theo số hóa đơn mới, nên hai phần cộng đúng bằng mức giảm. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-1.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
