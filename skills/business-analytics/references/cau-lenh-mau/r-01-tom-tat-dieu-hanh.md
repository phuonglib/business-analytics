# Prompt 05 — Viết nháp tóm tắt điều hành một trang

**Dùng ở:** Dự án vận dụng Sáu Phố, mục "Báo cáo dự án" và sản phẩm bàn giao của dự án riêng.

**Mục đích:** biến kết quả của năm chặng thành một trang cho người ra quyết định.
AI viết nháp nhanh; bạn giữ quyền với từng con số và từng khuyến nghị.

## Prompt

```
Viết bản nháp TÓM TẮT ĐIỀU HÀNH tối đa 350 từ, tiếng Việt, gửi [chức danh người nhận].

QUYẾT ĐỊNH CẦN ĐƯA RA: [ví dụ: duyệt lịch ca mới cho CH03 từ tuần 05/01/2026]

KẾT QUẢ (chỉ dùng đúng các con số này, không thêm số nào khác):
[dán 5–8 dòng kết quả chính, mỗi dòng một con số kèm đơn vị, ví dụ:
- Tỷ lệ hủy đơn ứng dụng ca Trưa CH03 tăng 18,9 điểm phần trăm từ 01/7, phần riêng so với đối chứng
- Thiệt hại ước tính 5,03 triệu đồng/tuần
- Lịch đề xuất: ... ; lãi ròng tăng 6,11 triệu đồng/tuần so với lịch hiện hành]

GIỚI HẠN CẦN NÓI THẲNG: [ví dụ: dữ liệu không ghi khách tại quầy bỏ về; con số lợi ích
là ước tính dựa trên mô hình]

Cấu trúc bắt buộc:
1. Một câu khuyến nghị đứng đầu, có động từ hành động.
2. Ba lý do, mỗi lý do một con số.
3. Một đoạn "Điều có thể sai" nêu giới hạn và cách theo dõi.
4. Một dòng "Cần anh/chị quyết định" với hạn chót [ngày].

Không dùng từ ngữ quảng cáo, không dùng "đột phá", "tối ưu vượt trội".
```

## Kết quả kỳ vọng

Một trang đọc trong một phút; câu đầu là khuyến nghị; mọi con số đều có trong danh
sách bạn đưa vào; có đoạn nói rõ giới hạn.

## Lưu ý kiểm chứng

- **Đối chiếu từng con số** trong bản nháp với danh sách đầu vào. Mô hình ngôn ngữ
  hay làm tròn lại, đổi đơn vị (triệu ↔ nghìn) hoặc gộp hai số thành một số mới.
- Xóa mọi câu khẳng định nhân quả mạnh hơn bằng chứng (ví dụ "chắc chắn sẽ tăng").
  Chặng 4 cho ước tính dựa trên mô hình, không phải cam kết.
- Người ký tóm tắt là bạn, không phải AI.
