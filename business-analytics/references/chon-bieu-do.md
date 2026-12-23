# Chọn và thiết kế biểu đồ

Nguồn: Giáo trình Phân tích kinh doanh, Chương 6 và 10 (tổng hợp từ Few, Tufte, Knaflic, Cairo, Abela, Cleveland & McGill, Camm và cộng sự, Evans, Richardson & Watson).

## 1. Bốn câu hỏi trước khi chọn

1. Câu hỏi kinh doanh nào đang được trả lời?
2. Ai xem (cấp chiến lược / phân tích / vận hành)?
3. Dữ liệu phân loại hay số?
4. Đang khám phá (tìm giả thuyết) hay xác nhận (kiểm giả thuyết)?

Và một câu về mục đích: **vẽ cho mình để khám phá** (nhiều hình, thô) hay **vẽ cho người khác để giải thích** (ít hình, tinh chỉnh, có thông điệp)?

Nguyên tắc: mỗi biểu đồ trả lời **một** câu hỏi kinh doanh.

## 2. Bảng chọn theo mục đích

| Muốn cho thấy | Nên dùng | Không dùng khi | Ví dụ |
|---|---|---|---|
| So sánh giữa hạng mục | Thanh ngang/cột, **xếp theo giá trị**; nhiều hạng mục → nhiều biểu đồ nhỏ cùng thang | Cột chồng khi cần so từng thành phần; cột cụm quá nhiều chuỗi | Doanh thu theo chi nhánh |
| So sánh theo thời gian | Đường cho chuỗi dài; cột cho vài kỳ; sparkline khi nhiều dòng | Đường nối hạng mục rời rạc; hai trục tung | Doanh thu 36 tháng |
| Cấu thành của tổng | Thanh chồng 100%, treemap; tròn chỉ khi ít phần (≤4–5) và chênh rõ | Tròn nhiều lát, tròn 3D, nhiều tròn cạnh nhau | Cơ cấu chi phí |
| Biến động cấu trúc (từ A tới B) | Thác nước (waterfall) | — | Lợi nhuận 12,0 → 7,5 tỷ: khoản nào kéo tụt |
| Phân phối một biến | Tần số (histogram); hộp (box plot) khi so nhiều nhóm | Cột trung bình che mất độ phân tán | Thời gian giao hàng |
| Quan hệ giữa biến | Phân tán (+ đường xu hướng); bong bóng cho biến thứ ba; bản đồ nhiệt cho hai chiều phân loại | Nối điểm phân tán bằng đường; đọc quan hệ thành nhân quả | Chi quảng cáo vs doanh số |
| Mức tập trung | Pareto (cột giảm dần + đường tích lũy) | Mặc định "80/20"; phải đọc từ đường tích lũy thật | 3 mặt hàng = 68% doanh thu |
| Quy trình nhiều bước | Phễu | — | Truy cập → giỏ → thanh toán |
| Địa lý | Choropleth tô theo mật độ/tỷ lệ | Tô theo tổng tuyệt đối; bản đồ 63 tỉnh cho số liệu từ 01/7/2025 (nay 34 tỉnh, thành phố) | Khách trên nghìn dân theo tỉnh |
| KPI so mục tiêu | Bullet graph (thanh hiện tại + vạch mục tiêu + dải kém/đạt/tốt) | Đồng hồ đo, nhiệt kế (tốn chỗ, ít thông tin) | Doanh số tháng vs chỉ tiêu |
| Dự báo | Đường thực tế + đường dự báo + dải **khoảng dự đoán**, màu khác nhau | Một đường dự báo đơn không có dải; gọi hai mép dải là "tốt nhất/xấu nhất" | Doanh số 12 tháng tới có mùa vụ |
| Theo dõi nhiều dòng | Bản đồ nhiệt + sparkline cuối mỗi hàng | — | Doanh số cửa hàng × tháng |

**Biểu đồ thanh ≠ biểu đồ tần số:** tần số dùng khoảng chia liền nhau của biến số, trục Y luôn là số đếm, không khoảng trống, không đổi thứ tự cột. Phân tích tuổi nợ (nhóm 30 ngày, trục Y = số tiền) là biểu đồ thanh.

**Thanh thắng tròn** vì có thứ tự đo được về độ chính xác khi đọc hình (Cleveland & McGill, 1984): vị trí trên thang chung > độ dài > góc > diện tích > độ đậm màu. Con số quan trọng nhất đặt vào vị trí hay độ dài; màu chỉ để đánh dấu.

**Bản đồ Việt Nam:** kiểm bản đồ nền trước khi dùng. Bản đồ mặc định của nhiều phần mềm nước ngoài thiếu quần đảo Hoàng Sa và Trường Sa.

**Biểu đồ hộp:** Excel vẽ râu đến giá trị xa nhất còn nằm trong ngưỡng 1,5×IQR, không vẽ đến đúng ngưỡng. Ghi chú khi người đọc có thể hiểu nhầm.

## 3. Khi nào dùng bảng thay biểu đồ

Dùng **bảng** khi: cần giá trị chính xác; cần so sánh chính xác; nhiều lớp phân tích cùng lúc (ngang, dọc, quy mô chung); các đại lượng khác đơn vị/độ lớn.
Dùng **biểu đồ** khi: cần thấy xu hướng, so sánh, bất thường.

Bảng ít mực nhất đọc nhanh nhất: bỏ kẻ dọc, chỉ giữ đường ngang tách tiêu đề và dòng tổng, canh phải số, cùng số chữ số thập phân.

## 4. Sắp xếp

- Dữ liệu định danh (tên công ty, chi nhánh): sắp theo giá trị.
- Dữ liệu thứ bậc (A–F, nhóm tuổi): sắp theo thứ tự danh mục.
- Chuỗi thời gian: luôn theo thời gian, không bao giờ sắp lại theo giá trị.

## 5. Bảy lỗi thiết kế

| Lỗi | Dấu hiệu | Hệ quả | Cách sửa |
|---|---|---|---|
| Trục cột không từ 0 | Trục tung bắt đầu gần số liệu | 102 vs 105 trông như "gấp đôi" | Cột/thanh luôn từ 0; cần phóng đại thì dùng đường hoặc chấm (ghi rõ thang) |
| Hiệu ứng 3D | Cột có chiều sâu, trục nghiêng | Thang méo | Không bao giờ 3D khi 2D đủ |
| Tròn nhiều lát | >5 lát, lát gần bằng nhau | Không so được | Thanh xếp giảm dần |
| Hai trục tung khác thang | Hai chuỗi, trục trái–phải | Giao điểm/độ dốc giả tạo, gợi tương quan | Hai biểu đồ nhỏ xếp dọc, hoặc chuẩn hóa về mốc 100 |
| Bản đồ tô theo tổng | Vùng rộng đậm vì tổng lớn | Diện tích lấn át giá trị | Tô theo mật độ/tỷ lệ |
| Sparkline tự co giãn | Mỗi dòng một thang | Dao động nhỏ trông như lớn | Cùng thang khi cần so độ lớn; nếu không, ghi chú "chỉ xem xu hướng" |
| Màu không an toàn | Đỏ cạnh xanh lá, nhiều màu rực | Người mù màu đọc sai; xao nhãng | Xanh dương – cam; ít màu; một màu nhấn. Người xem quen bảng giá chứng khoán Việt Nam gán nghĩa riêng cho màu, nên ghi chú giải |

Quy tắc vàng (Cairo): *nếu không muốn bị lừa, đừng lừa người khác*. Áp dụng cả cho biểu đồ do phần mềm/AI tự sinh.

## 6. Tinh giản và dẫn mắt

**Thuộc tính tiền chú ý:** màu, kích thước, độ dài, vị trí và hướng được não xử lý trước khi ta chủ ý nhìn. Dùng vị trí và độ dài cho so sánh, **một** màu nhấn cho điều cần chú ý. Không phung phí vào trang trí.

**Tỷ lệ mực dữ liệu (Tufte):** bỏ nền màu, lưới dày, khung, bóng đổ, 3D, chú giải lặp tiêu đề, nhãn số trên mọi điểm, chuỗi suy ra được từ chuỗi khác.

**Quy trình trước → sau (Knaflic):**
1. Bỏ rác trực quan (chartjunk).
2. Ghi tên chuỗi ngay cạnh đường thay cho chú giải.
3. Xám hóa phần bình thường; tô màu nhấn phần bất thường.
4. Đổi tiêu đề thụ động thành **tiêu đề hành động**.

| Tiêu đề thụ động | Tiêu đề hành động |
|---|---|
| Báo cáo tỷ lệ lỗi | Nhà máy số 4 vượt mức lỗi, cần thanh tra ngay |
| Doanh thu và chi phí 6 tháng | Công ty lỗ tháng 4 và 5 khi chi phí vượt doanh thu |
| Phân tích phễu Q2 vs Q3 | Toàn bộ mức giảm chuyển đổi nằm ở bước giỏ hàng → thanh toán |

Công thức tiêu đề: **[con số cụ thể] + [tác động kinh doanh] + [bối cảnh hành động]**.

Tiêu đề hành động không được nói mạnh hơn bằng chứng: biểu đồ doanh thu cạnh chi quảng cáo cùng đi lên thì viết "cùng tăng", không viết "quảng cáo kéo doanh thu".

## 7. Hiệu ứng khung khi viết nhãn và chú thích

Cùng một số, khung khác → quyết định khác:
- "Giao đúng hạn 96%" vs "cứ 25 đơn có 1 đơn trễ".
- "Giảm 50% rủi ro" vs "rủi ro từ 2% xuống 1%".

Với con số mà quyết định dựa vào: đặt khung tương đối cạnh tuyệt đối, khung "được" cạnh khung "mất".

## 8. Trực quan hóa theo loại hình

| Loại hình | Biểu đồ chủ lực | Phải có kèm |
|---|---|---|
| Mô tả | Thanh, đường, hộp, tần số, Pareto, sparkline, bảng xoay | Phạm vi dữ liệu, cấp gộp |
| Chẩn đoán | Phân rã (thác nước, phễu, cây phân rã), cohort, phân tán, hộp theo nhóm | Mức bằng chứng; giải thích đã loại |
| Dự đoán | Đường dự báo + dải khoảng dự đoán; ma trận nhầm lẫn; biểu đồ hiệu chuẩn; thực tế vs dự đoán | Hiệu năng ngoài mẫu; điều kiện dùng |
| Đề xuất | So phương án (thanh cụm), độ nhạy (tornado), cây quyết định | Đánh đổi, giả định |
| Thích ứng/tự chủ | Trạng thái, cảnh báo, nhật ký hành động | Ngưỡng chuyển giao cho người |

Ngoại lai (ngoài ngưỡng Q1 − 1,5×IQR … Q3 + 1,5×IQR) **chưa phải** bất thường hay sai phạm. Ghi nhãn "ngoại lai" cho tới khi đã kiểm là lỗi nhập liệu, giao dịch thật hay dấu hiệu cần điều tra.

## 9. Mô tả thay thế (alt text)

Mỗi biểu đồ giao đi nên có một câu mô tả thay thế: loại biểu đồ + thông điệp chính + con số chính. Ví dụ: "Biểu đồ thác nước: lợi nhuận giảm từ 12,0 xuống 7,5 tỷ đồng, khoản kéo tụt lớn nhất là chi phí bảo hành, đổi trả (giả định)."
