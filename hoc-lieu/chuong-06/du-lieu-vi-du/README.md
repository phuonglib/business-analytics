# Dữ liệu ví dụ — Chương 6

Tệp `Du-lieu-vi-du-Chuong-6.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 6, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H5 Muc du lieu` | Hình 6.5 | Tỷ lệ mực-dữ liệu: cùng doanh số 20 ngày, bản bên phải bỏ mực thừa và thêm đúng thông tin còn thiếu. | Vẽ lại bằng biểu đồ cột tối giản: bỏ khung, lưới, màu nền; giữ nhãn trục. |
| `H8 Ban do nhiet` | Hình 6.8 | Bản đồ nhiệt kèm sparkline: màu cho độ lớn, đường cho hướng đi của doanh số cùng cửa hàng ở 16 thành phố. | Chọn vùng số, dùng Conditional Formatting > Color Scales; thêm cột Sparklines > Line ở cột N. |
| `H10 Grogan` | Hình 6.10 | Bảng điều khiển vận hành của tổng đài IT Grogan Oil: năm biểu đồ trên một màn hình, màu nhất quán theo loại sự cố. | Năm khối số ứng với năm ô của bảng điều khiển; dựng lại bảng điều khiển trên một trang tính. |
| `B1 Quy mo chung` | Bảng 6.1 | Báo cáo kết quả kinh doanh quy mô chung của năm công ty, năm 2021 (% doanh thu thuần) | So từng dòng chi phí giữa năm công ty; dòng nào giải thích phần lớn khác biệt biên lợi nhuận? |
| `B3 Thong ke mo ta` | Bảng 6.3 | Thống kê mô tả của hai tập dữ liệu: số bộ LEGO phát hành mỗi năm và thu nhập ròng của công ty bán lẻ | So trung bình với trung vị của từng tập để đoán độ lệch của phân phối. |
| `B4 Bang xoay` | Bảng 6.4 | Bảng xoay 300 nhà hàng ở Los Angeles: số nhà hàng và thời gian chờ trung bình (phút) theo xếp hạng và giá bữa ăn | Tính thời gian chờ trung bình gộp theo từng hàng bằng trung bình có trọng số số nhà hàng, rồi so với trung bình từng ô. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-6.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
