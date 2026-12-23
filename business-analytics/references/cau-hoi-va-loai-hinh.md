# Bước S: chốt câu hỏi, đối tượng và loại hình phân tích

Nguồn: Giáo trình Phân tích kinh doanh, Chương 1, 2, 5.

## 1. Ba chiều của một bài toán phân tích

Một bài toán được xác định đầy đủ khi trả lời đủ ba chiều độc lập. Nhầm chiều này với chiều kia là nguồn gốc của nhiều lỗi lập luận.

| Chiều | Câu hỏi | Ví dụ |
|---|---|---|
| Quy trình | Làm thế nào? | Bốn bước SOAR: S → O → A → R (có tính đệ quy) |
| Đối tượng | Đang phân tích cái gì? Một dòng dữ liệu là gì? | Đơn hàng, khách hàng, cửa hàng-ngày, tài xế-ca |
| Mục đích | Muốn biết hay quyết định điều gì? | Mô tả, chẩn đoán, dự đoán, đề xuất, thích ứng/tự chủ |

"Đơn hàng là chuyện của phân tích dự đoán" là lẫn đối tượng với mục đích: cùng đơn hàng có thể mô tả tỷ lệ trễ, chẩn đoán vì sao trễ tăng, dự đoán đơn mới có trễ không, hay đề xuất cách phân công để giảm trễ.

### Sản phẩm đầu ra của từng bước SOAR

- **S** kết thúc bằng câu hỏi *kèm yêu cầu đầu ra*: ai dùng, để quyết định gì, thế nào là thành công.
- **O** kết thúc bằng dữ liệu phù hợp câu hỏi, đã kiểm chất lượng và được phép dùng.
- **A** kết thúc bằng kết quả đã kiểm chứng ở mức phù hợp, kèm giới hạn kết luận.
- **R** kết thúc bằng báo cáo, dashboard hoặc khuyến nghị phục vụ một quyết định xác định.

Quay lại bước trước (vì dữ liệu không đủ, vì người nghe hỏi câu mới) là chuyện bình thường của quy trình.

Báo cáo ≠ quyết định ≠ hành động. Bước R cung cấp đầu vào; chọn và thực thi là việc của người ra quyết định (trừ loại hình thích ứng/tự chủ).

## 2. Sáu đặc điểm của một câu hỏi phân tích tốt

1. **Cụ thể, rõ ràng**: có đối tượng, phạm vi, thời gian. ("Tăng doanh số nước ngọt qua máy bán tự động tại Cần Thơ trong quý tới" thay cho "Làm sao tăng doanh số?")
2. **Trả lời được bằng dữ liệu**: dữ liệu tồn tại hoặc thu thập được.
3. **Đo lường được**: kết quả lượng hóa bằng doanh thu, tỷ lệ, xác suất, thời gian.
4. **Gắn bối cảnh và thời gian.**
5. **Hướng hành động**: biết câu trả lời thì có điều gì thay đổi.
6. **Khả thi**: trong giới hạn nguồn lực, thời gian, năng lực.

Trước đó, ba câu sàng lọc: phân tích có phải lời giải phù hợp cho vấn đề không? Vấn đề có người sở hữu không? Người đó ở cấp nào (câu hỏi ở cấp ấy)?

## 3. Phễu bốn lớp

| Lớp | Đặc điểm | Phép thử "đã viết đủ chưa" | Ví dụ (chuỗi nhà hàng, giả định) |
|---|---|---|---|
| 1. Vấn đề kinh doanh | Sự kiện đã biết, có số và mốc so sánh | Có con số, mốc so sánh, ghi được nguồn | "Lợi nhuận quý III giảm 12% so với quý II." |
| 2. Câu hỏi kinh doanh | Ngôn ngữ quản lý, mở, thu hẹp phạm vi | Người quản lý đọc là hiểu, phục vụ quyết định | "Chi phí nào tăng nhanh nhất, ở chi nhánh nào?" |
| 3. Câu hỏi phân tích | Gắn dữ liệu: đơn vị, kỳ so sánh, chỉ số có định nghĩa | Hai nhà phân tích đọc sẽ đo cùng một thứ | "Chi phí nguyên liệu ở Đà Nẵng tăng bao nhiêu % quý III so với quý II?" |
| 4. Câu hỏi thống kê | Một phép tính trên cột cụ thể, ra số có đơn vị | Ghi được tên cột, phép tính, đơn vị | "Giá vốn bình quân mỗi đơn ở Đà Nẵng, quý II so với quý III, là bao nhiêu đồng?" |

Lưu ý:
- "Lợi nhuận đang giảm" là lời than phiền, chưa phải lớp 1.
- Không viết được lớp 4 bằng tên cột thật → câu hỏi chưa trả lời được bằng dữ liệu hiện có → quay về bước O (bổ sung dữ liệu, biến thay thế) hoặc sửa câu hỏi.
- Loại hình phân tích là thuộc tính của cả chuỗi lớp 2–4, không phải một lớp.

### Phiếu thiết kế câu hỏi (11 dòng, gọn trong một trang)

Điền phiếu rồi gửi người đặt hàng xác nhận trước khi tìm dữ liệu. Không điền được dòng 5 hay dòng 7 thì câu hỏi chưa sẵn sàng.

```
1  Câu hỏi quyết định: ai, điều gì, trước khi nào, KPI nào, ràng buộc nào
2  Chuỗi câu hỏi: lớp 1 (có số, có nguồn) → lớp 2 → lớp 3 → lớp 4
3  Hệ thống kinh doanh đang xét; ghi riêng nguồn dữ liệu dự kiến
4  Thực thể, tập thực thể hoặc sự kiện
5  Đơn vị quan sát; cấp kết luận; cấp ra quyết định
6  Phạm vi thời gian và không gian
7  Biến và KPI chính, vai trò từng biến; tử số, mẫu số, điều kiện loại trừ
8  Loại hình phân tích và đầu ra mong đợi
9  Tiêu chí thành công và hành động dự kiến (nếu… thì…, ngược lại…)
10 Giới hạn dự kiến: kết luận được đi xa đến đâu
11 Kiểm tra đạo đức: quyền riêng tư, sự đồng ý, ai có thể bị hại
```

## 4. Câu hỏi quyết định và dòng nếu–thì

**Câu hỏi quyết định:** "[Ai] cần quyết định [điều gì] trước [thời điểm nào], dựa trên [KPI nào], trong [ràng buộc nào]."
> Giám đốc chi nhánh Đà Nẵng cần quyết định có đổi nhà cung cấp nguyên liệu hay không trước kỳ đặt hàng tháng 1, dựa trên giá vốn mỗi đơn, trong ràng buộc hợp đồng hiện tại còn ba tháng.

Câu hỏi quyết định là bộ lọc: câu hỏi kinh doanh nào không phục vụ nó, dù thú vị, để cho dự án khác.

**Dòng nếu–thì:** "Nếu [chỉ số] [lớn/nhỏ hơn] [ngưỡng] thì [hành động A]; ngược lại thì [hành động B]."
> Nếu giá vốn mỗi đơn ở Đà Nẵng tăng hơn 8% trong khi các chi nhánh khác tăng dưới 3% thì đàm phán lại hoặc đổi nhà cung cấp; ngược lại coi là biến động chung, giữ nhà cung cấp và xem lại giá bán.

Dòng này: kiểm tiêu chí "hướng hành động"; buộc người đặt hàng nói ra ngưỡng ngầm; định hướng sẵn phần khuyến nghị ở bước R. Chưa biết ngưỡng → ghi là tham số cần xác định và cách xác định.

## 5. Hai cái bẫy khi đặt câu hỏi

- **Câu hỏi có sẵn đáp án.** "Đối thủ khuyến mãi làm doanh thu giảm bao nhiêu?" đã cài giả thuyết → thiên kiến xác nhận chọn hộ hướng tìm. Viết "Vì sao doanh thu giảm?" và ghi giả thuyết của người hỏi thành *một trong vài* giả thuyết cần kiểm.
- **Câu khảo sát đóng khung.** "Anh/chị hài lòng thế nào với tốc độ giao hàng *nhanh* của chúng tôi?" Viết trung tính, thang đo cân đối hai phía.

## 6. Chốt đối tượng: đơn vị quan sát và cấp gộp

Câu hỏi quan trọng nhất trước khi chạm vào dữ liệu: **một dòng dữ liệu đại diện cho điều gì?**

Ví dụ (giả định): 40.000 đơn, 16.000 khách; 800 đơn hủy thuộc 720 khách. Tỷ lệ hủy theo đơn = 2,0%; theo khách = 4,5%. Cả hai đúng, nhưng dẫn tới hai cuộc họp khác nhau.

Chốt riêng hai dòng: **đối tượng phân tích là gì** và **dữ liệu lấy từ đâu** (CRM là nguồn dữ liệu khi phân tích bán hàng, nhưng là đối tượng khi hỏi "vì sao CRM chậm").

Phân biệt **biến** (cột dữ liệu) → **chỉ số** (phép tính trên biến) → **KPI** (chỉ số được chọn vì đo mức thực hiện một mục tiêu chiến lược; có thể chọn qua thẻ điểm cân bằng: tài chính, khách hàng, quy trình nội bộ, học hỏi & phát triển).

Định nghĩa một KPI phải có: tử số, mẫu số, điều kiện loại trừ, đơn vị, kỳ, mốc so sánh, chiều tốt.

## 7. Năm loại hình phân tích

| Loại hình | Câu hỏi | Đầu ra đúng bản chất | **Không được tự kết luận** |
|---|---|---|---|
| Mô tả | Điều gì đã/đang xảy ra? | Số liệu, phân phối, cơ cấu, xu hướng, mức đạt KPI | Nguyên nhân; điều đúng ngoài phạm vi dữ liệu |
| Chẩn đoán | Vì sao xảy ra? Vì sao khác kỳ vọng? | Lời giải thích kèm mức bằng chứng: liên hệ / đóng góp / nhân quả | Nhân quả khi chỉ có liên hệ; giải thích duy nhất khi chưa loại giải thích thay thế |
| Dự đoán | Điều chưa biết có khả năng là gì? (ở tương lai, hoặc đã xảy ra mà chưa quan sát được) | Giá trị, nhãn, xác suất kèm khoảng dự đoán và hiệu năng ngoài mẫu | Quan hệ nhân quả; can thiệp nào tốt nhất |
| Đề xuất | Ta nên làm gì? Tối ưu trong ràng buộc? | Phương án/chính sách kèm đánh đổi và điều kiện thực hiện | Tối ưu tuyệt đối ngoài thực tế; còn đúng khi giả định đổi |
| Thích ứng / Tự chủ | Hệ thống tự học và tự hành động thế nào? | Chính sách cập nhật, hành động đã thực thi, giám sát, chuyển giao cho người | Quyền hành động ngoài phạm vi giao; an toàn khi môi trường đổi mà không giám sát |

Mô hình thăng tiến: hồi kiến (mô tả) → nội kiến (chẩn đoán) → viễn kiến (dự đoán) → đề xuất → tuệ kiến (thích ứng/tự chủ). Dự án chỉ cần lên tới bậc mà quyết định đòi hỏi, nhưng không bỏ được bậc bên dưới: không có dự báo tốt nếu chưa mô tả đúng.

**Ranh giới dự đoán – đề xuất:** dự báo + quy tắc = đề xuất. "Xác suất vỡ nợ 0,7" là dự đoán; "trên 0,6 thì từ chối" là đề xuất. Đặt mức chỉ tiêu cho KPI là câu hỏi đề xuất dù KPI được đo bằng mô tả.

**Câu dễ xếp nhầm:**

| Câu hỏi | Dễ nhầm thành | Đúng ra là | Vì sao |
|---|---|---|---|
| Giao dịch vừa rồi có phải gian lận không? | Mô tả (chuyện đã xảy ra) | Dự đoán | Nhãn chưa biết, phải ước lượng từ mẫu hình |
| Ai lấy hàng chậm và vì sao? | Dự đoán | Mô tả, rồi chẩn đoán | Hỏi về việc đã đo được và nguyên nhân của nó |
| CLV của khách đang còn mua là bao nhiêu? | Mô tả (có công thức) | Dự đoán | Số lần mua còn lại phải ước lượng |
| Nếu giảm giá 10% thì bán thêm bao nhiêu? | Đề xuất | Dự đoán | Chưa có phương án để so và tiêu chí để chọn |

**Khám phá ↔ xác nhận** (cách làm việc): khám phá là đi tìm giả thuyết, xác nhận là kiểm giả thuyết. Mô tả và chẩn đoán ban đầu thường là khám phá, dự đoán và đề xuất thường là xác nhận, nhưng đây chỉ là quy tắc kinh nghiệm: một thử nghiệm A/B thuộc chẩn đoán mà là xác nhận. Không dùng cùng một bộ dữ liệu vừa để tìm ra giả thuyết vừa để xác nhận nó. Đừng nhầm với **khám phá ↔ giải thích** (mục đích vẽ: cho mình hay cho người khác).

### Loại hình chi phối cả bốn bước SOAR

| Loại hình | S | O | A | R |
|---|---|---|---|---|
| Mô tả | Đại lượng, đối tượng, thời gian, nhóm so sánh | Ghi nhận đầy đủ; định nghĩa chỉ số | Tổng hợp; kiểm phép gộp, phạm vi | Trạng thái, mẫu hình, chênh lệch; không diễn giải nguyên nhân |
| Chẩn đoán | Kết quả cần giải thích + các giả thuyết | Kết quả, yếu tố, trình tự thời gian, nhóm đối chiếu | Khoanh vùng, phân rã, kiểm chứng; xét giải thích thay thế | Phân biệt liên hệ / đóng góp / nhân quả; nêu mức chắc chắn |
| Dự đoán | Biến mục tiêu chưa biết và thời điểm dùng dự đoán | Dữ liệu có kết quả đã biết; chỉ đầu vào có sẵn lúc dự đoán | Đánh giá ngoài mẫu; chống rò rỉ, quá khớp | Dự đoán kèm bất định, hiệu năng, điều kiện dùng |
| Đề xuất | Phương án, mục tiêu, ràng buộc, rủi ro | Chi phí, nguồn lực, hệ quả, bất định | Đánh giá phương án, mô phỏng, tối ưu; độ nhạy | Phương án, đánh đổi, giả định, điều kiện |
| Thích ứng/tự chủ | Chính sách, quyền hạn, ngưỡng giám sát | Dữ liệu cập nhật, hành động đã làm, phản hồi | Theo dõi, học, cập nhật, kiểm tra an toàn | Trạng thái vận hành, nhật ký, cảnh báo, cơ chế chuyển giao |

## 8. Ba mức kết luận chẩn đoán

Cùng một phát hiện viết ở ba mức:
- **Liên hệ:** "Cửa hàng nhiều nhân viên hơn có doanh thu cao hơn."
- **Đóng góp:** "Chênh lệch doanh thu giữa hai nhóm chủ yếu đến từ số giao dịch, không phải giá trị giao dịch."
- **Nhân quả:** "Thêm một nhân viên ca trưa làm doanh thu tăng khoảng X đồng mỗi tuần." (chỉ khi có thử nghiệm hoặc thiết kế bán thực nghiệm phù hợp)

**Kiểm một kết luận dựa vào nhóm đối chứng (sai biệt-trong-sai biệt):**
1. So khoảng cách giữa hai nhóm ở *từng kỳ* trước sự kiện. So mức trung bình cả giai đoạn không cho biết hai nhóm có đi cùng nhịp không.
2. Phép thử giả dược: làm lại phép tính cho từng đơn vị đối chứng như thể nó chịu sự kiện. Chỉ vài đơn vị thì kết quả là bằng chứng bổ sung, không tính được giá trị p có ý nghĩa.
3. Xét hồi quy về trung bình: chọn các đơn vị tệ nhất để can thiệp thì kỳ sau chúng thường khá lên dù không ai làm gì.

Phân rã (drill-down, phễu, cohort, DuPont, giá–lượng, lượt truy cập × tỷ lệ chuyển đổi × giá trị đơn) chỉ ra thay đổi **nằm ở đâu**, chưa nói **vì sao**. Khi hai thành phần cùng đổi, tổng tác động riêng không bằng thay đổi thật; phần chênh là **phần tương tác**, ghi thành một dòng riêng.

## 9. Câu hỏi mẫu theo chức năng

| Chức năng | Mô tả | Chẩn đoán | Dự đoán | Đề xuất |
|---|---|---|---|---|
| Tiếp thị | Tỷ lệ chuyển đổi theo kênh quý này? | Vì sao chuyển đổi kênh X giảm? | Khách nào có khả năng rời bỏ tháng tới? | Phân bổ ngân sách giữa các kênh thế nào? |
| Kế toán | Chi phí nào vượt dự toán? | Vì sao chênh lệch giá vốn tăng? | Khả năng bị kiểm toán thuế? | Nên thuê ngoài hay tự làm? |
| Tài chính | ROE năm nay so với ngành? | ROE giảm do biên, vòng quay hay đòn bẩy? | Dòng tiền 6 tháng tới? | Danh mục đầu tư nào trong giới hạn rủi ro? |
| Vận hành | Tỷ lệ giao đúng hạn tuần trước? | Vì sao đơn trễ tăng ở kho B? | Nhu cầu tồn kho mùa cao điểm? | Lịch nhân sự/tuyến giao tối ưu? |
