# Ví dụ mẫu: dự án Sáu Phố đi trọn năm chặng

> **Dữ liệu mô phỏng.** "Sáu Phố" là chuỗi sáu cửa hàng cà phê *giả định* ở TP.HCM, với dữ liệu năm 2025 sinh bằng hạt giống cố định. Mọi con số dưới đây do các script `hoc-lieu/du-an-sau-pho/ma-nguon/01-…05-*.py` in ra. Không gán số liệu này cho doanh nghiệp có thật.

Dùng tệp này làm **chuẩn so sánh**: một dự án tốt trông như thế nào ở từng chặng và ở bản báo cáo cuối. Khi người dùng làm dự án của họ, đối chiếu cấu trúc, đừng chép số.

## Dữ liệu

| Tệp | Đơn vị quan sát | Ghi chú dễ nhầm |
|---|---|---|
| `cua-hang.csv` | một cửa hàng (6) | `loai_khu_vuc` quyết định nhịp nhu cầu (Văn phòng, Hỗn hợp, Dân cư, Đại học) |
| `ca-lam-viec.csv` | **một ca của một cửa hàng trong một ngày** (8.688 dòng = 6 × 362 ngày × 4 ca) | `ly_tai_quay` bị **kiểm duyệt** (khách bỏ về không để lại dòng); `ly_ud_giao` = đặt − hủy; `don_ud_dat` gồm cả đơn bị hủy |
| `thoi-tiet.csv` | một ngày | lượng mưa (mm), nhiệt độ |
| `don-ung-dung-ch03.csv` | một đơn ứng dụng của CH03 (52.315) | có `tg_cho_phut` và `trang_thai` |

Hai biến suy ra: **ly nhu cầu** = tại quầy + ứng dụng đã đặt (khách đã muốn mua) và **ly bán** = tại quầy + ứng dụng đã giao. Dự báo để xếp ca phải dùng ly nhu cầu.

Tin nhắn của giám đốc vận hành, sáng Thứ Sáu 02/01/2026: *"Nửa cuối năm có một cửa hàng đi xuống, tôi không rõ cái nào và vì sao. Mùa mưa năm nay dài, chắc tại mưa. Các bạn xem giúp, cuối tuần này tôi chốt lịch ca cho quý I."*

## Chặng 1. Mô tả: cửa hàng nào lệch nhịp?

Doanh thu bình quân mỗi ngày mở cửa (triệu đồng). Dùng bình quân/ngày vì các kỳ dài ngắn khác nhau và có ba ngày Tết đóng cửa.

| Cửa hàng | Nửa đầu năm | Quý III (vs H1) | Quý IV (vs H1) | Tỷ lệ hủy đơn UD: H1 → Q3 → Q4 |
|---|---|---|---|---|
| CH01 | 27,42 | 28,17 (+2,7%) | 29,13 (+6,2%) | 5,9% → 6,0% → 6,7% |
| CH02 | 24,08 | 24,55 (+1,9%) | 25,59 (+6,3%) | 5,3% → 4,6% → 4,9% |
| **CH03** | 25,79 | **24,78 (−3,9%)** | **25,45 (−1,3%)** | **5,2% → 11,7% → 13,8%** |
| CH04 | 21,49 | 21,48 (−0,0%) | 24,48 (+13,9%) | 5,0% → 5,0% → **13,9%** |
| CH05 | 19,74 | **16,30 (−17,4%)** | 21,11 (+6,9%) | 5,0% → 4,7% → 6,5% |
| CH06 | 18,58 | 18,79 (+1,1%) | 19,82 (+6,6%) | 4,2% → 4,1% → 4,7% |

**Cạm bẫy:** mức thay đổi lớn nhất chưa chắc là vấn đề lớn nhất.
- CH05 giảm 17,4%, nhưng đó là kỳ nghỉ hè của khu đại học: có lời giải thích, có ngày kết thúc, không chỉ số vận hành nào xấu đi.
- CH03 chỉ giảm 3,9%, nhưng không có lời giải thích, không tự hết và tỷ lệ hủy tăng hơn gấp đôi.

```
PHIẾU CHẶNG 1 · MÔ TẢ
S  Năm 2025, cửa hàng nào lệch nhịp so với phần còn lại của chuỗi, từ khi nào?
O  Một ca × cửa hàng × ngày; gộp lên cửa hàng × kỳ, cửa hàng × tháng. Thước đo: DT bình quân/ngày mở cửa, tỷ lệ hủy đơn UD.
A  So mỗi cửa hàng với chính nó ở kỳ trước; biểu đồ theo tháng; bản đồ nhiệt tỷ lệ hủy.
R  CH05 −17,4% nhưng là mùa nghỉ hè, tự hết. CH03 −3,9% từ tháng 7, chỉ hồi một phần (Q4 vẫn −1,3%), tỷ lệ hủy tăng hơn gấp đôi. CH04 tăng mạnh từ tháng 10 nhưng tỷ lệ hủy cũng tăng.
Chuyển giao  Câu hỏi chẩn đoán: vì sao CH03 đi lùi từ tháng 7/2025? Ghi chú để mở cho Chặng 5 về CH04.
```

## Chặng 2. Chẩn đoán: vì sao CH03 đi lùi?

Ba giả thuyết và dấu vân tay, viết **trước** khi nhìn số:

| Giả thuyết | Dấu vân tay dự kiến | Dữ liệu kiểm |
|---|---|---|
| H1 Mưa | Ca Chiều/Tối chịu ảnh hưởng, ở **mọi** cửa hàng, từ mùa mưa | Thời tiết × ca, toàn chuỗi |
| H2 Nhu cầu giảm (đối thủ) | Số đơn **đặt** giảm, không chỉ số đơn giao | Đơn đặt/ngày theo ca |
| H3 Thiếu người ca Trưa | Nhân viên ca Trưa giảm đúng từ một ngày; tải và thời gian pha tăng; hủy tăng **ở đúng ca đó** | Ca làm việc + đơn từng dòng |

Cửa sổ so sánh: trước 1/1–30/6, sau 1/7–30/9 (dừng ở 30/9 để không lẫn với cú sốc ở CH04). Nhóm đối chứng: CH01, CH02, CH06. CH05 bị loại vì nghỉ hè; CH04 bị loại cho thận trọng.

Kết quả:
- **Phân rã theo ca (CH03):** chỉ ca Trưa đổi. Nhân viên 4,0 → 3,0; tải 12,0 → 15,4 ly/NV/giờ; thời gian pha 5,5 → 9,5 phút; tỷ lệ hủy 6,6% → 25,4%. Đơn đặt/ngày không giảm (48,1 → 49,0). Ba ca còn lại gần như đứng yên.
- **Sai biệt-trong-sai biệt (DiD, ca Trưa):** đối chứng 6,1% → 6,0%. Phần tăng riêng của CH03 là (25,4 − 6,6) − (6,0 − 6,1) = **18,9 điểm phần trăm**. Cùng phép tính cho đơn đặt là −1,2% (nhu cầu qua ứng dụng không giảm), cho ly bán tại quầy là −9,3%.
- **Kiểm xu hướng song song, từng tháng:** khoảng cách tỷ lệ hủy giữa CH03 và nhóm đối chứng từ −0,9 đến 1,8 điểm trong tháng 1–6, từ 17,2 đến 22,5 điểm trong tháng 7–9.
- **Phép thử giả dược:** coi từng cửa hàng đối chứng như bị mất người, kết quả là 0,6 (CH01); −1,4 (CH02); 0,9 điểm (CH06), nhỏ hơn hẳn 18,9. Ba cửa hàng là quá ít để tính giá trị p, nên đây là bằng chứng bổ sung.
- **Mưa (ca Chiều + Tối, toàn chuỗi):** ngày mưa trên 15 mm, tổng nhu cầu chỉ −7,0%, vì khách chuyển từ tại quầy (72,2 → 52,6 ly/ca) sang ứng dụng (35,2 → 47,2). Mưa đổi kênh, không giải thích chuyện ở CH03.
- **Cơ chế (52.315 đơn CH03):** tỷ lệ hủy theo thời gian chờ: <5 phút 3,2% · 5–8 phút 6,5% · 8–11 phút 16,8% · 11–14 phút 38,6% · >14 phút 67,7%.
- **Thiệt hại ước tính** (1/7–31/12): 2.746 ly UD hủy thêm (69,5 triệu đồng) + 1.989 ly tại quầy mất thêm (62,7 triệu đồng) = **5,03 triệu đồng/tuần**, so với lương thêm một người ca Trưa cả tuần là 0,98 triệu đồng.

Mức kết luận: dấu vân tay của H3 khớp ở mọi phép thử, H1 và H2 bị loại. Có đối chứng và trình tự thời gian, nhưng đây không phải thử nghiệm ngẫu nhiên. Vì vậy viết là "nguyên nhân là…" kèm giới hạn, không viết "chắc chắn".

```
PHIẾU CHẶNG 2 · CHẨN ĐOÁN
S  Vì sao CH03 đi lùi từ tháng 7/2025, trong khi chuỗi đi lên?
O  Ca làm việc CH03 + đối chứng CH01, CH02, CH06; 1/1–30/6 vs 1/7–30/9; thời tiết; 52.315 đơn UD của CH03.
A  Ba giả thuyết kèm dấu vân tay; phân rã theo ca; sai biệt-trong-sai biệt; nhóm lượng mưa; hủy theo thời gian chờ.
R  Ca Trưa mất một nhân viên từ 1/7. Hủy tăng 18,9 điểm % so với đối chứng; nhu cầu không giảm; mưa chỉ đổi kênh ở ca chiều tối. Thiệt hại ước tính 5,03 triệu đồng/tuần.
Chuyển giao  Cần dự báo nhu cầu mỗi ca tuần tới. Lưu ý: đo bằng ly khách muốn mua; nhu cầu tại quầy ca Trưa đang bị đếm thiếu khoảng 9,3%.
```

## Chặng 3. Dự đoán: tuần tới mỗi ca cần bao nhiêu?

```
PHIẾU CHẶNG 3 · DỰ ĐOÁN
S  Tuần 05/01–11/01/2026, mỗi ca của CH03 có bao nhiêu ly nhu cầu?
O  Biến mục tiêu: ly nhu cầu (tại quầy + UD đã đặt), không phải ly bán. Đơn vị: một ca CH03 trong một ngày.
A  Kiểm tra cuộn theo tuần, 17 gốc dự báo; ba mô hình A, B, C; MAPE theo ca; phân phối tỷ số thực tế/dự báo.
R  Mô hình C tốt nhất, MAPE 8,9%. Trong 80% số ca (476 cặp ca – ngày), nhu cầu thực tế nằm trong khoảng dự đoán [0,87 ; 1,18] lần dự báo.
Chuyển giao  Dự báo theo ô ca–ngày, kèm năm kịch bản nhu cầu và hệ số hiệu chỉnh khách tại quầy ca Trưa.
```

Bài học: lấy nhầm "ly bán" làm biến mục tiêu thì dự báo ca Trưa thấp hơn thực tế khoảng 11,8% và sai số lan sang chặng sau.

## Chặng 4. Đề xuất: xếp bao nhiêu người mỗi ca?

So sánh phương án cho tuần 05/01–11/01/2026 tại CH03 (kỳ vọng trên năm kịch bản):

| Phương án | Ca-người | SDĐP − lương (triệu đồng) | So với hiện hành | Ly hủy |
|---|---|---|---|---|
| Hiện hành | 84 | 100,76 | — | 384 |
| Tuyển bù ca Trưa | 91 | 106,75 | +5,98 | 108 |
| Tối ưu trên dự báo điểm | 82 | 105,83 | +5,07 | 195 |
| **Tối ưu trên năm kịch bản** | 89 | **106,88** | **+6,11** | **114** |
| Năm kịch bản, chỉ 78 ca | 78 | 103,92 | +3,16 | 292 |

Giá trị biên (Thứ Hai 05/01, ca Trưa, nhu cầu 205 ly): người thứ 4 đem lại +1.073.528 đồng (đáng), người thứ 5 chỉ +81.130 đồng (không đáng, vì lương một ca là 140.000 đồng).

```
PHIẾU CHẶNG 4 · ĐỀ XUẤT
S  Tuần 05/01–11/01/2026, CH03 nên xếp bao nhiêu người cho mỗi ca để lãi ròng lớn nhất?
O  28 ô ca–ngày; nhu cầu từ Chặng 3 (năm kịch bản, hiệu chỉnh ca Trưa); đường cong hủy–tải ước lượng trên 8.688 ca toàn chuỗi.
A  Logistic theo u/(1 − u); giá trị biên; quy hoạch nguyên; so tối ưu trên dự báo điểm với tối ưu trên năm kịch bản.
R  Thêm một người ca Trưa mọi ngày, ca Sáng cuối tuần còn ba người: lãi ròng +6,11 triệu đồng/tuần, ly hủy 384 → 114. Tối ưu trên dự báo điểm thua tối ưu trên kịch bản.
Chuyển giao  Quy trình hàng tuần (dự báo → xếp ca) cần giám sát, vì mọi con số dựa vào giả định tuần tới giống tám tuần vừa qua.
```

Sổ giả định: định mức 20 ly/giờ đã thử 18 và 22, khuyến nghị không đổi. Hoa hồng ứng dụng 25% chưa kiểm độ nhạy. Mô hình bỏ qua khách tại quầy bỏ về, nên **đánh giá thấp** lợi ích của việc thêm người (sai lệch về phía thận trọng).

## Chặng 5. Thích ứng: khi môi trường đổi

```
PHIẾU CHẶNG 5 · THÍCH ỨNG
S  Khi môi trường quanh một cửa hàng đổi mà không ai báo, hệ thống dự báo–xếp ca có tự nhận ra và tự điều chỉnh không?
O  CH04, quý IV/2025; sai số dự báo tuần theo ca; không dùng thông tin ngoài dữ liệu.
A  So ba chiến lược dự báo; quy tắc cảnh báo hai tuần liền; kiểm chứng ngược cả chuỗi dự báo → xếp ca trên nhu cầu thực tế.
R  Quy tắc cảnh báo giảm MAPE ca Sáng + Trưa ngày thường từ 30,8% (tĩnh) xuống 7,8%. Xếp lại ca theo kịch bản: ước tính +8,7 triệu đồng sau 11 tuần; theo dự báo điểm: −5,5 triệu đồng.
Chuyển giao  Bộ quy tắc vận hành; câu hỏi cho chu kỳ sau: có nên đưa dự báo thời tiết vào mô hình C?
```

Quy tắc vận hành gồm:
- ngưỡng cảnh báo khi sai số lệch quá 15% hai tuần liền;
- ngưỡng dừng, trả quyền cho người khi cảnh báo bật liên tục;
- phải có người duyệt khi lịch đổi từ hai người trở lên, vì lịch ổn định cho nhân viên là chi phí mô hình không thấy;
- rà soát mô hình mỗi quý.

Lưu ý khi chạy thật: lịch tuần sau được duyệt từ Thứ Tư tuần trước, còn kiểm tra cuộn ở Chặng 3 đứng ở sáng Thứ Hai của chính tuần ấy. Dự báo phải làm sớm hơn vài ngày và sai số phải đo lại ở khoảng cách đó.

## Báo cáo cuối: tóm tắt điều hành gửi giám đốc vận hành

> **Khuyến nghị:** từ tuần 05/01/2026, tuyển bù một nhân viên ca Trưa cho CH03 và giảm ca Sáng cuối tuần của CH03 xuống ba người; đồng thời áp dụng lịch ca mới cho CH04 (thêm người ca Sáng và Trưa ngày thường).
>
> **Vì sao.** (1) CH03 đi lùi từ 1/7 vì ca Trưa mất một nhân viên: tỷ lệ hủy đơn ứng dụng ca Trưa tăng 18,9 điểm phần trăm so với các cửa hàng đối chứng, trong khi số đơn khách đặt không giảm. (2) Thiệt hại ước tính 5,03 triệu đồng mỗi tuần, gấp nhiều lần lương thêm một người (0,98 triệu đồng/tuần). (3) Lịch đề xuất cho CH03 tăng lãi ròng kỳ vọng 6,11 triệu đồng/tuần; lịch mới cho CH04 tăng 2,77 triệu đồng/tuần.
>
> **Về mưa.** Mưa có làm khách tại quầy giảm, nhưng khách chuyển sang đặt qua ứng dụng; tổng nhu cầu chỉ giảm vài phần trăm, ở ca chiều tối của mọi cửa hàng. Mưa không giải thích được chuyện ở CH03.
>
> **Điều có thể sai.** Các con số lợi ích là ước tính dựa trên mô hình; mô hình chưa tính khách tại quầy bỏ về nên nhiều khả năng đánh giá thấp lợi ích. Hệ thống sẽ theo dõi sai số dự báo hằng tuần và báo khi lệch quá 15% hai tuần liền.
>
> **Cần anh/chị quyết định:** duyệt việc tuyển người và hai lịch ca trước Chủ nhật 04/01/2026 để kịp tuần 05/01. Trong lúc chờ tuyển, ca Trưa của CH03 dùng người làm thêm giờ hoặc điều từ cửa hàng khác.

Vì sao bản này đạt chuẩn:
- dài chưa tới một trang, có năm con số chính;
- không có thuật ngữ như "sai biệt-trong-sai biệt" hay "quy hoạch nguyên";
- trả lời trước câu người đọc sẽ hỏi ("thế còn mưa?");
- có giới hạn kèm hướng sai lệch;
- có hạn chót khớp với ngày tin nhắn và ngày bắt đầu lịch, kèm phương án tạm.

Phần bằng chứng nằm ở phụ lục, năm phiếu chặng và bảng tính. Người đọc tóm tắt cần tin được kết luận; người đọc phụ lục cần kiểm lại được kết luận.

## Năm bộ luyện tập (mỗi bộ một loại hình)

| Tệp | Mỗi dòng | Loại hình | Bài luyện |
|---|---|---|---|
| `luyen-tap/giao-dich-ban-le.csv` (6.000) | một đơn hàng | Mô tả | Phân khúc RFM |
| `luyen-tap/ho-so-vay.csv` (1.500) | một hồ sơ vay đã tất toán | Chẩn đoán | Yếu tố liên quan tới vỡ nợ |
| `luyen-tap/gia-thue-can-ho.csv` (1.200) | một tin cho thuê | Dự đoán | Dự đoán giá thuê, đánh giá ngoài mẫu |
| `luyen-tap/chien-dich-tiep-thi.csv` (60) | một kênh × một tháng | Đề xuất | Phân bổ ngân sách; giả định tuyến tính hay bão hòa |
| `luyen-tap/danh-gia-san-pham.csv` (900) | một đánh giá | Thích ứng | Theo dõi thay đổi theo thời gian |

Lời giải mẫu và con số đối chiếu nằm ở `ma-nguon/kiem-tra-luyen-tap.py` và trong tài liệu hướng dẫn.
