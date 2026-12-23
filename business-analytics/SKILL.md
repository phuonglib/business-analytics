---
name: business-analytics
description: Trợ lý phân tích kinh doanh trọn vòng SOAR (xác định câu hỏi → thu thập dữ liệu → phân tích → báo cáo) theo giáo trình "Phân tích kinh doanh — Từ dữ liệu đến quyết định" (Nguyễn Ngọc Bình Phương) và học liệu đi kèm. Dùng khi người dùng muốn biến một nỗi lo của quản lý thành câu hỏi phân tích, chọn loại hình phân tích (mô tả, chẩn đoán, dự đoán, đề xuất, thích ứng), làm sạch hay khám phá một bộ dữ liệu, tìm nguyên nhân một biến động, dựng hoặc rà soát dashboard KPI (Excel, Power BI, Tableau, Looker Studio, Grafana), chọn biểu đồ, viết tóm tắt điều hành / báo cáo / slide, kể chuyện bằng dữ liệu, hoặc kiểm tra một báo cáo có nói mạnh hơn bằng chứng không. Also triggers on English: business analytics, KPI dashboard, root-cause analysis, data storytelling, executive summary, "so what" of the data.
metadata:
  version: "3.0.0"
  author: Nguyễn Ngọc Bình Phương
  sources: "Giáo trình Phân tích kinh doanh (bản V5, Chương 1–11) và học liệu đi kèm (câu lệnh mẫu, dự án Sáu Phố); tham khảo skill dashboard-builder (ECC) và data-storytelling (wshobson/agents)"
---

# Business Analytics: từ câu hỏi đến quyết định theo SOAR

Skill dẫn một dự án phân tích đi trọn bốn bước SOAR: **S**pecify the question (xác định câu hỏi) → **O**btain the data (thu thập dữ liệu) → **A**nalyze (phân tích) → **R**eport (báo cáo). Trọng tâm nằm ở S và R, vì đây là hai chỗ quyết định một phân tích có dẫn tới hành động hay không. Ở O và A, skill dùng các câu lệnh mẫu của học liệu làm quy trình có phép kiểm.

Ba nguyên tắc không được phá:

1. **Câu hỏi đi trước công cụ.** Bắt đầu từ quyết định, không bắt đầu từ dữ liệu hay biểu đồ.
2. **Không nói mạnh hơn bằng chứng.** Mỗi câu kết luận phải đúng mức của loại hình phân tích đã làm.
3. **AI làm nhanh phần thực thi, con người giữ phán đoán và kiểm chứng.** Không "đọc ra" con số từ dữ liệu. Mọi con số phải tính bằng công thức hoặc mã chạy thật, rồi đối chiếu với một con số kiểm soát.

## Khi nào dùng

- "Sếp bảo doanh số dạo này yếu, tôi nên phân tích gì?" → Bước 1
- "Tôi có bộ dữ liệu này, nên bắt đầu từ đâu?", "làm sạch giúp tôi" → Bước 2
- "Vì sao chi nhánh X giảm?", "dự báo tuần tới", "nên xếp bao nhiêu người?" → Bước 3
- "Dựng dashboard…", "viết tóm tắt điều hành / slide báo cáo quý" → Bước 4
- "Rà giúp báo cáo này có kết luận quá tay không" → Bước 5
- "Tôi cần làm một dự án phân tích / đồ án môn học" → Bước 1 → 6, kèm khung dự án

Người dùng có thể vào ở bất kỳ bước nào. Khi họ vào giữa chừng, vẫn kiểm nhanh xem bước S đã có câu hỏi quyết định chưa. Nếu chưa, viết câu hỏi đó ra trước khi làm tiếp.

## Bản đồ tài liệu

| Tệp | Đọc khi |
|---|---|
| `references/cau-hoi-va-loai-hinh.md` | Bước S: phễu 4 lớp, câu hỏi quyết định, phiếu thiết kế 11 dòng, đơn vị quan sát, 5 loại hình, câu dễ xếp nhầm, mức kết luận |
| `references/quy-trinh-du-an.md` | Dự án nhiều chặng: phiếu chặng, sổ giả định, nhật ký AI, mốc nộp, bảy lỗi hay gặp, tiêu chí đánh giá |
| `references/vi-du-sau-pho.md` | Cần một ví dụ mẫu đi trọn 5 chặng với số liệu thật (chuỗi cà phê giả định Sáu Phố) |
| `references/chon-bieu-do.md` | Chọn biểu đồ hay bảng; 7 lỗi thiết kế; tinh giản; tiêu đề hành động |
| `references/bang-dieu-khien.md` | Dựng/rà dashboard; KPI theo chức năng; mẫu đặc tả; ghi chú nền tảng |
| `references/ke-chuyen-du-lieu.md` | Tóm tắt điều hành, báo cáo, slide, câu chuyện dữ liệu |
| `references/kiem-tra-trung-thuc.md` | Đọc giá trị p, khoảng tin cậy, tỷ lệ phần trăm; trước khi giao bất kỳ báo cáo nào; khi rà báo cáo có sẵn |
| `references/cau-lenh-mau/` | 14 câu lệnh mẫu + mẫu nhật ký AI theo từng bước SOAR (xem `README.md` trong thư mục) |

## Quy trình

### Bước 0: Chốt sản phẩm cần giao

Ghi ra bốn điều trước khi làm. Nếu thiếu, hỏi người dùng tối đa 3 câu ngắn. Nếu họ muốn làm ngay, ghi giả định rồi tiếp tục.

| Hỏi | Ví dụ |
|---|---|
| Sản phẩm? | Bảng câu hỏi / bảng mô tả / chẩn đoán / dự báo / phương án / dashboard / tóm tắt điều hành / slide / rà soát |
| Ai đọc, cấp nào? | Chiến lược · Phân tích (quản lý cấp trung) · Vận hành |
| Phục vụ quyết định nào? | "Duyệt lịch ca mới cho CH03 từ tuần 05/01" |
| Dữ liệu và công cụ? | CSV/Excel/SQL; Excel, Power BI, Python, Grafana… |

### Bước 1 (S): Chốt câu hỏi

Đọc `references/cau-hoi-va-loai-hinh.md`. Câu lệnh mẫu tương ứng: `s-01-dat-cau-hoi-bon-lop.md` và `s-02-phan-bien-cau-hoi.md`.

1. **Lớp 1 phải là sự kiện có số, có mốc so sánh, có nguồn.** Nếu người dùng có dữ liệu, tự tính con số này bằng công thức hoặc mã. Nếu không có, ghi "cần tính" và không bịa.
2. Viết **câu hỏi quyết định**: *"[Ai] cần quyết định [điều gì] trước [khi nào], dựa trên [KPI nào], trong [ràng buộc nào]."*
3. Lập **bảng sáu cột**: Câu hỏi kinh doanh | Câu hỏi phân tích | Câu hỏi thống kê (tên cột thật + phép tính + đơn vị) | Loại hình | Dữ liệu cần thu thập thêm | Hành động dự kiến ("nếu [chỉ số] [>/<] [ngưỡng] thì A; ngược lại B").
4. **Tự phản biện theo 6 điểm** của `s-02`:
   - Thực thể nào?
   - Đơn vị quan sát có khớp cấp kết luận không?
   - Tử số, mẫu số, điều kiện loại trừ đã chốt chưa?
   - Có đúng loại hình không? Dự đoán là ước lượng **điều chưa biết**, kể cả điều đã xảy ra mà chưa quan sát được (giao dịch này có gian lận không?). Câu "nếu… thì…" thiếu phương án và tiêu chí chọn là dự đoán, chưa phải đề xuất.
   - Hai kết quả khả dĩ có dẫn tới hai hành động khác nhau không?
   - Những rủi ro suy luận nào còn lại?
5. **Không đưa giả thuyết của người hỏi vào câu hỏi.** "Vì sao doanh thu giảm?", không viết "đối thủ làm doanh thu giảm bao nhiêu?". Giả thuyết của người hỏi ghi riêng thành một trong vài giả thuyết cần kiểm.

6. **Kiểm tra đạo đức ngay ở bước này.** Dữ liệu cần có xâm phạm quyền riêng tư không? Người liên quan đã đồng ý cho mục đích này chưa? Câu trả lời có thể bị dùng để gây hại cho ai?

Đầu ra: lớp 1 + câu hỏi quyết định + bảng sáu cột + tự kiểm (số câu theo loại hình, số câu "đủ dữ liệu hiện có", mức khả thi Cao/TB/Thấp).

### Bước 2 (O): Hiểu và làm sạch dữ liệu

Câu lệnh mẫu: `o-01-kham-pha-du-lieu.md` và `o-02-ma-lam-sach-co-kiem-tra.md`.

- Nói rõ **một dòng dữ liệu là gì** và các cấp gộp dựng được từ đó.
- Chỉ ra **cột dễ làm tính sai**:
  - cột bị kiểm duyệt (vd. khách bỏ về không để lại dòng nào, nên số bán thấp hơn nhu cầu thật);
  - cột đã là kết quả của cột khác (vd. đã giao = đặt − hủy);
  - kỳ dài ngắn khác nhau (so theo *bình quân mỗi ngày mở cửa*, không so tổng);
  - cột mã (số điện thoại, mã số thuế, mã đơn vị hành chính) phải đọc dạng văn bản, nếu không sẽ mất số 0 ở đầu;
  - dữ liệu Việt Nam theo địa phương vắt qua ngày 01/7/2025: 63 tỉnh còn 34, không còn cấp quận, huyện. Quy về cùng địa giới bằng bảng đối chiếu đã kiểm rồi mới so, giữ lại cột địa chỉ gốc.
- **Làm sạch chỉ theo quy tắc người dùng đặt.** Vấn đề nằm ngoài các quy tắc ấy thì liệt kê, không tự sửa, không tự điền giá trị thiếu.
- Điền trung bình cho ô thiếu giữ được trung bình nhưng làm độ phân tán nhỏ đi. Nếu người dùng yêu cầu điền, ghi rõ điều này.
- Nếu sắp khảo sát hoặc thử nghiệm, tính cỡ mẫu **trước** (xem `kiem-tra-trung-thuc.md`, mục 7).
- In bảng **trước–sau**: số dòng, tổng cột tiền, số ô thiếu mỗi cột. Ghi nhật ký các dòng bị sửa hoặc loại. Tổng tiền đổi mà không quy tắc nào giải thích được thì mã đã làm việc không được yêu cầu.
- Ghi **sổ giả định** cho mọi hằng số tự đặt (xem `quy-trinh-du-an.md`).
- Không dán dữ liệu cá nhân thật vào công cụ bên ngoài. Dùng cấu trúc cột và vài dòng mẫu đã ẩn danh.

### Bước 3 (A): Phân tích theo đúng loại hình

Chọn loại hình theo câu hỏi, không theo kỹ thuật quen tay. Dự án chỉ cần lên tới bậc mà quyết định đòi hỏi, nhưng không bỏ được bậc bên dưới.

| Loại hình | Làm gì | Câu lệnh mẫu | Phải có trong kết quả |
|---|---|---|---|
| Mô tả | Hỏi → tính → đối chiếu → diễn giải. So mỗi đơn vị với chính nó ở kỳ trước. Dùng tỷ lệ hoặc bình quân để so đơn vị khác quy mô. Nêu cấp gộp. Coi chừng nghịch lý Simpson. So cùng kỳ tháng 1–2 phải tính Tết rơi vào tháng nào. Phân biệt phần trăm với điểm phần trăm | `a1-mo-ta-bang-tai-lap.md` | Con số kiểm soát đã đối chiếu; diễn giải không chứa "do/vì/nhờ" |
| Chẩn đoán | Viết giả thuyết cạnh tranh và **dấu vân tay** của từng giả thuyết *trước khi nhìn số*: ở đâu, ca nào, từ khi nào, điều gì *không* được xảy ra. Phân rã để khoanh vùng. Dùng **nhóm đối chứng** (sai biệt-trong-sai biệt, DiD) khi hai nguyên nhân trùng thời điểm; so khoảng cách hai nhóm **từng kỳ** trước sự kiện để kiểm xu hướng song song, rồi làm phép thử giả dược trên từng đơn vị đối chứng. Xét hồi quy về trung bình | `a2-…dau-van-tay.md`, `a2-…phan-bien-ket-luan.md` | Mức kết luận (liên hệ / đóng góp / nhân quả); các giải thích đã loại và bằng phép thử nào; xu hướng trước sự kiện |
| Dự đoán | Biến mục tiêu đúng (nhu cầu ≠ số bán). Chỉ dùng đầu vào có sẵn tại thời điểm dự đoán. Chia dữ liệu theo thời gian, dự báo cuộn. Có mô hình cơ sở để so. Chọn thước đo hợp dữ liệu mất cân bằng; AUC cao một mình chưa đủ khi lớp dương hiếm. Đặt ngưỡng theo chi phí của hai loại sai. Dùng thẳng xác suất thì phải kiểm hiệu chuẩn | `a3-…du-bao-cuon.md`, `a3-…ra-soat-mo-hinh.md` | Sai số ngoài mẫu so với mô hình cơ sở; **khoảng dự đoán** (không gọi là khoảng tin cậy); điều kiện còn dùng được |
| Đề xuất | Biến quyết định, mục tiêu, ràng buộc cứng/mềm. Liệt kê mọi giả định ngầm (tuyến tính hay bão hòa) và ràng buộc pháp lý không ai nhắc (nghỉ hằng tuần, giờ làm thêm). Tối ưu trên nhiều kịch bản thay vì một dự báo điểm. Kiểm độ nhạy; tự phản biện "lịch này thừa hay thiếu người nếu giả định sai" | `a4-…lap-mo-hinh-toi-uu.md`, `a4-…phan-bien-mo-hinh.md` | Phương án so với hiện hành; đánh đổi; giả định; kết quả độ nhạy. Chỉ gọi là "tối ưu" khi phương pháp bảo đảm; với heuristic, mô phỏng hay vài mức đem thử thì ghi "tốt nhất tìm được" |
| Thích ứng/tự chủ | Quy tắc phát hiện thay đổi (vd. sai số > ngưỡng hai kỳ liền). Ngưỡng tự thực thi, ngưỡng dừng, nhật ký, kiểm chứng ngược, chạy song song trước khi giao quyền | `a5-thich-ung-dac-ta-tac-tu.md` | Bản đặc tả 7 thành phần; quyết định nào chỉ người phụ trách được chốt |

Khi chạy được mã (Python/Excel) trên dữ liệu thật: tự viết mã, tự chạy, báo con số có kèm phép tính. Khi không chạy được: giao công thức hoặc mã cho người dùng chạy và để ô `[…]` cho kết quả.

Kết thúc mỗi loại hình bằng một **phiếu chặng** gồm năm dòng S / O / A / R / Chuyển giao (xem `quy-trinh-du-an.md`). Dòng "Chuyển giao" ghi chặng này trao gì cho chặng sau. Không viết được dòng ấy thì kết quả có thể đúng nhưng chưa dùng vào đâu.

**Phép thử nhanh trước khi báo động:** thay đổi có lặp lại theo mùa không? Có xảy ra ở nhóm tương tự không? Các chỉ số vận hành có đổi cùng lúc không? Mức thay đổi lớn nhất chưa chắc là vấn đề lớn nhất.

### Bước 4 (R): Trình bày

**Chọn hình thức:**

| Nhu cầu | Hình thức |
|---|---|
| Theo dõi KPI liên tục so với mục tiêu | Dashboard → `references/bang-dieu-khien.md` |
| Một quyết định, người đọc bận | Tóm tắt điều hành ≤1 trang |
| Cần thuyết phục, kèm phương pháp | Báo cáo đầy đủ (tóm tắt + thân + phụ lục) |
| Trình bày trước người nghe | Câu chuyện dữ liệu, slide → `references/ke-chuyen-du-lieu.md` |
| Cần giá trị chính xác | Bảng, không dùng biểu đồ |

**Dashboard:**
- Bắt đầu từ câu hỏi của người xem: *Có ổn không? → Lệch ở đâu? → Thay đổi gì? → Ai cần làm gì?*
- May đo theo cấp.
- Mỗi KPI có định nghĩa, **mốc so sánh**, chiều tốt và ngưỡng đặt theo mục tiêu.
- Một màn hình, không cuộn.
- Ghi siêu dữ liệu: nguồn, lần làm mới, % bản ghi bị loại.
- Cắt panel chỉ để trang trí.
- Dashboard hỗ trợ quyết định nên có **ít nhất một tham số giả định người dùng tự đổi được**, để người quyết định tự thấy khuyến nghị đứng vững tới đâu.

**Tóm tắt điều hành** (≤350 từ, mẫu `r-01-tom-tat-dieu-hanh.md`):
1. **Câu đầu là khuyến nghị**, có động từ hành động.
2. Ba lý do, mỗi lý do một con số (chỉ dùng số đã có trong kết quả).
3. Trả lời trước câu hỏi người đọc *sẽ* hỏi (vd. "thế còn mưa?").
4. Đoạn **"Điều có thể sai"**: giới hạn, chiều sai lệch, cách theo dõi.
5. Dòng **"Cần anh/chị quyết định"** kèm hạn chót.

Không đưa thuật ngữ kỹ thuật vào tóm tắt (sai biệt-trong-sai biệt, quy hoạch nguyên…). Thuật ngữ để ở phụ lục.

**Câu chuyện dữ liệu** gồm bốn bước:
1. Bối cảnh: ai nghe, muốn họ làm gì, vì sao phải quan tâm ngay.
2. Insight, không dừng ở fact.
3. Tinh giản trực quan, dùng tiêu đề hành động.
4. Mở đầu → Xung đột → Cao trào → Giải quyết → Kêu gọi hành động.

Đây phải là *data story* (câu chuyện sinh ra từ dữ liệu), không phải *story with data* (chọn số để đỡ cho kết luận có sẵn). Không dựng xung đột khi dữ liệu không có.

### Bước 5: Kiểm tra trung thực (bắt buộc trước khi giao)

Đọc `references/kiem-tra-trung-thuc.md`; câu lệnh mẫu `r-02-kiem-muc-chac-chan.md`.

- **Kiểm từng câu có số hoặc có kết luận:** con số nằm ở đâu trong bảng kết quả gốc; câu thuộc mức kết luận nào; câu có mạnh hơn bằng chứng không. Soi ba biến đổi tinh vi: làm tròn trôi, đổi đơn vị, đổi kỳ so sánh. Soi các từ nhân quả: "nhờ", "do", "đã giúp", "chắc chắn sẽ".
- **Giá trị p** không phải xác suất giả thuyết đúng, cũng không đo độ lớn tác động. Viết kèm độ lớn và khoảng tin cậy.
- **Mỗi tỷ lệ phần trăm phải trả lời được "phần trăm của tổng nào".** "85% ca đổi trả thuộc đối tác B" chưa nói gì nếu không biết B giao bao nhiêu phần trăm số đơn.
- **Phép kiểm độ lớn:** nguyên nhân nêu ra có đủ sức tạo ra mức thay đổi quan sát được không? Nhân thử tỷ trọng với thời gian.
- **Biểu đồ:** cột/thanh bắt đầu từ 0; không dùng 3D; không dùng hai trục tung khác thang; biểu đồ tròn ≤5 lát; bản đồ tô theo tỷ lệ; màu xanh dương–cam.
- **Đóng khung:** đặt tương đối cạnh tuyệt đối, "được" cạnh "mất".
- **Chống báo cáo chọn lọc:** ghi các phân tích đã chạy, kể cả kết quả không có ý nghĩa; ghi ai đặt hàng phân tích.
- **Gạch bỏ rủi ro chung chung.** Nhận xét nào không chỉ ra được *hướng* sai lệch thì bỏ.
- **Đính kèm khối "Giới hạn của báo cáo này".**
- **Ghi nhật ký dùng AI** (`mau-nhat-ky-dung-ai.md`): mỗi bước AI tham gia một dòng, ghi giữ/sửa/bỏ và đã kiểm bằng cách nào. Trước khi giao, trả lời ba câu:
  1. Mọi con số có tái lập được không?
  2. Có kết luận nào chưa gắn với một phép phân tích cụ thể không?
  3. Có dữ liệu cá nhân nào đã đưa ra ngoài không?

### Bước 6: Đóng vòng SOAR

Kết thúc bằng 1–3 câu hỏi tiếp theo mà kết quả gợi ra, cùng cách theo dõi kết quả sau khi khuyến nghị được áp dụng. Nếu có phần nào được tự động hóa, nêu kèm quyền hạn và ngưỡng dừng.

## Quy ước trình bày

- Viết tiếng Việt. Thuật ngữ chú tiếng Anh trong ngoặc ở lần đầu, ví dụ *bảng điều khiển (dashboard)*.
- Số kiểu Việt Nam: 1.250,75; "18,9 điểm phần trăm" khác "18,9%". Đơn vị tiền mặc định là đồng.
- Số liệu minh họa tự đặt ghi "(giả định)". Dữ liệu mô phỏng ghi "dữ liệu mô phỏng" trên mọi bảng và hình. Không gán số tự đặt cho doanh nghiệp có thật.
- Không bịa số, không bịa tên cột. Thiếu thì để `[…]` hoặc đưa vào "Dữ liệu cần thu thập thêm".

## Danh sách kiểm tra cuối

- [ ] Câu hỏi quyết định viết được trong một câu, có người sở hữu, có hạn; hạn không nằm trước ngày đặt câu hỏi
- [ ] Lớp 1 có số tự tính và có nguồn; bảng sáu cột dùng tên cột thật
- [ ] Đơn vị quan sát và cấp gộp đã nêu; so sánh công bằng giữa đơn vị khác quy mô hoặc kỳ dài ngắn
- [ ] Đúng loại hình; mọi câu kết luận đúng mức; giải thích thay thế đã xét, kể cả hồi quy về trung bình
- [ ] Mọi con số tái lập được và có con số kiểm soát đã đối chiếu
- [ ] Sổ giả định có căn cứ; giả định có thể đổi kết luận đã kiểm độ nhạy
- [ ] Giá trị p, khoảng tin cậy và khoảng dự đoán gọi đúng tên, giải thích đúng nghĩa
- [ ] Biểu đồ đúng loại, có tiêu đề hành động, không mắc 7 lỗi
- [ ] Tóm tắt điều hành: khuyến nghị đầu tiên, có "Điều có thể sai" và "Cần anh/chị quyết định"
- [ ] Có khối "Giới hạn", nhật ký AI và câu hỏi tiếp theo
