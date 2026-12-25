# Dữ liệu ví dụ — Chương 9

Tệp `Du-lieu-vi-du-Chuong-9.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 9, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H3 Nowlin` | Hình 9.3 | Tự sản xuất hay thuê ngoài: hai đường tổng chi phí theo lượng cầu cắt nhau tại điểm hòa vốn. | Tìm sản lượng hòa vốn bằng Goal Seek (đặt B − C = 0). |
| `H4 Sanotronics` | Hình 9.4 | Ba kịch bản của Sanotronics đặt trên phân phối lợi nhuận của 1.000 lượt mô phỏng. Cột đỏ là các lượt lỗ. | Mỗi dòng là một lần thử; vẽ tổ chức đồ cột lợi nhuận, đọc xác suất lỗ. |
| `H5 Walton` | Hình 9.5 | Quy luật trung bình sai lầm ở hiệu sách Walton: lợi nhuận bị chặn trên khi hết hàng, nên đặt đúng bằng nhu cầu trung bình không phải là tốt nhất. | Cột B: lợi nhuận khi thay nhu cầu bằng trung bình 200. Cột C: lợi nhuận trung bình thật qua 200.000 lần mô phỏng. Vì sao hai cột khác nhau? Mức 175 chỉ tốt nhất trong năm mức đem thử; mức tốt nhất thật ở trang VD Nguoi ban bao. |
| `H9 PDC do nhay` | Hình 9.9 | Độ nhạy của quyết định PDC: giá trị kỳ vọng của ba phương án theo xác suất nhu cầu mạnh, với hai ngưỡng 0,25 và 0,70. | Tìm hai mức xác suất mà phương án tốt nhất đổi (khoảng 0,25 và 0,70). |
| `H10 Bayes` | Hình 9.10 | Đếm thay cho công thức Bayes: trong 10.000 người, chỉ 95 trong 1.085 kết quả dương tính là người mắc bệnh thật. | Đổi tỷ lệ mắc bệnh (ô B6) và xem xác suất mắc bệnh khi dương tính đổi ra sao. |
| `H11 PDC huu dung` | Hình 9.11 | Tương đương chắc chắn của ba phương án PDC theo mức chấp nhận rủi ro R: người càng ngại rủi ro càng nghiêng về dự án vừa. | Tìm mức chấp nhận rủi ro R mà phương án Lớn bắt đầu vượt phương án Vừa. |
| `H14 PC Tech` | Hình 9.14 | Bài toán PC Tech: miền khả thi tạo bởi bốn ràng buộc và nghiệm tối ưu tại một đỉnh. | Dựng mô hình trong Solver: ô biến B10:C10, mục tiêu D10, ràng buộc ở hàng 6–9. |
| `H15 PC Tech gia bong` | Hình 9.15 | Lợi nhuận tối ưu của PC Tech theo số giờ lắp ráp: giá bóng 16 đô la chỉ đúng trong phạm vi 7.200–10.200 giờ. | Tính chênh lệch lợi nhuận giữa hai dòng liền nhau chia 500 để thấy giá bóng của một giờ lắp ráp và chỗ nó đổi. |
| `B4 PDC nghien cuu` | Bảng 9.4 | Nghiên cứu thị trường cập nhật xác suất và đổi lựa chọn của PDC (giá trị kỳ vọng, triệu đô la) | So giá trị kỳ vọng có và không có nghiên cứu để tìm giá trị của thông tin mẫu. |
| `B6 Do nhay PC Tech` | Bảng 9.6 | Báo cáo độ nhạy của bài toán PC Tech (đô la) | Đọc giá bóng và phạm vi cho phép; kiểm lại bằng cách đổi vế phải trong trang H14 rồi chạy lại Solver. |
| `VD Nguoi ban bao` | Trong bài | Bài toán người bán báo: tính lượng đặt tốt nhất từ tỷ lệ tới hạn | Đổi giá bán vớt của bánh trung thu (ô C8) về 0: lượng nhập tốt nhất tụt xuống dưới nhu cầu trung bình. |
| `VD NPV IRR` | Trong bài | Giá trị hiện tại ròng và suất sinh lợi nội tại | Đổi tỷ suất chiết khấu (ô B12) đến khi NPV của cột B bằng 0: mức ấy là IRR. So cột C với cột D để thấy NPV và IRR xếp hạng ngược nhau. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-9.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
