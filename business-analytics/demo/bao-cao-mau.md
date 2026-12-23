# Demo: sản phẩm skill `business-analytics` giao cho người dùng

> **Dữ liệu mô phỏng.** Sáu Phố là chuỗi cà phê *giả định*. Mọi con số trong tệp này do `demo/tao-dashboard.py` tự tính lại từ CSV của học liệu và đã khớp bảy con số kiểm soát của học liệu (`01-mo-ta.py`, `02-chan-doan.py`). Riêng các con số của phương án xếp ca lấy từ `04-de-xuat.py`.

**Tin nhắn của người dùng:**

> (02/01/2026) "Tôi là giám đốc vận hành chuỗi Sáu Phố. Nửa cuối năm có cửa hàng đi xuống mà tôi chưa rõ là cửa hàng nào, nhân viên thì bảo chắc tại mưa. Dữ liệu ca làm việc, thời tiết và đơn ứng dụng của năm 2025 ở thư mục `du-lieu/`. Giúp tôi tìm ra vấn đề và làm một dashboard cùng một trang tóm tắt để cuối tuần này tôi chốt lịch ca."

Dưới đây là những gì tác tử làm theo từng bước của skill.

---

## Bước 0: Chốt sản phẩm

| Hỏi | Trả lời |
|---|---|
| Sản phẩm | Chẩn đoán + dashboard cấp phân tích + tóm tắt điều hành ≤1 trang |
| Người đọc | Giám đốc vận hành (cấp phân tích) |
| Quyết định | Lịch ca tháng 1/2026 |
| Dữ liệu / công cụ | 4 tệp CSV; Python (pandas) chạy được trên máy → tác tử tự tính |

## Bước 1 (S): Câu hỏi

**Lớp 1 (tự tính, nguồn: `ca-lam-viec.csv`):** doanh thu bình quân mỗi ngày mở cửa của CH03 ở quý III giảm 3,9% so với nửa đầu năm. Trong cùng kỳ, ba cửa hàng tăng, CH04 đi ngang và CH05 giảm 17,4%.

**Câu hỏi quyết định:** Giám đốc vận hành cần quyết định lịch ca và nhu cầu tuyển dụng của các cửa hàng trước kỳ xếp ca tuần 05/01/2026, dựa trên lãi ròng mỗi tuần (số dư đảm phí − lương), trong ràng buộc 2–7 nhân viên mỗi ca.

**Giả thuyết của người hỏi** ("chắc tại mưa") được ghi riêng thành H1. Câu hỏi không được viết theo kiểu "mưa làm giảm bao nhiêu?".

| Câu hỏi kinh doanh | Câu hỏi phân tích | Câu hỏi thống kê | Loại hình | Dữ liệu thêm | Hành động dự kiến |
|---|---|---|---|---|---|
| Cửa hàng nào lệch nhịp, từ khi nào? | DT bình quân/ngày mở cửa và tỷ lệ hủy đơn UD theo cửa hàng × kỳ (H1, Q3, Q4) | `sum(doanh_thu_vnd)/nunique(ngay)`; `sum(don_ud_huy)/sum(don_ud_dat)` theo `ma_cua_hang` × kỳ; đơn vị: đồng/ngày, % | Mô tả | Đủ dữ liệu hiện có | Nếu thay đổi có lời giải thích mùa vụ và tự hết thì theo dõi; ngược lại thì chẩn đoán |
| Vì sao CH03 đi lùi từ tháng 7? | Tỷ lệ hủy ca Trưa CH03, trước (1/1–30/6) và sau (1/7–30/9), so với nhóm đối chứng CH01, CH02, CH06 | Sai biệt-trong-sai biệt (DiD) của `don_ud_huy/don_ud_dat` theo `ca`; điểm % | Chẩn đoán | Đủ (bảng đơn từng dòng để kiểm cơ chế) | Nếu phần riêng của CH03 > 5 điểm % ở đúng một ca thì xử lý ca đó; ngược lại thì tìm nguyên nhân chung |
| Thiệt hại có đáng để thêm người không? | Số dư đảm phí mất mỗi tuần so với lương thêm một người ca Trưa | Ly hủy thêm × SDĐP + ly tại quầy mất × SDĐP; triệu đồng/tuần | Chẩn đoán → Đề xuất | Hoa hồng UD, giá vốn: **giả định** (sổ giả định) | Nếu thiệt hại > lương 0,98 triệu đồng/tuần thì tuyển bù; ngược lại giữ lịch |

Tự kiểm: 3 câu (1 mô tả, 1 chẩn đoán, 1 chẩn đoán → đề xuất); 3/3 câu thống kê "đủ dữ liệu", 1 câu dựa vào giả định; mức khả thi: Cao.

## Bước 2 (O): Dữ liệu

- **Đơn vị quan sát:** một ca của một cửa hàng trong một ngày (8.688 dòng). Không có ô thiếu.
- **Ba chỗ dễ tính sai:**
  - `ly_tai_quay` bị kiểm duyệt: khách bỏ về không để lại dòng nào;
  - `ly_ud_giao` đã trừ đơn hủy;
  - các kỳ dài ngắn khác nhau, nên dùng bình quân/ngày mở cửa thay cho tổng.
- **Con số kiểm soát** (đã đối chiếu): 8.688 dòng; doanh thu toàn chuỗi 50,13 tỷ đồng.

## Bước 3 (A): Phân tích

**Mô tả.** CH05 giảm mạnh nhất (−17,4%) nhưng là khu đại học nghỉ hè: hồi lại +6,9% ở quý IV, tỷ lệ hủy không tăng. CH03 giảm ít hơn (−3,9%) nhưng không tự hết (quý IV vẫn −1,3%) và tỷ lệ hủy tăng 5,2% → 11,7% → 13,8%. CH04 có tín hiệu riêng từ tháng 10 (hủy 5,0% → 13,9%), được ghi lại để mở cho bước thích ứng.

**Chẩn đoán** (dấu vân tay viết trước khi nhìn số):

| Giả thuyết | Dấu vân tay dự kiến | Kết quả | Kết luận |
|---|---|---|---|
| H1 Mưa | Ca Chiều/Tối, mọi cửa hàng | Mưa > 15 mm: tổng nhu cầu ca chiều tối −7,0% ở toàn chuỗi; khách chuyển từ tại quầy sang ứng dụng | Loại: sai ca, sai phạm vi |
| H2 Nhu cầu giảm | Đơn **đặt** giảm | Đơn đặt/ngày ca Trưa 48,1 → 49,0; DiD −1,2% | Loại |
| H3 Thiếu người ca Trưa | Nhân viên giảm đúng 1/7; tải, thời gian pha, tỷ lệ hủy tăng ở đúng ca Trưa | Nhân viên 4,0 → 3,0; pha 5,5 → 9,5 phút; hủy 6,6% → 25,4%; đối chứng 6,1% → 6,0% → riêng CH03 **+18,9 điểm %**; ba ca khác đứng yên | Khớp |

**Hai phép kiểm cho nhóm đối chứng.** Xu hướng song song, so từng tháng: khoảng cách tỷ lệ hủy ca Trưa giữa CH03 và đối chứng từ −0,9 đến 1,8 điểm trong tháng 1–6, từ 17,2 đến 22,5 điểm trong tháng 7–9. Phép thử giả dược trên CH01, CH02, CH06: 0,6; −1,4; 0,9 điểm.

**Cơ chế** (52.315 đơn): chờ dưới 5 phút thì hủy 3,2%; trên 14 phút thì hủy 67,7%.

**Mức kết luận:** đóng góp có đối chứng và trình tự thời gian, chưa phải thử nghiệm ngẫu nhiên.

```
PHIẾU CHẶNG 2 · CHẨN ĐOÁN
S  Vì sao CH03 đi lùi từ tháng 7/2025, trong khi chuỗi đi lên?
O  Ca làm việc CH03 + đối chứng CH01, CH02, CH06; 1/1–30/6 vs 1/7–30/9; thời tiết; 52.315 đơn UD.
A  Ba giả thuyết kèm dấu vân tay; phân rã theo ca; sai biệt-trong-sai biệt; nhóm lượng mưa; hủy theo thời gian chờ.
R  Ca Trưa mất một nhân viên từ 1/7: hủy +18,9 điểm % so với đối chứng; nhu cầu không giảm; mưa chỉ đổi kênh. Thiệt hại ước tính 5,03 triệu đồng/tuần.
Chuyển giao  Dự báo nhu cầu mỗi ca tuần 05/01 (đo bằng ly khách muốn mua) → xếp ca theo kịch bản.
```

**Sổ giả định** (dòng A2 được kiểm ngay trong demo bằng thanh trượt của dashboard):

| Mã | Giả định | Giá trị | Ảnh hưởng | Độ nhạy |
|---|---|---|---|---|
| A2 | Hoa hồng ứng dụng | 25% | SDĐP ly UD, thiệt hại/tuần | 20%: 5,30 · 30%: 4,76 · 35%: 4,49 triệu đồng/tuần, đều > 0,98 → khuyến nghị không đổi |
| A3 | Giá vốn mỗi ly | 13.500 đ | SDĐP mọi ly | 18.000 đ: 3,68 triệu đồng/tuần, vẫn gấp 3,8 lần lương → khuyến nghị không đổi |

## Bước 4 (R): Dashboard và tóm tắt điều hành

**Dashboard:** [`dashboard-ch03.html`](dashboard-ch03.html) (cấp phân tích, một màn hình).
- **Tiêu đề hành động** + nhãn "Dữ liệu mô phỏng" + siêu dữ liệu.
- **4 KPI**, mỗi KPI có mốc so sánh.
- **Bản đồ nhiệt** tỷ lệ hủy cửa hàng × tháng.
- **Thanh** thay đổi doanh thu, xếp theo giá trị, CH03 tô màu nhấn.
- **Biểu đồ dốc** tỷ lệ hủy theo ca.
- **Cột** hủy theo thời gian chờ.
- **Khối "Thử giả định"** có hai thanh trượt (hoa hồng, giá vốn).
- **Chân trang:** "Giới hạn" và "Định nghĩa & nguồn".

**Tóm tắt điều hành** (gửi giám đốc vận hành):

> **Khuyến nghị:** từ tuần 05/01/2026, tuyển bù một nhân viên ca Trưa cho CH03 và áp dụng lịch ca theo kịch bản (thêm một người ca Trưa mọi ngày, ca Sáng cuối tuần còn ba người).
>
> **Vì sao.** (1) CH03 đi lùi từ 1/7 cùng lúc ca Trưa mất một nhân viên: tỷ lệ hủy đơn ứng dụng ca Trưa tăng 18,9 điểm phần trăm so với ba cửa hàng đối chứng, trong khi số đơn khách đặt không giảm. (2) Thiệt hại ước tính 5,03 triệu đồng mỗi tuần, gấp khoảng năm lần lương thêm một người (0,98 triệu đồng/tuần). (3) Lịch đề xuất tăng lãi ròng kỳ vọng 6,11 triệu đồng/tuần và giảm ly bị hủy từ 384 xuống 114.
>
> **Về mưa.** Mưa làm khách tại quầy giảm ở ca chiều tối của mọi cửa hàng, nhưng khách chuyển sang đặt qua ứng dụng. Mưa không giải thích được việc chỉ ca Trưa của CH03 đi xuống.
>
> **Điều có thể sai.** Lợi ích là ước tính dựa trên mô hình. Mô hình chưa tính khách tại quầy bỏ về nên nhiều khả năng đánh giá thấp lợi ích. Kết luận vẫn đứng khi hoa hồng ứng dụng từ 20% đến 35% hoặc giá vốn lên 18.000 đ/ly. CH04 cũng có tỷ lệ hủy tăng từ tháng 10; đề nghị theo dõi riêng.
>
> **Cần anh/chị quyết định:** duyệt việc tuyển người và lịch ca trước Chủ nhật 04/01/2026 để kịp tuần 05/01. Trong lúc chờ tuyển, ca Trưa của CH03 dùng người làm thêm giờ hoặc điều từ cửa hàng khác.

## Bước 5: Kiểm tra trung thực

| Câu trong tóm tắt | Nguồn con số | Mức kết luận | Đánh giá |
|---|---|---|---|
| "đi lùi từ 1/7 cùng lúc ca Trưa mất một nhân viên" | Phân rã theo ca, DiD, xu hướng từng tháng | Đóng góp có đối chứng | Đúng mức. Bản nháp đầu viết "vì ca Trưa mất…" và đã được hạ thành "cùng lúc", vì đây không phải thử nghiệm |
| "18,9 điểm phần trăm" | `kep_huy` = 18,9 | Mô tả | Đúng; ghi "điểm phần trăm", không ghi "%" |
| "gấp khoảng năm lần" | 5,03 ÷ 0,98 = 5,1 | Mô tả | Đúng |
| "6,11 triệu đồng/tuần; 384 → 114" | `04-de-xuat.py` | Đề xuất (kỳ vọng trên 5 kịch bản) | Đúng; đã nói "kỳ vọng" và "ước tính" |

Biểu đồ: cột bắt đầu từ 0; không 3D; một màu nhấn cam trên nền xám; bản đồ nhiệt dùng thang một sắc độ.

## Nhật ký dùng AI

| Bước | Vai của AI | Câu lệnh mẫu | Dữ liệu đưa cho AI | Giữ / sửa / bỏ | Đã kiểm bằng |
|---|---|---|---|---|---|
| S | Đối tác tư duy | `s-01`, `s-02` | Từ điển cột | Giữ 3 chuỗi câu hỏi; tách "chắc tại mưa" thành H1 | Đối chiếu tên cột với CSV |
| A | Trợ lý thực hiện | `a1`, `a2-…dau-van-tay` | CSV trên máy, không gửi ra ngoài | Giữ | 7 con số kiểm soát khớp học liệu |
| R | Trợ lý thực hiện | `r-01`, `r-02` | Danh sách kết quả | Sửa 1 câu nhân quả thành câu đúng mức | Bảng kiểm từng câu ở trên |

Ba câu hỏi trước khi giao:
1. Mọi con số tái lập được bằng `tao-dashboard.py`. ✔
2. Mọi kết luận gắn với một phép phân tích. ✔
3. Không có dữ liệu cá nhân. ✔

## Bước 6: Câu hỏi tiếp theo

1. CH04 có tỷ lệ hủy tăng từ tháng 10 cùng lúc doanh thu tăng 13,9%. Có phải nhu cầu tăng vượt công suất không? (→ chặng thích ứng)
2. Sau khi tuyển bù, theo dõi tỷ lệ hủy ca Trưa CH03 hằng tuần. Kỳ vọng tỷ lệ này về gần mức đối chứng (khoảng 6%).
3. Có nên đưa dự báo thời tiết vào mô hình dự báo nhu cầu ca chiều tối không?
