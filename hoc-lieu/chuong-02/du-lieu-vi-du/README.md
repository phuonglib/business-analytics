# Dữ liệu ví dụ — Chương 2

Tệp `Du-lieu-vi-du-Chuong-2.xlsx` chứa số liệu của các hình và bảng ví dụ trong Chương 2, mỗi hình hoặc bảng một trang tính. Trang có tên bắt đầu bằng `VD` là phép tính nằm trong lời văn, không có hình hay bảng riêng. Dòng 1 của trang tính là chú thích như trong sách, dòng 2 là nguồn, dòng 3 là gợi ý dùng; số liệu bắt đầu từ dòng 5. Trang `Doc truoc` liệt kê mọi trang tính.

Ô có công thức (tỷ số, trung bình, hệ số tương quan, lợi nhuận…) tự tính lại khi sửa số liệu, nên người đọc có thể đổi một giả định và xem kết luận của ví dụ thay đổi ra sao. Số liệu mô phỏng được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Trang tính | Hình/Bảng | Chú thích trong sách | Gợi ý dùng |
|---|---|---|---|
| `H8 Walmart` | Hình 2.8 | Giá trị của 100 USD đầu tư ngày 1/2/2017 vào cổ phiếu Walmart và vào hai chỉ số, cổ tức tái đầu tư. | Vẽ ba đường; thử đổi mốc so sánh (chỉ số bán lẻ hay S&P 500 chung) và xem kết luận “Walmart có theo kịp không” đổi ra sao. |
| `B5 DuPont Alphabet` | Bảng 2.5 | Phân rã DuPont của Alphabet, 2012–2020: ROE = biên lợi nhuận × vòng quay tài sản × đòn bẩy tài chính | Bốn cột đầu là số liệu báo cáo tài chính; các cột sau là công thức. Kiểm tra cột tích ba thừa số bằng cột ROE trực tiếp, rồi tìm năm ROE rơi và thừa số gây ra. |
| `B14 Husqvarna` | Bảng 2.14 | Phân tích độ nhạy của Husqvarna: tác động lên lợi nhuận hoạt động (triệu krona Thụy Điển) | Với một kịch bản (ví dụ krona giảm 10% so với EUR và giá thép tăng 10%), cộng các tác động để ước lượng thay đổi lợi nhuận hoạt động. |

## Vẽ lại hình

Script `ve_lai_hinh.py` ở thư mục gốc của học liệu vẽ lại bản tối giản của các hình từ tệp Excel (cần Python với pandas, openpyxl và matplotlib):

```bash
python ../../ve_lai_hinh.py Du-lieu-vi-du-Chuong-2.xlsx
```

Hình được lưu thành tệp PNG cạnh tệp Excel. Trang tính gồm nhiều khối số (bảng điều khiển) và trang tính của bảng thì không vẽ; dùng trực tiếp trong Excel theo gợi ý.
