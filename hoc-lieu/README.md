# Học liệu đi kèm sách

Thư mục này chứa toàn bộ học liệu đi kèm sách *Phân tích kinh doanh — Từ dữ liệu đến quyết định*.
Sách chỉ nhắc ngắn gọn tới học liệu ở những chỗ cần dùng; phần mô tả chi tiết nằm ở tệp này
và ở tệp `README.md` của từng thư mục con.

## Học liệu gồm những gì

Học liệu chia làm hai phần.

**Học liệu theo chương** (các thư mục `chuong-01` đến `chuong-11`). Mỗi thư mục có hai loại
tệp. Thư mục con `du-lieu-vi-du` chứa một tệp Excel với số liệu của các hình và bảng ví dụ
trong chương, để người đọc tự tính lại, vẽ lại và thử đổi giả định. Từ Chương 2 trở đi còn có
các câu lệnh mẫu (prompt) để làm việc với trợ lý AI ở đúng bước mà chương ấy dạy, kèm một mẫu
nhật ký dùng AI ở Chương 5; đây là tệp văn bản Markdown (`.md`), mở được bằng mọi trình
soạn thảo.

**Dự án vận dụng Sáu Phố** (thư mục `du-an-sau-pho`). Đây là một học liệu đứng riêng: trọn
một dự án phân tích đi qua cả năm loại hình trên cùng một doanh nghiệp và một bộ dữ liệu,
gồm tài liệu hướng dẫn, dữ liệu, bảng tính, mã Python, notebook Google Colab, câu lệnh mẫu
và năm bộ dữ liệu luyện tập. Người đọc dùng dự án này để nối các kỹ thuật đã học ở từng
chương thành một chuỗi công việc hoàn chỉnh.

## Cách dùng câu lệnh mẫu

Mỗi tệp câu lệnh mẫu có cùng bố cục: dòng **Dùng ở** ghi chương và mục tương ứng trong sách,
**Mục đích**, phần **Câu lệnh** có các chỗ điền đặt trong ngoặc vuông `[ ]`, **Kết quả kỳ vọng**
và **Lưu ý kiểm chứng**. Cách dùng là chép phần câu lệnh, điền các chỗ trong ngoặc vuông bằng
thông tin của bài toán đang làm, dán vào trợ lý AI rồi kiểm kết quả theo phần lưu ý.

Năm quy tắc áp dụng cho mọi câu lệnh, được giải thích ở mục “AI trong quy trình phân tích”
của Chương 5:

1. Mọi con số phải tái lập được bằng công thức hoặc mã chạy trên dữ liệu thật.
2. Đưa cho AI bối cảnh, không đưa dữ liệu nhạy cảm.
3. Chia nhỏ việc và kiểm từng bước.
4. Hỏi không dẫn dắt, dùng AI để phản biện.
5. Ghi mỗi lần dùng AI vào nhật ký (`chuong-05/mau-nhat-ky-dung-ai.md`).

## Dữ liệu ví dụ

Nhiều ví dụ trong sách lấy từ các giáo trình phân tích kinh doanh và báo cáo của doanh nghiệp;
sách vẽ lại hình hoặc lập lại bảng từ số liệu gốc. Số liệu ấy nằm trong
`chuong-NN/du-lieu-vi-du/Du-lieu-vi-du-Chuong-N.xlsx`. Mỗi hình hoặc bảng là một trang tính,
tên bắt đầu bằng H (hình) hoặc B (bảng) kèm số thứ tự trong chương. Trang tính có tên bắt đầu
bằng VD chứa một phép tính nằm ngay trong lời văn. Bố cục mọi trang giống nhau:
dòng 1 ghi chú thích như trong sách, dòng 2 ghi nguồn, dòng 3 gợi ý một việc nên thử, số liệu
bắt đầu từ dòng 5. Các ô tỷ số, trung bình, hệ số tương quan, lợi nhuận được để dưới dạng công
thức, nên đổi một số đầu vào là thấy kết luận của ví dụ đổi theo. Số liệu mô phỏng (đồng xu ở
Chương 1, phân phối mẫu ở Chương 4, phân cụm ở Chương 7, Sanotronics và Walton ở Chương 9)
được sinh lại với cùng hạt giống ngẫu nhiên như hình trong sách.

| Chương | Số trang tính | Ví dụ tiêu biểu |
|---|---|---|
| 1 | 1 hình, 1 bảng | Thí nghiệm 1.000 đồng xu: “giỏi” năm đầu không giữ được năm sau; cắt giờ công làm năng suất đẹp lên trong khi kết quả xấu đi |
| 2 | 1 hình, 2 bảng | Walmart so với hai chỉ số; DuPont của Alphabet 2012–2020; độ nhạy của Husqvarna |
| 3 | 2 bảng | Dự đoán sinh viên bỏ học trước và sau khi cân bằng dữ liệu; tăng trưởng giả khi địa giới hành chính thay đổi |
| 4 | 4 hình, 3 bảng, 1 phép tính | Giá nhà và ngoại lai; số khoảng chia; phân phối mẫu; tương quan phi tuyến; lợi suất quỹ; kiểm định ghép cặp; giá trị p theo cỡ mẫu; tính cỡ mẫu |
| 5 | 3 hình | Đào sâu trên bảng điều khiển; hồi quy khuyến mãi; hai mô hình cầu |
| 6 | 3 hình, 3 bảng | Tỷ lệ mực–dữ liệu; bản đồ nhiệt; bảng điều khiển Grogan Oil; báo cáo quy mô chung; bảng xoay |
| 7 | 2 hình, 3 bảng | Phân cụm khách hàng; định luật Benford; hai câu chuyện cho một mức giảm; DuPont Walmart và Target; phân rã có phần tương tác |
| 8 | 7 hình, 3 bảng | k láng giềng gần nhất; ma trận nhầm lẫn của Optiva; ROC; hiệu chuẩn; Armand's Pizza; dự báo khi chuỗi nhảy mức; biến giả mùa vụ; Z-score của Apple |
| 9 | 8 hình, 2 bảng, 2 phép tính | Người bán báo; NPV và IRR; Nowlin; Sanotronics; Walton; độ nhạy và hữu dụng của PDC; Bayes; PC Tech và giá bóng |
| 10 | 8 hình, 1 phép tính | Năm sản phẩm; tròn và thanh; Amazon; sáu lỗi thiết kế; biểu đồ hộp; sparkline; thác nước; kiểm một con số trước khi đưa vào báo cáo |
| 11 | 3 hình, 1 bảng | Cảnh báo giả ở Danske Bank; phân tích đoàn hệ; mạng lưới công ty; điểm rủi ro giao dịch MindBridge |

Script `ve_lai_hinh.py` ở thư mục này vẽ lại bản tối giản của các hình từ tệp Excel, ví dụ
`python ve_lai_hinh.py chuong-04/du-lieu-vi-du/Du-lieu-vi-du-Chuong-4.xlsx` (cần pandas,
openpyxl và matplotlib). Tệp `README.md` trong mỗi thư mục `du-lieu-vi-du` liệt kê từng trang tính.

## Câu lệnh mẫu theo chương

| Thư mục | Chương của sách | Tệp | Nội dung |
|---|---|---|---|
| `chuong-02` | Chương 2. Xác định câu hỏi | `prompt/01-dat-cau-hoi-bon-lop.md` | Nhờ AI thu hẹp vấn đề qua bốn lớp câu hỏi, trình bày thành bảng sáu cột |
| | | `prompt/02-phan-bien-cau-hoi.md` | Nhờ AI phản biện một câu hỏi đã có, chỉ ra chỗ còn hiểu được theo hai cách |
| `chuong-03` | Chương 3. Thu thập dữ liệu | `prompt/01-ma-lam-sach-co-kiem-tra.md` | Nhờ AI viết mã làm sạch kèm phép kiểm trước – sau và nhật ký dòng bị sửa |
| `chuong-05` | Chương 5. Phân tích dữ liệu | `mau-nhat-ky-dung-ai.md` | Mẫu nhật ký dùng AI, kèm hai dòng ví dụ và ba câu hỏi trước khi nộp báo cáo |
| `chuong-06` | Chương 6. Phân tích mô tả | `prompt/01-bang-mo-ta-tai-lap.md` | AI viết công thức hoặc mã cho bảng mô tả, kèm con số kiểm soát và diễn giải đúng mức |
| `chuong-07` | Chương 7. Phân tích chẩn đoán | `prompt/01-phan-bien-ket-luan-chan-doan.md` | AI phản biện kết luận, xếp mức kết luận, nêu giải thích thay thế |
| `chuong-08` | Chương 8. Phân tích dự đoán | `prompt/01-ra-soat-quy-trinh-mo-hinh.md` | AI rà soát mã và quy trình dựng mô hình theo sáu điểm |
| `chuong-09` | Chương 9. Phân tích đề xuất | `prompt/01-lap-mo-hinh-toi-uu.md` | AI lập mô hình tối ưu kèm danh sách giả định và phép thử |
| `chuong-10` | Chương 10. Báo cáo kết quả | `prompt/01-kiem-muc-chac-chan-ban-nhap.md` | AI kiểm từng câu của bản nháp: nguồn con số, mức kết luận |
| `chuong-11` | Chương 11. Phân tích kinh doanh nâng cao | `prompt/01-dac-ta-van-hanh-tac-tu.md` | AI soạn nháp bản đặc tả vận hành cho tác tử phân tích |

Chương 7, 8, 9 và 10 còn dùng chung bốn câu lệnh nằm trong `du-an-sau-pho/prompt/`
(tệp `02-` đến `05-`); tệp `README.md` của từng thư mục chương ghi rõ đường dẫn.

## Dự án vận dụng Sáu Phố (thư mục `du-an-sau-pho`)

**Sáu Phố** là một chuỗi sáu cửa hàng cà phê giả định ở Thành phố Hồ Chí Minh, với một năm
dữ liệu vận hành mô phỏng. Dự án xuất phát từ một tin nhắn của giám đốc vận hành: có cửa
hàng đi xuống mà chưa rõ cửa hàng nào và vì sao. Từ đó dự án đi qua năm chặng nối nhau, mỗi
chặng là một loại hình phân tích:

| Chặng | Loại hình | Câu hỏi của chặng |
|---|---|---|
| 1 | Mô tả | Năm 2025 sáu cửa hàng vận hành ra sao, cửa hàng nào lệch nhịp? |
| 2 | Chẩn đoán | Vì sao cửa hàng CH03 đi lùi từ tháng 7 trong khi cả chuỗi đi lên? |
| 3 | Dự đoán | Tuần tới mỗi ca của CH03 có bao nhiêu ly nhu cầu? |
| 4 | Đề xuất | Mỗi ca xếp bao nhiêu nhân viên để lãi ròng kỳ vọng lớn nhất? |
| 5 | Thích ứng | Khi môi trường đổi ở CH04, hệ thống có tự nhận ra và tự chỉnh không? |

Sản phẩm của chặng trước là đầu vào của chặng sau, nên sai sót ở một chặng lan sang các
chặng kế tiếp. Đó là điều mà bài tập rời của từng chương không cho thấy.

### Các thành phần

| Thành phần | Vị trí | Mô tả |
|---|---|---|
| Tài liệu hướng dẫn | `Du-an-van-dung-Sau-Pho.docx` | Dẫn người đọc qua năm chặng, mỗi chặng khép lại bằng một phiếu chặng năm dòng; sau đó là báo cáo gửi người ra quyết định, khung để tự làm dự án riêng (chọn đề tài, sổ giả định, năm mốc nộp, sản phẩm bàn giao, tiêu chí đánh giá), bài tập, ngân hàng hai mươi đề tài và danh sách nguồn dữ liệu mở |
| Dữ liệu | `du-lieu/` | Bốn tệp CSV của Sáu Phố (cửa hàng, 8.688 ca làm việc, thời tiết, 52.315 đơn ứng dụng của CH03) và từ điển dữ liệu `du-lieu/README.md` ghi ý nghĩa, đơn vị của từng cột |
| Bảng tính | `bang-tinh/du-an-sau-pho.xlsx` | Cả năm chặng bằng công thức sống trên trang dữ liệu gốc; ô nền vàng là ô nhập; Solver dùng ở hai chỗ cần tối ưu; trang `HuongDan` cần đọc trước |
| Mã Python | `ma-nguon/` | Năm script `01-mo-ta.py` đến `05-thich-ung.py`, mỗi script một chặng và in đúng con số của chặng; `chung.py` giữ hằng số và hàm dùng chung; `tao-du-lieu.py` sinh lại dữ liệu với hạt giống cố định |
| Google Colab | `colab/` | Tám notebook chạy chính các script trên rồi hiển thị kết quả thành bảng và biểu đồ; `HUONG-DAN-COLAB.md` hướng dẫn từng bước. Gói `Sau-Pho-Colab.zip` trong thư mục dự án chứa sẵn mọi thứ cần đưa lên Google Drive |
| Câu lệnh mẫu | `prompt/` | Năm câu lệnh làm việc với AI, mỗi chặng một câu lệnh, từ khám phá dữ liệu đến viết nháp tóm tắt điều hành |
| Bộ luyện tập | `du-lieu/luyen-tap/` | Năm bộ dữ liệu mô phỏng, mỗi bộ luyện một loại hình: giao dịch bán lẻ (mô tả), hồ sơ vay (chẩn đoán), giá thuê căn hộ (dự đoán), chiến dịch tiếp thị (đề xuất), đánh giá sản phẩm (thích ứng). Đề bài và con số đối chiếu nằm trong tài liệu hướng dẫn; lời giải mẫu ở `ma-nguon/kiem-tra-luyen-tap.py` |

Danh mục đầy đủ từng tệp nằm ở `du-an-sau-pho/README.md`.

### Bắt đầu thế nào

Trước hết đọc phần mở đầu và mục “Từ học sang làm” của tài liệu hướng dẫn, sau đó đọc từ
điển dữ liệu `du-lieu/README.md`. Từ đó có hai con đường, cho cùng một kết quả.

**Con đường bảng tính.** Mở `bang-tinh/du-an-sau-pho.xlsx` bằng Excel, đọc trang `HuongDan`
rồi đi lần lượt các trang `MoTa`, `ChanDoan`, `DuDoan_KiemTra`, `DuongCong`, `DeXuat` và
`ThichUng` song song với từng chặng trong tài liệu hướng dẫn. Con đường này không cần lập
trình; cần bật phần bổ trợ Solver của Excel cho Chặng 4.

**Con đường Python.** Cài Python 3.9 trở lên, sau đó chạy:

```bash
cd du-an-sau-pho/ma-nguon
pip install -r requirements.txt
python 01-mo-ta.py
```

Chạy tiếp `02-chan-doan.py` đến `05-thich-ung.py` theo thứ tự chặng. Người không muốn cài
đặt trên máy có thể dùng Google Colab theo `colab/HUONG-DAN-COLAB.md`.

Dù theo con đường nào, cách học hiệu quả là đọc câu hỏi của chặng, tự đoán kết quả, tự làm
rồi mới đối chiếu với con số trong tài liệu hướng dẫn. Tài liệu, bảng tính và mã nguồn được
dựng từ cùng một nguồn nên luôn khớp nhau đến từng con số.

### Lưu ý về dữ liệu

Toàn bộ dữ liệu của dự án là dữ liệu **mô phỏng** của một doanh nghiệp giả định; không gán
số liệu này cho doanh nghiệp có thật nào. Dữ liệu được sinh với hạt giống cố định, nên chạy
lại `tao-du-lieu.py` luôn cho đúng bộ số liệu đã in. Phần đầu tệp `tao-du-lieu.py` mô tả các
cơ chế đã cài vào dữ liệu; người học nên làm dự án trước khi đọc phần đó, vì tự tìm ra các
cơ chế ấy là phần học được nhiều nhất của dự án.
