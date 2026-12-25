# Dữ liệu ví dụ — Chương 11

Tệp `Du-lieu-vi-du-Chuong-11.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 11, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H6 Doan he` | Hình 11.6 | Phân tích nhóm thuần tập: tỷ lệ khách quay lại mua (%), theo tháng mua lần đầu và số tháng kể từ đó | So theo cột (cùng số tháng kể từ lần mua đầu), không so hai ô cùng tháng lịch; dòng cuối là trung bình từng cột. |
| `H7 Mang luoi` | Hình 11.7 | Mạng lưới công ty quanh vụ Ambiance Apparel: hai người, bảy công ty, cùng một địa chỉ đăng ký | Mỗi dòng là một cạnh của đồ thị. Dùng bảng xoay đếm số công ty nối với mỗi người, rồi số người nối với mỗi công ty. |
| `B6 MindBridge` | Bảng 11.6 | Kết quả chấm rủi ro trên một sổ cái mẫu của MindBridge Ai Auditor | Tính tỷ lệ và giá trị trung bình mỗi giao dịch của từng nhóm; nhóm nào đáng kiểm trước? |
| `H2 Danske` | Hình 11.2 | Danske Bank trước và sau khi chuyển từ bộ luật viết tay sang học sâu | Độ chuẩn xác (precision) của cảnh báo vẫn rất thấp sau khi cải thiện. Đổi mức giảm báo động giả (ô C10) xem cần giảm bao nhiêu để đạt 10%. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-11.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
