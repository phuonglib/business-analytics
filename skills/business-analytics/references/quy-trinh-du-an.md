# Quy trình một dự án phân tích nhiều chặng

Nguồn: tài liệu *Dự án vận dụng Sáu Phố* (học liệu đi kèm giáo trình), mục "Phiếu chặng", "Dự án của riêng bạn", "Dữ liệu giả định và sổ giả định", "Tiêu chí đánh giá", "Danh mục rà soát thiên kiến".

## 1. Các loại hình nối thành chuỗi

Các loại hình phân tích không đứng riêng mà nối thành chuỗi:
- phát hiện của **mô tả** quyết định câu hỏi **chẩn đoán** nào đáng hỏi;
- cơ chế do **chẩn đoán** tìm ra quyết định **dự đoán** cái gì và đo nó thế nào;
- **dự báo** là đầu vào của mô hình **đề xuất**;
- **đề xuất** chỉ đúng khi điều kiện của nó còn đúng và việc theo dõi điều kiện ấy là phân tích **thích ứng**.

Hệ quả là **sai sót lan truyền**. Giả sử chặng dự đoán lấy nhầm "ly bán" thay cho "ly khách muốn mua". Dự báo khi đó thấp hơn thực tế, chặng đề xuất xếp thiếu người, khách bỏ đi nhiều hơn, số bán lại giảm và vòng sau dự báo còn thấp nữa. Không bước nào trông sai khi đứng riêng. Vì vậy cần kiểm cả chuỗi, không chỉ từng bước.

Không chặng nào được báo trước kỹ thuật. Trình bày **lý do chọn kỹ thuật trước khi trình bày kỹ thuật**. Ví dụ: mùa mưa và ngày mất nhân viên rơi vào cùng tháng, nên so trước–sau không tách được hai nguyên nhân và từ đó mới cần nhóm đối chứng.

## 2. Phiếu chặng: SOAR thu nhỏ

Mỗi chặng khép lại bằng phiếu năm dòng:

```
PHIẾU CHẶNG [số] · [LOẠI HÌNH]
S  Câu hỏi của chặng (có đối tượng, phạm vi, thời gian)
O  Dữ liệu, đơn vị quan sát, cấp gộp, thước đo, cửa sổ so sánh, nhóm đối chứng
A  Kỹ thuật đã dùng (và vì sao chọn)
R  Kết quả nói bằng ngôn ngữ người ra quyết định, có số, đúng mức kết luận
Chuyển giao  Chặng này trao gì cho chặng sau (câu hỏi mới, biến mục tiêu, lưu ý đo lường)
```

Không viết được dòng **Chuyển giao** nghĩa là chặng vừa làm có thể đúng nhưng không dùng vào đâu.

Phiếu chặng là sổ tay của người phân tích, **không phải báo cáo** cho người ra quyết định.

## 3. Chọn đề tài (dự án thật hoặc đồ án môn học)

Ba điều kiện, xếp theo thứ tự quan trọng:
1. **Có một quyết định đứng sau câu hỏi.** Một câu hỏi chỉ để "tìm hiểu" thường trôi thành bản mô tả dài.
2. **Có dữ liệu truy cập được trong hai tuần đầu.** Sang tuần thứ ba vẫn chưa có dữ liệu thì đổi đề tài, đừng đổi kế hoạch.
3. **Nối được ít nhất hai chặng.** Không bắt buộc đủ năm loại hình. Chặng nào không làm thì nêu lý do; chặng nào đã làm thì phải đạt đầu ra đúng bản chất của loại hình ấy.

So hai hoặc ba đề tài ứng viên. Với mỗi đề tài: tự tính sự kiện lớp 1, viết câu hỏi quyết định, lập bảng sáu cột (`cau-lenh-mau/s-01`), rồi chấm theo năm tiêu chí:

| Tiêu chí | Đánh giá | Dấu hiệu tốt |
|---|---|---|
| Mức đủ dữ liệu | Tỷ lệ câu hỏi thống kê "đủ dữ liệu hiện có" | ≥60%; phần thiếu có biến thay thế hợp lý |
| Độ phủ loại hình | Bộ câu hỏi có những loại hình nào | Có câu trả lời trực tiếp quyết định; phủ ≥2 chặng |
| Độ rõ của hành động | Cột hành động có ngưỡng và hành động cụ thể không | Mỗi câu dẫn tới ≥2 hướng hành động khác nhau |
| Mức phụ thuộc giả định | Bao nhiêu câu dựa vào giả định | Giả định có nguồn, kiểm độ nhạy được |
| Năng lực nhóm | Hiểu nghiệp vụ và kỹ thuật cần dùng | Có người hiểu lĩnh vực; kỹ thuật vừa tầm |

Sau khi chọn, điền phiếu thiết kế câu hỏi 11 dòng (`cau-hoi-va-loai-hinh.md`, mục 3), rồi bổ sung bốn dòng riêng cho dự án:
- dữ liệu nằm ở đâu, ai cho phép dùng;
- quyết định nào sẽ thay đổi tùy kết quả, ai quyết định, ai thực thi;
- chuỗi chặng dự kiến và mỗi chặng chuyển giao gì;
- sau khi khuyến nghị được áp dụng, theo dõi thế nào để quay lại vòng SOAR, kèm quyền hạn và ngưỡng dừng nếu có phần tự động hóa.

## 4. Giả định và sổ giả định

Bốn quy tắc phân biệt giả định hợp lý với dữ liệu bịa:
1. **Hằng số giả định có nguồn** được phép khi nó không phải đối tượng phân tích chính (chi phí vận chuyển/km, lương thị trường, giá vốn mỗi ly).
2. **Không dùng biến ngẫu nhiên thuần làm biến giải thích.** Ví dụ, "giá đối thủ" tạo bằng giá thật ±10% ngẫu nhiên không chứa thông tin nào.
3. **Không áp một tỷ lệ cố định cho mọi đối tượng** khi chính sự khác biệt giữa chúng là điều cần phân tích. Đặt giá vốn bằng 70% giá bán cho mọi sản phẩm thì phân tích lợi nhuận theo sản phẩm chỉ trả về giả định ấy.
4. **Dữ liệu giả lập hoàn toàn** chỉ dùng để minh họa công cụ hay quy trình, không dùng rút kết luận kinh doanh và phải ghi "dữ liệu giả lập" trên mọi bảng và hình.

Mẫu sổ giả định:

| Mã | Giả định | Giá trị | Căn cứ | Ảnh hưởng tới | Độ nhạy đã kiểm |
|---|---|---|---|---|---|
| A1 | Định mức thao tác một nhân viên | 20 ly/giờ | Bấm giờ tại quầy (giả định dự án) | Mức sử dụng, đường cong hủy, lịch ca | 18 và 22 ly/giờ: ca Trưa luôn cần ≥4 người; khuyến nghị không đổi |
| A2 | Hoa hồng ứng dụng giao hàng | 25% giá trị đơn | Mức phổ biến (cần ghi nguồn cụ thể) | Số dư đảm phí ly ứng dụng | Chưa: cần thử 20% và 30% |

Mọi giả định có thể làm đổi kết luận **phải** được kiểm độ nhạy. Nếu khuyến nghị không đổi trong cả dải hợp lý thì khuyến nghị vững. Nếu đổi thì phải nói rõ trong báo cáo.

## 5. Nhật ký dùng AI

Mỗi lần AI tham gia ghi một dòng gồm các cột: Ngày | Bước SOAR | Vai của AI (trợ lý thực hiện / đối tác tư duy / thành phần của mô hình) | Công cụ | Câu lệnh | Dữ liệu đã đưa (chỉ cấu trúc? dòng mẫu ẩn danh? dữ liệu thật?) | Kết quả | Giữ/sửa/bỏ | Lý do | Đã kiểm bằng cách nào. Mẫu đầy đủ ở `cau-lenh-mau/mau-nhat-ky-dung-ai.md`.

Khi chính tác tử dùng skill này làm phân tích, tác tử ghi nhật ký về những gì mình đã làm, để người dùng biết phần nào do máy đề xuất và phần nào đã được đối chiếu.

## 6. Năm mốc nộp (gợi ý lịch 8 tuần)

| Mốc | Bước | Sản phẩm |
|---|---|---|
| 1 (tuần 1–2) | S | Đề cương 1 trang: vấn đề, câu hỏi quyết định, bảng sáu cột, biến kết quả, ≥5 biến giải thích dự kiến; nhật ký AI |
| 2 (tuần 3–4) | O | Từ điển dữ liệu (loại, đơn vị); nhật ký chuẩn bị dữ liệu; biến chuyển đổi; bảng mô tả và nhận xét bất thường; sổ giả định |
| 3 (tuần 5) | A | **Giả thuyết về chiều quan hệ** của từng biến (cùng chiều / ngược chiều / không quan hệ) kèm lý do, viết *trước* khi chạy phân tích |
| 4 (tuần 6) | A | Kết quả theo các chặng, so với giả thuyết mốc 3, giải thích chỗ khác; mô hình có phương án cơ sở, đánh giá ngoài mẫu |
| 5 (tuần 7–8) | R | Tóm tắt điều hành, báo cáo, dashboard, thuyết trình; thư mục tái lập |

Mốc 3 hay bị xem nhẹ nhưng có giá trị rèn luyện nhất: khi kết quả khác giả thuyết, chỗ khác ấy thường là phát hiện đáng báo cáo nhất.

## 7. Sản phẩm bàn giao

- **Báo cáo:**
  - tóm tắt điều hành ≤1 trang: khuyến nghị, căn cứ, con số quan trọng, rủi ro, bước tiếp theo;
  - thân báo cáo bảy phần: bối cảnh và tổng quan; vai trò và động cơ; câu hỏi; dữ liệu; phân tích; kết quả với ≥2 khuyến nghị có phân tích hỗ trợ; hướng phát triển;
  - phụ lục.
- **Dashboard hỗ trợ quyết định** có ≥1 tham số giả định người dùng tự đổi được (ngân sách, tỷ lệ, định mức…).
- **Thư mục tái lập:** dữ liệu, mã/bảng tính, từ điển dữ liệu, nhật ký chuẩn bị dữ liệu, sổ giả định, nhật ký AI.
- **Thuyết trình** 10 phút + hỏi đáp.

Mốc độ dài tham khảo: tóm tắt 1 trang, thân 3 trang, phụ lục 3 trang. Giới hạn chặt buộc phải chọn lọc và chọn lọc là kỹ năng hay thiếu.

## 8. Bảy lỗi hay gặp

1. **Bắt đầu từ dữ liệu thay vì từ quyết định.** Kết cục thường là hai mươi biểu đồ không dẫn tới khuyến nghị nào.
2. **Báo cáo mọi thứ đã làm.** Báo cáo là để thuyết phục, không phải nhật ký.
3. **So trước–sau không có đối chứng**, hoặc trình bày liên hệ như nhân quả. Có đối chứng rồi vẫn phải kiểm hai nhóm có đi cùng nhịp *từng kỳ* trước sự kiện không.
4. **Rò rỉ dữ liệu:** chấm mô hình trên dữ liệu đã dùng để xây nó, hoặc dùng biến chỉ biết được sau thời điểm dự đoán.
5. **Chỉ báo độ chính xác khi dữ liệu mất cân bằng.** Khi 3% hồ sơ là vỡ nợ, đoán "không ai vỡ nợ" đã đúng 97%. Xem độ phủ và độ chuẩn xác. AUC cao một mình cũng chưa đủ, vì với lớp hiếm nó vẫn đi cùng rất nhiều báo nhầm.
6. **Dữ liệu giả định không có căn cứ.**
7. **Khuyến nghị không tính từ mô hình.** "Nên tăng cường tiếp thị" chưa phải khuyến nghị. "Chuyển 30 triệu đồng từ kênh A sang B, dự kiến thêm X khách, độ nhạy như sau" mới là khuyến nghị.

## 9. Tiêu chí đánh giá (trọng số)

| Tiêu chí | Trọng số | Mức tốt |
|---|---|---|
| S – Xác định câu hỏi | 10% | Rõ người quyết định, câu hỏi, KPI, ràng buộc; phễu 4 lớp chặt; lớp 1 tự tính |
| O – Thu thập dữ liệu | 15% | Hiểu đặc tính, hạn chế dữ liệu; làm sạch có ghi chép; giả định có căn cứ |
| A – Chọn chặng | 10% | Chặng phù hợp câu hỏi quyết định; có lý do cho chặng không làm |
| Bối cảnh, tính mới | 5% | Vấn đề có ý nghĩa với tổ chức |
| A – Chất lượng phân tích | 45% | Đầu ra đúng bản chất; phân biệt liên hệ, nhân quả; mô hình có cơ sở, ngoài mẫu, không rò rỉ; khuyến nghị có độ nhạy; tái lập đúng mọi con số |
| R – Báo cáo | 15% | Tóm tắt súc tích; ≥2 khuyến nghị có căn cứ; dashboard dùng được, có tham số giả định |

Trọng số cố ý không thưởng cho kỹ thuật phức tạp. Một phép so sánh có đối chứng đơn giản nhưng trả lời đúng câu hỏi đáng giá hơn một mạng nơ-ron trên câu hỏi không ai cần.

## 10. Mốc thời gian phải khớp nhau

Đặt ba ngày cạnh nhau: ngày câu hỏi được nêu, hạn quyết định, ngày hành động bắt đầu. Hạn quyết định nằm trước ngày câu hỏi được nêu là lỗi hay gặp ở bản nháp. Nếu quyết định phải chốt sớm hơn vài ngày so với kỳ cần dự báo, đo sai số dự báo ở đúng khoảng cách ấy. Việc cần thời gian (tuyển người, đặt hàng) phải kèm phương án tạm trong lúc chờ.

## 11. Rà soát thiên kiến trước khi nộp

- **S:** KPI đại diện cho khái niệm nào và tách khỏi khái niệm ấy khi nào? Câu hỏi có cài sẵn giả thuyết của người đặt hàng không?
- **O:** Ai và cái gì *không* có mặt trong dữ liệu (khách đã rời đi, đơn bị hủy, nhu cầu bị cắt)? Cột nhãn nào do người hay mô hình gán?
- **A:** Giả thuyết và dấu vân tay đã viết trước khi nhìn số chưa? Biến gây nhiễu được xử lý bằng đối chứng nào? Mô hình đã đánh giá theo phân nhóm và ngoài giai đoạn huấn luyện chưa?
- **R:** Báo cáo có nói tới những phép thử không cho kết quả? Con số then chốt có ở cả dạng tương đối lẫn tuyệt đối? Ai đặt hàng và họ mong kết luận nào?
- **Sau vận hành:** Quyết định có làm thay đổi chính dữ liệu sẽ được học lại không? Ai duyệt và khi nào hệ thống phải dừng?
