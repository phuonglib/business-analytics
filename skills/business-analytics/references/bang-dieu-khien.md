# Bảng điều khiển (dashboard)

Nguồn: Giáo trình Phân tích kinh doanh, Chương 6 (Bảng 6.1, 6.3) và Chương 10 (Bảng 10.3); khung "câu hỏi của người vận hành" phỏng theo skill dashboard-builder (ECC).

Bảng điều khiển là **hình thức trình bày**, không phải loại hình phân tích. Nó thường chứa kết quả mô tả nên mang mọi giới hạn kết luận của mô tả. Vì được nhìn mỗi sáng, những giới hạn ấy dễ bị quên nhất.

## 1. Quy trình bảy bước

### Bước 1: Câu hỏi của người xem (không bắt đầu từ bố cục)

Viết ra, theo đúng cấp người xem, các câu dashboard phải trả lời:

| Nhóm câu hỏi | Kinh doanh (chiến lược/chiến thuật) | Vận hành / hệ thống |
|---|---|---|
| Có ổn không? | KPI chính so với mục tiêu, kỳ trước | Sức khỏe, khả dụng, SLA |
| Lệch ở đâu? | Vùng, chi nhánh, sản phẩm, kênh nào kéo tụt | Nút thắt, hàng đợi, vụ tồn |
| Thay đổi gì? | Xu hướng, đảo chiều, cohort khác thường | Đột biến, sự cố, lần triển khai mới |
| Ai cần làm gì? | Ngoại lệ được xếp hạng, gắn người phụ trách | Cảnh báo theo ngưỡng, danh sách việc |

Nếu không viết được câu hỏi cho một panel → không có panel đó.

### Bước 2: Xác định cấp và khán giả

| Khía cạnh | Chiến lược | Phân tích (chiến thuật) | Vận hành |
|---|---|---|---|
| Người xem | Lãnh đạo cấp cao | Quản lý cấp trung, đội kế hoạch | Nhân viên ca, điều phối |
| Mục tiêu | Toàn cảnh, quyết định chiến lược | Đào sâu, tìm nguyên nhân | Giám sát thời gian thực, phản ứng nhanh |
| Tần suất làm mới | Quý / tháng | Tuần / tháng | Thời gian thực / theo ca |
| Lối kể | Giải thích: ít hình, một thông điệp | Khám phá: tương quan, ngoại lai | Cảnh báo: thấy là làm |
| Bố cục | KPI lớn góc trên trái; ≤6–7 vùng | Tương tác cao; drill-down; so YOY (tháng 1–2 phải tính Tết) | Tối giản ≤3–4 vùng; màu ngưỡng |
| Biểu đồ | Thanh, sparkline, bullet, thác nước | Phân tán, bong bóng, chuỗi thời gian, bản đồ nhiệt | Mũi tên lên/xuống, đèn ngưỡng, danh sách |

Ba lớp của cùng một bảng (Eckerson): lớp **theo dõi** (KPI dạng đồ thị) → lớp **phân tích** (dữ liệu đa chiều để khoan) → lớp **quản lý** (chi tiết vận hành để hành động).

### Bước 3: Chọn KPI từ quyết định

Mỗi KPI gắn với **một quyết định của đúng người xem** (giám đốc tiếp thị: doanh số theo vùng; giám đốc tài chính: tiền mặt và nghĩa vụ nợ). Với mỗi KPI, điền thẻ:

```
KPI: [tên]
Quyết định phục vụ: [...]
Định nghĩa: tử số = [...]; mẫu số = [...]; loại trừ = [...]; đơn vị = [...]
Đơn vị quan sát / cấp gộp: [...]
Mốc so sánh: [mục tiêu | kỳ trước | cùng kỳ năm trước | chuẩn ngành | trung bình đơn vị cùng loại]
Chiều tốt: [cao hơn tốt | thấp hơn tốt | trong khoảng]
Ngưỡng: đỏ < [...] ≤ vàng < [...] ≤ xanh   (đặt theo mục tiêu kinh doanh, KHÔNG theo % khoảng giá trị mặc định của phần mềm)
KPI đối trọng: [KPI kéo ngược chiều cần đặt cạnh, vd. fill rate ↔ vòng quay tồn kho]
Nguồn dữ liệu / tần suất làm mới: [...]
```

Một KPI không có mốc so sánh là "bảng số có màu", chưa phải công cụ quyết định.

Số lượng: 8–12 KPI trên một màn hình là trần; dashboard chiến lược nên ít hơn.

### Bước 4: Nghiên cứu nền tảng đích

Trước khi dựng, xem dashboard có sẵn (nếu có) để theo quy ước: cấu trúc tệp (JSON Grafana, .pbix, workbook), ngôn ngữ truy vấn (DAX, SQL, PromQL, công thức Excel), biến/bộ lọc, cách đặt ngưỡng màu, bố cục section. Xem mục 5.

### Bước 5: Dựng bảng tối thiểu dùng được

Bố cục mặc định (đọc theo hình chữ Z, chỉ số quan trọng nhất ở góc trên trái):

```
┌───────────────────────────────────────────────────────────────┐
│ Tiêu đề hành động · Kỳ: [..] · Làm mới: [..] · Nguồn: [..]    │
├──────────┬──────────┬──────────┬──────────┬───────────────────┤
│ KPI 1    │ KPI 2    │ KPI 3    │ KPI 4    │ Bộ lọc toàn bảng  │
│ giá trị  │ giá trị  │ giá trị  │ giá trị  │ (kỳ, vùng, kênh)  │
│ ▲/▼ vs mốc + sparkline                    │                   │
├──────────┴──────────┴─────────┬───────────┴───────────────────┤
│ Xu hướng KPI chính vs mục tiêu│ Phân rã: đâu đang kéo lệch     │
│ (đường + vạch mục tiêu)       │ (thanh xếp giảm dần/thác nước) │
├───────────────────────────────┼────────────────────────────────┤
│ Ngoại lệ xếp hạng / việc cần  │ Khu vực đặc thù chức năng      │
│ làm (bảng, có người phụ trách)│ (phễu, cohort, dự báo…)        │
└───────────────────────────────┴────────────────────────────────┘
│ Ghi chú: định nghĩa KPI · % bản ghi bị loại · giới hạn kết luận│
```

Thứ tự section: **tổng quan → hiệu suất/xu hướng → phân rã/nguyên nhân cần xem → khu vực đặc thù**.

Nguyên tắc:
- **Một màn hình, không cuộn.** Không đủ chỗ → tách nhiều dashboard (Evans: 6–8 hình là trần).
- **Màu tiết chế:** một màu trung tính, một màu nhấn cho ngoại lệ; màu nhất quán theo danh mục trên mọi hình.
- **Bộ lọc** ghi rõ phạm vi: cấp dashboard (mọi hình đổi theo) hay cấp hình (chỉ một hình). Bản đồ/thanh có thể làm bộ lọc chéo.
- **Ba tầng:** dashboard → báo cáo chi tiết → khối tự phục vụ; cho phép khoan sâu và ghi chú.

### Bước 6: Cắt panel trang trí

Rà từng panel: trả lời câu hỏi nào ở Bước 1? Không trả lời → bỏ. Hai panel trả lời cùng câu → giữ một. Đồng hồ đo → thay bằng bullet graph.

### Bước 7: Bối cảnh hóa và siêu dữ liệu

Ghi ngay trên bảng: nguồn dữ liệu, lần làm mới cuối, tỷ lệ bản ghi bị loại khi nạp, giao dịch lớn bị loại trừ, định nghĩa KPI (tooltip hoặc chân trang). Một bảng đẹp với số sai làm mất niềm tin vào mọi bảng sau.

Kiểm tra với người dùng thật trước khi phát hành.

## 2. Mỗi loại kết quả trên dashboard cần gì đi kèm

| Kết quả | Hiển thị | Không được thiếu |
|---|---|---|
| Mô tả | KPI, xu hướng, cơ cấu | Phạm vi dữ liệu, cấp gộp; không ghi nguyên nhân |
| Cảnh báo bất thường (chờ chẩn đoán) | Đánh dấu điểm lệch | Nhãn "cần kiểm tra", chưa phải kết luận |
| Dự báo | Đường dự báo + dải | Khoảng dự đoán, sai số ngoài mẫu, ngày huấn luyện |
| Khuyến nghị | Hành động đề xuất | Giả định, đánh đổi, điều kiện còn đúng |
| Tự động hóa | Trạng thái hệ thống | Nhật ký hành động đã làm, ngưỡng chuyển cho người |

Khi cảnh báo còn chờ người đọc quyết định → vẫn là mô tả. Khi cảnh báo tự kích hoạt hành động (tự đặt hàng bổ sung) → đã là thích ứng/tự chủ, cần nhật ký và cơ chế dừng.

## 3. KPI tiêu biểu theo chức năng

| Chức năng | KPI | Ghi chú |
|---|---|---|
| Tiếp thị | Doanh thu; lead (MQL, SQL), tỷ lệ chuyển đổi lead; tỷ lệ chuyển đổi, thoát, bỏ giỏ; CLV; CAC; ROMI; churn; tăng trưởng YOY | CLV = Giá trị đơn bình quân × Biên LN gộp × Số lần mua trong vòng đời (khách còn đang mua thì số lần mua phải ước lượng, CLV thành dự đoán); CAC = Chi phí tiếp thị và bán hàng để có khách mới ÷ Khách mới, đặt cạnh CLV; ROMI = (Doanh số × %Biên LN gộp − Chi phí tiếp thị) ÷ Chi phí tiếp thị |
| Kế toán & Tài chính | ROA, ROS, vòng quay tài sản, nợ/vốn CSH, thanh toán hiện hành, thanh toán nhanh, P/E, P/B, P/S, dòng tiền | Hiện hành = TS ngắn hạn ÷ Nợ ngắn hạn; Nhanh = (TSNH − Tồn kho) ÷ Nợ ngắn hạn; ROE = Biên LN × Vòng quay TS × Đòn bẩy (DuPont) |
| Vận hành / Chuỗi cung ứng | Fill rate, vòng quay tồn kho, lead time, tỷ lệ hết hàng, chi phí lưu kho, UPT, APV, giao đúng hạn | Đặt fill rate cạnh vòng quay tồn kho (kéo ngược chiều) |
| Nhân sự | Số nhân sự, chi phí nhân viên, hài lòng, luân chuyển, vắng mặt, chi phí tuyển dụng, năng suất | Có KPI tại thời điểm, có KPI theo thời gian |
| Vận hành IT / dịch vụ | Vé theo trạng thái, nguồn, danh mục, tuổi; vi phạm SLA; thời gian phản hồi; downtime; vụ tồn quá N phút | Drill-down theo nhân viên/danh mục |
| Thương mại điện tử | Lượt truy cập × tỷ lệ chuyển đổi × giá trị đơn TB = doanh thu; phễu theo bước; cohort giữ chân | Phân rã đẳng thức để biết thay đổi nằm ở thành phần nào |

## 4. Bộ panel mẫu

**Doanh số bán lẻ (chiến thuật, theo tuần):** doanh thu thuần vs mục tiêu (bullet) · số hóa đơn và giá trị bình quân (sparkline, để tách "nhiều đơn hơn" với "đơn lớn hơn") · doanh thu theo chi nhánh xếp giảm dần · bản đồ nhiệt chi nhánh × tuần + sparkline · Pareto mặt hàng · danh sách chi nhánh dưới ngưỡng kèm người phụ trách.

**Tiếp thị số (phân tích):** chi phí & doanh thu theo kênh · CAC và ROMI theo kênh · phễu truy cập → giỏ → thanh toán (so hai kỳ) · cohort giữ chân theo tháng gia nhập · phân tán chi phí vs chuyển đổi theo chiến dịch.

**Tài chính (chiến lược, theo quý):** doanh thu, lợi nhuận ròng, dòng tiền hoạt động vs kế hoạch · thác nước lợi nhuận (kỳ trước → kỳ này) · cây DuPont ROE · thanh toán hiện hành/nhanh với ngưỡng · nợ/vốn CSH.

**Trung tâm hỗ trợ (vận hành, theo ca):** cuộc gọi theo loại sự cố theo giờ (cột chồng, màu nhất quán) · theo văn phòng · vụ chưa xử lý quá 15 phút xếp theo tuổi · % vi phạm SLA với đèn ngưỡng.

**Hệ thống kỹ thuật (Grafana/SigNoz, từ dashboard-builder):**
- Tổng quan: sức khỏe, khả dụng · Hiệu suất: độ trễ p50/p95/p99, thông lượng · Tài nguyên: CPU, bộ nhớ, đĩa, mạng · Rủi ro đặc thù dịch vụ.
- Kafka: số broker, partition thiếu bản sao, message in/out, consumer lag, áp lực đĩa/mạng.
- Elasticsearch: cluster health, shard allocation, độ trễ tìm kiếm, tốc độ index, JVM heap/GC.
- API gateway: request rate, p50/p95/p99, tỷ lệ lỗi, upstream health, kết nối đang mở.

## 5. Ghi chú theo nền tảng

**Excel (đội nhỏ chưa có BI):** bảng xoay + biểu đồ xoay + slicer; định dạng có điều kiện (thanh dữ liệu, thang màu, bộ biểu tượng; đặt lại ngưỡng biểu tượng theo mục tiêu, vì mặc định chia theo % khoảng giá trị); sparkline trong ô. Tách sheet: `Data` (bảng gốc, dạng Table) → `Calc` (công thức có tên) → `Dashboard`. Ghi ô "Làm mới lần cuối" và "Nguồn".

**Power BI:** mô hình sao (fact + dimension); measure DAX có tên tiếng Việt rõ nghĩa và mô tả; Card/KPI visual cho KPI kèm mục tiêu; bullet qua visual tùy chỉnh; bộ lọc cấp trang vs cấp visual; tooltip chứa định nghĩa; Key influencers / Decomposition tree cho lớp phân tích (nhớ: chỉ ra *ở đâu*, chưa phải *vì sao*).

**Tableau:** dashboard action làm bộ lọc chéo; parameter cho ngưỡng; LOD cho đúng cấp gộp; reference line cho mục tiêu.

**Looker Studio / Google Sheets:** trường tính toán ghi định nghĩa; bộ điều khiển phạm vi ngày; tránh blend dữ liệu khi cấp gộp khác nhau.

**Grafana / SigNoz:** JSON hợp lệ; row theo section; biến (`$service`, `$env`) cho bộ lọc phổ biến; đơn vị trên mọi panel; ngưỡng màu có ý nghĩa; khoảng thời gian và tần suất refresh mặc định hợp lý.

**HTML/React:** một màn hình 16:9 không cuộn ở desktop; thẻ KPI có giá trị + mốc + mũi tên + sparkline; màu bằng biến CSS, chế độ tối; alt text cho biểu đồ.

## 6. Mẫu đặc tả dashboard (giao trước khi dựng)

```markdown
# Đặc tả dashboard: [tên]

**Câu hỏi quyết định:** [Ai] cần quyết định [gì] trước [khi nào], dựa trên [KPI], trong [ràng buộc].
**Cấp:** Chiến lược | Phân tích | Vận hành   **Người xem:** [...]   **Làm mới:** [...]
**Nền tảng:** [...]   **Nguồn dữ liệu:** [...]   **Đơn vị quan sát:** [...]

## Câu hỏi người xem
1. Có ổn không? → [...]
2. Lệch ở đâu? → [...]
3. Thay đổi gì? → [...]
4. Ai cần làm gì? → [...]

## KPI (thẻ cho từng KPI)
| KPI | Định nghĩa | Mốc so sánh | Chiều tốt | Ngưỡng | Quyết định phục vụ |

## Panel
| # | Câu hỏi trả lời | Biểu đồ | Dữ liệu/measure | Tiêu đề hành động (mẫu) |

## Bộ lọc
| Bộ lọc | Phạm vi (toàn bảng / một hình) | Mặc định |

## Siêu dữ liệu hiển thị
Nguồn · Làm mới lần cuối · % bản ghi bị loại · Định nghĩa KPI · Giới hạn kết luận

## Đã cắt (và vì sao)
- [panel]: không trả lời câu hỏi nào của người xem
```

## 7. Danh sách kiểm tra dashboard

- [ ] Có câu hỏi quyết định và danh sách câu hỏi của người xem
- [ ] Cấp (chiến lược / phân tích / vận hành) khớp người xem, tần suất làm mới, số vùng
- [ ] Mỗi KPI có định nghĩa, mốc so sánh, chiều tốt, ngưỡng theo mục tiêu
- [ ] KPI kéo ngược chiều được đặt cạnh nhau
- [ ] Một màn hình, không cuộn; KPI quan trọng nhất ở góc trên trái
- [ ] Section nhóm rõ: tổng quan → hiệu suất → phân rã → đặc thù
- [ ] Mọi panel có tiêu đề, đơn vị; biểu đồ đúng loại, không lỗi thiết kế
- [ ] Màu: một màu nhấn, nhất quán, an toàn cho người mù màu
- [ ] Bộ lọc ghi rõ phạm vi; có drill-down cho cấp phân tích
- [ ] Có siêu dữ liệu: nguồn, lần làm mới, % bản ghi bị loại
- [ ] Không panel trang trí; không đồng hồ đo
- [ ] Không câu chữ nào trên dashboard diễn giải nguyên nhân khi chỉ có số mô tả
- [ ] (Nền tảng kỹ thuật) JSON/tệp hợp lệ; biến cho bộ lọc phổ biến; khoảng thời gian và refresh mặc định hợp lý
