# Dữ liệu dự án vận dụng Sáu Phố — Từ điển dữ liệu

> **Đây là dữ liệu MÔ PHỎNG.** "Sáu Phố" là một chuỗi cà phê giả định. Mọi con số
> do `../ma-nguon/tao-du-lieu.py` sinh ra với hạt giống cố định (seed = 2025), nên
> chạy lại sẽ ra đúng bộ số liệu in trong tài liệu hướng dẫn. Không gán số liệu này cho doanh
> nghiệp có thật nào.

Mọi tệp là CSV mã hóa UTF-8 (có BOM để Excel mở đúng tiếng Việt), dấu phẩy phân
cách cột, dấu chấm thập phân, ngày theo dạng `YYYY-MM-DD`.

## 1. Bộ dữ liệu dự án xuyên suốt "Sáu Phố"

### `cua-hang.csv` — 6 dòng, mỗi dòng là một cửa hàng

| Cột | Ý nghĩa | Đơn vị / giá trị |
|---|---|---|
| `ma_cua_hang` | Mã cửa hàng (khóa) | CH01 … CH06 |
| `ten_cua_hang` | Tên đầy đủ | văn bản |
| `quan` | Quận/thành phố của TP.HCM, ghi theo địa giới trước ngày 01/7/2025 | văn bản |
| `loai_khu_vuc` | Đặc điểm khu vực, quyết định nhịp nhu cầu | Văn phòng, Hỗn hợp, Dân cư, Đại học |
| `so_cho_ngoi` | Số chỗ ngồi | chỗ |
| `ngay_khai_truong` | Ngày khai trương | ngày |
| `gia_tb_tai_quay_vnd` | Giá bán bình quân một ly tại quầy | đồng/ly |

### `ca-lam-viec.csv` — 8.688 dòng; mỗi dòng là **một ca của một cửa hàng trong một ngày**

Sáu cửa hàng × 362 ngày mở cửa năm 2025 (nghỉ Mùng 1–3 Tết, 29–31/01) × 4 ca.

| Cột | Ý nghĩa | Đơn vị |
|---|---|---|
| `ngay` | Ngày | ngày |
| `thu` | Thứ trong tuần | Thứ Hai … Chủ nhật |
| `ma_cua_hang` | Mã cửa hàng (khóa ngoại tới `cua-hang.csv`) | — |
| `ca` | Ca làm việc: Sáng 6–10h, Trưa 10–14h, Chiều 14–18h, Tối 18–22h | — |
| `so_nhan_vien` | Số nhân viên pha chế trong ca | người |
| `ly_tai_quay` | Số ly bán cho khách mua tại quầy | ly |
| `don_ud_dat` | Số đơn khách đặt qua ứng dụng giao hàng, **kể cả đơn sau đó bị hủy** | đơn |
| `don_ud_huy` | Số đơn ứng dụng bị khách hủy (thường vì chờ quá lâu) | đơn |
| `ly_ud_dat` | Số ly trong các đơn ứng dụng đã đặt | ly |
| `ly_ud_giao` | Số ly ứng dụng thực sự giao (= đặt − hủy) | ly |
| `doanh_thu_vnd` | Doanh thu gộp của ca: ly tại quầy × giá tại quầy + ly ứng dụng đã giao × giá ứng dụng (chưa trừ hoa hồng) | đồng |
| `tg_chuan_bi_tb_phut` | Thời gian chuẩn bị bình quân một đơn trong ca | phút |

Hai điều dễ hiểu nhầm:

- **Khách tại quầy bỏ về không để lại dấu vết.** `ly_tai_quay` chỉ đếm khách đã mua.
  Người thấy hàng dài rồi quay đi không có trong dữ liệu. Vì vậy `ly_tai_quay` là
  nhu cầu *bị kiểm duyệt* (censored), thấp hơn nhu cầu thật khi quầy quá tải.
- **Ly nhu cầu khác ly bán.** Các script dùng `ly_nhu_cau = ly_tai_quay + ly_ud_dat`
  (khách đã muốn mua) và `ly_ban = ly_tai_quay + ly_ud_giao` (đã bán được). Dự báo
  để xếp ca phải dùng ly nhu cầu (tài liệu hướng dẫn, Chặng 3).

### `thoi-tiet.csv` — 365 dòng; mỗi dòng là một ngày

| Cột | Ý nghĩa | Đơn vị |
|---|---|---|
| `ngay` | Ngày | ngày |
| `luong_mua_mm` | Tổng lượng mưa trong ngày | mm |
| `nhiet_do_tb_c` | Nhiệt độ trung bình ngày | °C |

### `don-ung-dung-ch03.csv` — 52.315 dòng; mỗi dòng là **một đơn ứng dụng của CH03**

Chi tiết từng đơn của riêng cửa hàng Phú Nhuận, để đi sâu ở Chặng 2. Cộng các đơn
theo ngày × ca sẽ khớp đúng cột `don_ud_dat`, `don_ud_huy`, `ly_ud_dat` của CH03
trong `ca-lam-viec.csv`.

| Cột | Ý nghĩa | Đơn vị |
|---|---|---|
| `ma_don` | Mã đơn (khóa) | UD03-000001 … |
| `ngay` | Ngày đặt | ngày |
| `ca` | Ca của giờ đặt | Sáng/Trưa/Chiều/Tối |
| `gio_dat` | Giờ đặt | hh:mm |
| `so_ly` | Số ly trong đơn | ly |
| `gia_tri_vnd` | Giá trị đơn theo giá ứng dụng | đồng |
| `tg_cho_phut` | Thời gian khách phải chờ tới khi đơn sẵn sàng | phút |
| `trang_thai` | Kết cục của đơn | Hoàn tất, Hủy |

Cột `quan` ở đây và trong `gia-thue-can-ho.csv` giữ tên quận cũ để phân biệt khu vực. Từ ngày
01/7/2025 cấp quận, huyện không còn. Khi ghép với nguồn dữ liệu mới, cần một bảng đối chiếu
phường, xã.

## 2. Năm bộ dữ liệu luyện tập — thư mục `luyen-tap/`

Sinh bằng `../ma-nguon/tao-du-lieu-luyen-tap.py` (seed = 2024), cũng là dữ liệu mô
phỏng. Đề bài và con số đối chiếu ở mục "Năm bộ dữ liệu luyện tập" của tài liệu hướng dẫn;
lời giải mẫu trong `../ma-nguon/kiem-tra-luyen-tap.py`.

| Tệp | Dòng | Mỗi dòng là | Các cột chính (đơn vị) | Loại hình |
|---|---|---|---|---|
| `giao-dich-ban-le.csv` | 6.000 | một đơn hàng | `ma_khach_hang`, `ngay_mua`, `gia_tri_don_vnd` (đồng), `kenh` | Mô tả (RFM) |
| `ho-so-vay.csv` | 1.500 | một hồ sơ vay đã tất toán | `tuoi` (năm), `thu_nhap_thang_vnd` (đồng), `so_tien_vay_vnd` (đồng), `ky_han_thang` (tháng), `muc_dich`, `ty_le_tra_no_tren_thu_nhap` (lần), `so_lan_tre_han_truoc` (lần), `ket_qua` | Chẩn đoán |
| `gia-thue-can-ho.csv` | 1.200 | một tin cho thuê | `quan`, `dien_tich_m2` (m²), `so_phong_ngu`, `tang`, `khoang_cach_trung_tam_km` (km), `co_thang_may` (0/1), `gia_thue_thang_vnd` (đồng/tháng) | Dự đoán |
| `chien-dich-tiep-thi.csv` | 60 | một kênh trong một tháng | `thang`, `kenh`, `chi_phi_vnd` (đồng), `so_khach_moi` (người), `doanh_thu_vnd` (đồng) | Đề xuất |
| `danh-gia-san-pham.csv` | 900 | một đánh giá | `ma_san_pham`, `diem_sao` (1–5), `noi_dung` (văn bản), `ngay_danh_gia` | Thích ứng |
