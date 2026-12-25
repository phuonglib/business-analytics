# Dữ liệu ví dụ — Chương 10

Tệp `Du-lieu-vi-du-Chuong-10.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 10, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H3 Nam san pham` | Hình 10.3 | Cùng doanh số năm sản phẩm trong mười hai tháng: bảng số và biểu đồ đường. | Thử tìm xu hướng của sản phẩm D chỉ bằng bảng số, rồi vẽ biểu đồ đường và so. |
| `H6 Tron va thanh` | Hình 10.6 | So diện tích kém hơn so độ dài: cùng năm tỷ trọng, biểu đồ tròn che chênh lệch mà biểu đồ thanh cho thấy ngay. | Vẽ cùng số liệu bằng biểu đồ tròn và biểu đồ thanh; so xem cách nào dễ phân biệt Bắc với Nam. |
| `H7 Amazon` | Hình 10.7 | Cùng số liệu doanh thu và thu nhập ròng của Amazon, 2012–2021, bốn cách vẽ. | Vẽ thu nhập ròng bằng biểu đồ cột và biểu đồ đường; vì sao doanh thu không nên vẽ bằng biểu đồ tròn? |
| `H10 Ba loi dau` | Hình 10.10 | Ba lỗi thiết kế, mỗi lỗi một cặp sai và sửa: hiệu ứng 3D, biểu đồ tròn nhiều lát, hai trục tung khác thang. | Vẽ lại từng khối cho đúng: cột phẳng, thanh xếp hạng, hai biểu đồ chung trục thời gian. |
| `H11 Ba loi sau` | Hình 10.11 | Ba lỗi thiết kế, mỗi lỗi một cặp sai và sửa: bản đồ tô theo tổng, biểu đồ thu nhỏ tự co giãn, màu không an toàn. | Tô bản đồ theo doanh số mỗi nghìn dân thay vì tổng; vẽ biểu đồ thu nhỏ chung một thang; chọn hai màu khác độ sáng. |
| `H15 Bieu do hop` | Hình 10.15 | Biểu đồ hộp của giá trị hóa đơn: hộp là khoảng tứ phân vị, hai râu vẽ đến ngưỡng 1,5 lần IQR, điểm ngoài ngưỡng là ngoại lai. | Kiểm tra ngưỡng trên bằng Q3 + 1,5·IQR; vì sao trung bình lớn hơn trung vị? |
| `H16 Sparkline` | Hình 10.16 | Doanh số máy nén khí theo vùng (trăm đô la): bảng số kèm biểu đồ thu nhỏ. | Chọn B6:M7, Insert > Sparklines > Line, đặt vào cột N. |
| `H14 Thac nuoc` | Hình 10.14 | Biểu đồ thác nước: lợi nhuận giảm từ 12,0 xuống 7,5 tỷ đồng dù doanh thu tăng và cột đỏ đậm chỉ ngay khoản kéo tụt nhiều nhất, chi phí bảo hành, đổi trả. | Chọn A5:B11, Insert > Waterfall, rồi đặt cột cuối làm tổng (Set as total). Khoản nào kéo lợi nhuận xuống nhiều nhất? |
| `VD Kiem con so` | Trong bài | Ba phép kiểm một con số trước khi đưa vào báo cáo | Ở khối (2), đổi tỷ trọng đơn của B thành 85%: con số “85% ca đổi trả” không còn nói lên điều gì. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-10.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
