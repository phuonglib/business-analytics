# Dữ liệu ví dụ — Chương 5

Tệp `Du-lieu-vi-du-Chuong-5.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 5, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H4 Dao sau BI` | Hình 5.4 | Bốn lần đào sâu trên một bảng điều khiển BI: từ con số tổng tới một nguyên nhân khả dĩ, phân tích chẩn đoán diễn ra bên trong công cụ. | Đi từ ô (1) đến ô (4): mỗi bước chọn nhánh lệch nhiều nhất rồi đào tiếp. |
| `H6 Khuyen mai` | Hình 5.6 | Cùng một bảng tính, ba loại mô hình: (a) hai công thức chi phí và điểm hòa vốn; (b) dự đoán của mô hình hồi quy so với doanh số thực tế 16 tuần, dải màu đánh dấu khối bốn tuần của từng mức giá; (c) doanh thu theo giá và giá tối ưu. | Ô (b) của hình. Chạy hồi quy doanh số theo giá, phiếu giảm giá và quảng cáo (Data Analysis > Regression) để tìm lại các hệ số; xem vì sao hệ số giá dương. |
| `H7 Hai mo hinh cau` | Hình 5.7 | Hai mô hình cầu cùng đi qua điểm giá 100 USD, cầu 19.000 nhưng dự báo khác nhau ở mọi mức giá khác. | Hai công thức cùng đi qua điểm giá 100, cầu 19.000; so dự báo cầu ở giá 80 và 90. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-5.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
