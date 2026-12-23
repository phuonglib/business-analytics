# Dự án Sáu Phố trên Google Colab — Hướng dẫn

Thư mục `Sau-Pho-Colab` gồm toàn bộ học liệu của dự án vận dụng Sáu Phố (tài liệu hướng dẫn, dữ liệu,
mã nguồn, câu lệnh mẫu cho AI, bảng tính) và tám notebook chạy từng bước trên Google Colab.

## Bước 1 — Đưa thư mục lên Google Drive

1. Giải nén `Sau-Pho-Colab.zip` trên máy; bạn có thư mục `Sau-Pho-Colab`.
2. Mở [drive.google.com](https://drive.google.com), kéo cả thư mục `Sau-Pho-Colab` vào **Drive của tôi** (MyDrive).
   Giữ nguyên tên thư mục: notebook tìm đúng đường dẫn `MyDrive/Sau-Pho-Colab`.

Không muốn dùng Drive? Bỏ qua bước này: ô “Chuẩn bị môi trường” sẽ cho bạn tải thẳng tệp zip lên
phiên Colab (dữ liệu mất khi phiên kết thúc, nên cách Drive tiện hơn).

## Bước 2 — Mở notebook bằng Colab

Trong Drive, vào `Sau-Pho-Colab`, nhấp chuột phải vào `00-Bat-dau.ipynb` → **Mở bằng** → **Google Colaboratory**
(lần đầu có thể cần chọn **Kết nối thêm ứng dụng** và tìm Colaboratory).

## Bước 3 — Chạy ô “Chuẩn bị môi trường”

Ô đầu tiên của mỗi notebook: gắn Drive (Colab sẽ hỏi quyền), tìm thư mục dự án, cài pandas, numpy,
scipy, matplotlib và chuyển vào `ma-nguon/`. Chạy lại ô này mỗi khi mở lại notebook hoặc khi Colab báo
“phiên đã khởi động lại”.

## Bước 4 — Đi lần lượt năm chặng

| Thứ tự | Notebook | Việc cần làm |
|---|---|---|
| 0 | `00-Bat-dau.ipynb` | Kiểm tra dữ liệu, đọc từ điển dữ liệu |
| 1 | `01-Mo-ta.ipynb` | Chặng 1: chỉ số theo cửa hàng, kỳ, tháng |
| 2 | `02-Chan-doan.ipynb` | Chặng 2: ba giả thuyết, dấu vân tay, sai biệt-trong-sai biệt |
| 3 | `03-Du-doan.ipynb` | Chặng 3: dự báo cuộn ba mô hình, MAPE, năm kịch bản |
| 4 | `04-De-xuat.ipynb` | Chặng 4: đường cong hủy – tải, xếp ca tối ưu |
| 5 | `05-Thich-ung.ipynb` | Chặng 5: ba chiến lược dự báo ở CH04, quy tắc cảnh báo |
| 6 | `06-Luyen-tap.ipynb` | Con số đối chiếu cho năm bộ dữ liệu luyện tập |
| 7 | `07-Tao-lai-du-lieu.ipynb` | Sinh lại dữ liệu; đổi một giả định rồi chạy lại |

Mỗi notebook có cùng cấu trúc: *Câu hỏi của chặng* → *Chạy script* (in đúng con số trong tài liệu hướng dẫn) →
*Đọc kết quả* (bảng, biểu đồ) → *Thử sửa* → *Làm việc với AI* → *Phiếu chặng*.

## Bước 5 — Sửa mã khi “Thử sửa”

Trong Colab, mở bảng **Tệp** (biểu tượng thư mục bên trái) → `drive/MyDrive/Sau-Pho-Colab/ma-nguon`,
nhấp đúp vào script để sửa ngay trong trình soạn thảo của Colab, lưu (Ctrl+S) rồi chạy lại ô
`chay("…")`. Muốn quay về bản gốc, giải nén lại tệp zip.

## Gặp lỗi

- *Không tìm thấy thư mục ma-nguon*: kiểm tra tên thư mục trên Drive đúng là `Sau-Pho-Colab` và nằm
  ngay trong MyDrive (không nằm trong thư mục con).
- *ModuleNotFoundError: chung*: chạy lại ô “Chuẩn bị môi trường”.
- Script 04 và 05 chạy 10–30 giây vì nạp lại các chặng trước; đó là bình thường.
