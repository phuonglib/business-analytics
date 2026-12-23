# Prompt 03 — Viết mã kiểm tra dự báo cuộn mà không rò rỉ tương lai

**Dùng ở:** Dự án vận dụng Sáu Phố, Chặng 3 – Dự đoán.

**Mục đích:** nhờ AI viết mã Python đánh giá vài mô hình dự báo đơn giản theo
kiểu cuộn tuần. Rủi ro lớn nhất của mã do AI viết ở bài toán này là **rò rỉ dữ
liệu tương lai**, tức dùng nhầm số của chính tuần đang dự báo, khiến sai số đẹp giả.

## Prompt

```
Viết một script Python (pandas, numpy) đọc tệp [đường dẫn CSV] có các cột
[liệt kê cột]. Mỗi dòng là [đơn vị quan sát, ví dụ: một ca của một cửa hàng trong một ngày].

Biến mục tiêu: [tên cột hoặc công thức, ví dụ: ly_tai_quay + ly_ud_dat — tức nhu cầu,
KỂ CẢ đơn bị hủy; KHÔNG dùng số ly bán được].
Phạm vi: cửa hàng [mã], giai đoạn kiểm tra từ [ngày Thứ Hai đầu] đến [ngày Chủ nhật cuối].

Quy trình bắt buộc:
- Mỗi Thứ Hai là một "gốc". Dự báo 7 ngày × [số ca] ca bắt đầu từ gốc.
- Chỉ được dùng dữ liệu có ngày < gốc. Viết một assert kiểm tra điều này.
- Ba mô hình: (A) cùng thứ, cùng ca tuần trước; (B) trung bình 4 tuần gần nhất
  cùng thứ, cùng ca; (C) trung bình 8 tuần gần nhất theo loại ngày
  (gộp Thứ Hai–Thứ Sáu; Thứ Bảy; Chủ nhật), cùng ca.
- In MAPE theo ca và cho toàn bộ, mỗi mô hình một cột.
- In thêm phân vị 10, 30, 50, 70, 90 của tỷ số thực tế/dự báo của mô hình C.

Chú thích tiếng Việt ở từng bước. Không dùng thư viện ngoài pandas và numpy.
```

## Kết quả kỳ vọng

Chạy trên `du-lieu/ca-lam-viec.csv`, cửa hàng CH03, 01/9–28/12/2025, phải ra đúng
bảng MAPE in trong tài liệu hướng dẫn và trong `03-du-doan.py`: mô hình C tốt nhất ở cả bốn ca
gộp lại (khoảng 8,9%), mô hình A kém nhất (khoảng 11,8%).

## Lưu ý kiểm chứng

- **Phép thử rò rỉ:** cố ý sửa một con số của ngày gốc trong dữ liệu (ví dụ nhân 10)
  rồi chạy lại. Nếu dự báo *cho chính tuần đó* thay đổi thì mã đang rò rỉ.
- So kết quả với `03-du-doan.py` hoặc sheet `DuDoan_KiemTra`. Lệch vài phần nghìn
  là do làm tròn; lệch hàng điểm phần trăm là sai logic.
- Kiểm tra biến mục tiêu: nếu AI lặng lẽ đổi sang "ly bán được" thì dự báo ca Trưa
  của CH03 sẽ thấp hơn khoảng 12%. Tài liệu hướng dẫn cảnh báo đúng cạm bẫy này ở Chặng 3.
