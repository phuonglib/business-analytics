# Dữ liệu ví dụ — Chương 7

Tệp `Du-lieu-vi-du-Chuong-7.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 7, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H4 Phan cum` | Hình 7.4 | Phân tích cụm trên hai chiều: ba nhóm khách tự lộ ra mà không cần nhãn đặt trước. | Vẽ biểu đồ tán xạ, tô màu theo cột cụm; tính tâm mỗi cụm bằng AVERAGEIFS. |
| `B5 Hai cau chuyen` | Bảng 7.5 | Hai câu chuyện cho cùng một mức giảm 300 hóa đơn cà phê sữa (số liệu giả định) | Tính độ tin cậy và độ nâng của luật ở hai kỳ cho từng câu chuyện. |
| `B10 DuPont ROA` | Bảng 7.10 | Phân rã ROA của Walmart và Target theo DuPont | Kiểm tra ROA = biên lợi nhuận × vòng quay tài sản cho từng công ty. |
| `H2 Benford` | Hình 7.2 | Phân phối chữ số đầu tiên: thực tế so với kỳ vọng theo Định luật Benford. | Chia mọi số lần đếm cho 10 rồi xem giá trị p và MAD: hình dạng phân phối gần như không đổi, p đổi vì cỡ mẫu đổi. CHISQ.TEST phải nhận số lần đếm, không nhận tỷ lệ. |
| `B11 Phan ra tuong tac` | Bảng 7.11 | Phân rã doanh thu khi hai thành phần cùng thay đổi (số liệu giả định) | Đổi hai ô của kỳ này (B10, C10). Hai thành phần đổi càng mạnh, phần tương tác càng lớn. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-7.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
