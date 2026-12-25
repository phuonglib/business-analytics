# Dữ liệu ví dụ — Chương 8

Tệp `Du-lieu-vi-du-Chuong-8.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 8, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H7 kNN` | Hình 8.7 | Độ chính xác ngoài mẫu của k-láng giềng gần nhất theo số láng giềng K: quá ít là quá khớp, quá nhiều là dưới khớp. | Vẽ độ chính xác theo K; vì sao K = 1 và K = 100 đều kém? |
| `H8 ROC Optiva` | Hình 8.8 | Ba ngưỡng cắt của mô hình Optiva là ba điểm trên đường cong ROC. Đường càng sát đường chéo, mô hình càng gần đoán mò. | Vẽ đường ROC; tính diện tích dưới đường bằng quy tắc hình thang (cột D). |
| `H9 Hieu chuan` | Hình 8.9 | Biểu đồ hiệu chuẩn: mô hình A bám đường chéo, mô hình B luôn báo xác suất gấp đôi thực tế dù có thể xếp hạng khách đúng thứ tự. | Vẽ cả hai cột theo xác suất dự đoán, thêm đường chéo 45°. |
| `H11 Khoang` | Hình 8.11 | Cùng một dự đoán điểm, hai khoảng: khoảng tin cậy cho giá trị trung bình hẹp, khoảng dự đoán cho một chuyến cụ thể rộng gần gấp chín. | Vì sao khoảng dự đoán rộng hơn khoảng tin cậy dù cùng một dự đoán điểm? |
| `H13 Armand` | Hình 8.13 | Doanh thu quý của mười nhà hàng theo số sinh viên của trường bên cạnh và đường hồi quy dùng để dự báo cho địa điểm mới. | Tìm lại phương trình hồi quy bằng SLOPE, INTERCEPT; dự đoán doanh số cho quán gần trường 16 nghìn sinh viên. |
| `H15 Xang nhay muc` | Hình 8.15 | Bốn cách dự báo một tuần trước khi chuỗi doanh số xăng nhảy mức: dự báo ngây thơ đuổi kịp sau một tuần, trung bình mọi tuần trước gần như không đuổi kịp. | Tính dự báo trung bình trượt 3 tuần và làm mượt hàm mũ α = 0,2; xem hai cách bắt kịp mức mới sau tuần 12 nhanh chậm ra sao. |
| `H16 Bien gia mua vu` | Hình 8.16 | Hồi quy với biến giả mùa vụ: bốn đường song song, mỗi quý một đường, cùng độ dốc xu hướng; hình thoi là dự báo năm thứ năm. | Chạy hồi quy doanh số theo thời gian và ba biến giả quý (quý 4 làm mốc). |
| `B6 Do phuc tap` | Bảng 8.6 | Ba kết quả về độ phức tạp của mô hình phân loại | Đọc theo từng dòng: độ phức tạp tăng thì sai số trên mẫu kiểm tra đổi ra sao? |
| `B7 Z-score Apple` | Bảng 8.7 | Z-score Altman của Apple năm 1997 | Nhân từng tỷ số với hệ số rồi cộng lại để tìm lại Z-score; so với ngưỡng 1,81 và 2,99. |
| `B3 Optiva` | Bảng 8.3 | Ma trận nhầm lẫn của mô hình dự đoán vỡ nợ Optiva trên 12.958 khách | Đổi số khách vỡ nợ thành gấp mười (giữ độ nhạy và độ đặc hiệu) để thấy độ chuẩn xác tăng theo tỷ lệ cơ sở. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-8.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
