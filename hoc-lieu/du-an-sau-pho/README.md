# Dự án vận dụng Sáu Phố

Đây là học liệu đứng riêng, đi kèm sách *Phân tích kinh doanh — Từ dữ liệu đến quyết định*.
Thư mục chứa trọn một dự án phân tích đi qua năm loại hình (mô tả, chẩn đoán, dự đoán,
đề xuất và thích ứng) trên dữ liệu của **Sáu Phố**, một chuỗi sáu cửa hàng cà phê giả định
với một năm dữ liệu vận hành mô phỏng. Người đọc nên học xong Chương 1–11 của sách (ít nhất là
Chương 6–9) trước khi làm dự án.

Tệp cần đọc đầu tiên là **`Du-an-van-dung-Sau-Pho.docx`**, gọi tắt là *tài liệu hướng dẫn*.
Tài liệu dẫn người đọc qua từng chặng của dự án, trao khung để tự làm một dự án riêng,
giao bài tập, năm bộ dữ liệu luyện tập có con số đối chiếu và một ngân hàng hai mươi đề tài.
Mọi con số in trong tài liệu hướng dẫn đều tái lập được từ các tệp dưới đây.

## Bắt đầu nhanh

Dự án có hai con đường làm theo, cho cùng một kết quả.

**Con đường bảng tính.** Mở `bang-tinh/du-an-sau-pho.xlsx` bằng Excel và đọc trang `HuongDan`
trước. Mọi kết quả là công thức sống tính trên trang dữ liệu gốc; ô nền vàng là ô nhập để thử
giả định khác. Hai chỗ cần tối ưu (ước lượng α, β và xếp ca khi ngân sách bị siết) dùng Solver.

**Con đường Python.** Cần Python 3.9 trở lên.

```bash
cd ma-nguon
pip install -r requirements.txt
python 01-mo-ta.py
```

Mỗi script `01-` đến `05-` ứng với một chặng và in ra đúng con số của chặng ấy. Người không
muốn cài đặt gì trên máy có thể chạy chính các script này trên Google Colab: xem
`colab/HUONG-DAN-COLAB.md`.

Người chưa quen lập trình có thể đi trọn dự án bằng bảng tính. Riêng phép thử đọc 52 nghìn đơn
hàng riêng lẻ ở Chặng 2 làm bằng Python thuận tay hơn.

## Danh mục

Cột cuối ghi mục tương ứng trong tài liệu hướng dẫn.

| Thư mục / tệp | Nội dung | Dùng ở mục nào của tài liệu hướng dẫn |
|---|---|---|
| `Du-an-van-dung-Sau-Pho.docx` | Tài liệu hướng dẫn: năm chặng, báo cáo dự án, khung dự án riêng, luyện tập, ngân hàng đề tài | — |
| `du-lieu/README.md` | Từ điển dữ liệu: ý nghĩa và đơn vị của từng cột | Dữ liệu của dự án |
| `du-lieu/cua-hang.csv` | 6 cửa hàng | Dữ liệu của dự án |
| `du-lieu/ca-lam-viec.csv` | 8.688 dòng: cửa hàng × ngày × ca, năm 2025 | Cả năm chặng |
| `du-lieu/thoi-tiet.csv` | Lượng mưa, nhiệt độ theo ngày | Chặng 2 |
| `du-lieu/don-ung-dung-ch03.csv` | 52.315 đơn ứng dụng của CH03 | Chặng 2 |
| `du-lieu/luyen-tap/` | Năm bộ dữ liệu luyện tập, mỗi bộ một loại hình | Năm bộ dữ liệu luyện tập |
| `bang-tinh/du-an-sau-pho.xlsx` | Cả năm chặng bằng công thức sống; Solver cho α, β và xếp ca | Cả năm chặng |
| `ma-nguon/chung.py` | Hằng số kinh tế và hàm đọc dữ liệu dùng chung | — |
| `ma-nguon/01-mo-ta.py` | Chỉ số theo cửa hàng, kỳ, tháng | Chặng 1 – Mô tả |
| `ma-nguon/02-chan-doan.py` | Phân rã theo ca, sai biệt-trong-sai biệt, phép thử mưa, thời gian chờ, thiệt hại | Chặng 2 – Chẩn đoán |
| `ma-nguon/03-du-doan.py` | Dự báo cuộn ba mô hình, MAPE, năm kịch bản | Chặng 3 – Dự đoán |
| `ma-nguon/04-de-xuat.py` | Đường cong hủy – tải, giá trị biên, quy hoạch nguyên xếp ca | Chặng 4 – Đề xuất |
| `ma-nguon/05-thich-ung.py` | Ba chiến lược dự báo ở CH04, quy tắc cảnh báo, kiểm chứng ngược | Chặng 5 – Thích ứng |
| `ma-nguon/tao-du-lieu.py` | Sinh lại bộ dữ liệu Sáu Phố (seed 2025) | Dữ liệu của dự án |
| `ma-nguon/tao-du-lieu-luyen-tap.py` | Sinh năm bộ dữ liệu luyện tập (seed 2024) | Năm bộ dữ liệu luyện tập |
| `ma-nguon/kiem-tra-luyen-tap.py` | Lời giải mẫu và con số đối chiếu của năm bộ luyện tập | Năm bộ dữ liệu luyện tập |
| `ma-nguon/requirements.txt` | Ba thư viện cần cài: pandas, numpy, scipy | — |
| `colab/HUONG-DAN-COLAB.md` | Cách đưa dự án lên Google Drive và chạy bằng Google Colab | — |
| `colab/00-Bat-dau.ipynb` … `07-Tao-lai-du-lieu.ipynb` | Tám notebook: bắt đầu, năm chặng, luyện tập, sinh lại dữ liệu | Cả năm chặng; Năm bộ dữ liệu luyện tập |
| `prompt/01-kham-pha-du-lieu.md` | AI đọc từ điển dữ liệu, đề xuất chỉ số mô tả | Chặng 1 |
| `prompt/02-gia-thuyet-va-dau-van-tay.md` | AI phản biện giả thuyết, liệt kê dấu vân tay | Chặng 2; Chương 7 của sách |
| `prompt/03-viet-ma-du-bao-cuon.md` | AI viết mã dự báo cuộn có chặn rò rỉ tương lai | Chặng 3; Chương 8 của sách |
| `prompt/04-phan-bien-mo-hinh-quyet-dinh.md` | AI tìm giả định ngầm của mô hình xếp ca | Chặng 4; Chương 9 của sách |
| `prompt/05-tom-tat-dieu-hanh.md` | AI viết nháp tóm tắt điều hành một trang | Báo cáo dự án; Chương 10 của sách |

## Ghi chú

- Dữ liệu là dữ liệu **mô phỏng** của một doanh nghiệp giả định; không gán số liệu này cho
  doanh nghiệp có thật nào.
- Các script `0x-` chạy độc lập, mỗi script in ra đúng con số của chặng tương ứng.
  `04-` và `05-` tự nạp các script chặng trước, nên chạy lâu hơn (khoảng 10–30 giây).
- Bảng tính đã được tính sẵn; nếu sửa ô vàng, Excel tự tính lại.
- Dữ liệu mô phỏng có cài sẵn một số cơ chế (mô tả trong đầu tệp `tao-du-lieu.py`).
  Nên làm dự án *trước* khi đọc phần mô tả đó.
- Nếu kết quả tự làm khác con số trong tài liệu hướng dẫn, chỗ khác nằm ở cách làm chứ không
  ở dữ liệu. Hãy tìm cho ra chỗ khác ấy trước khi đi tiếp.
