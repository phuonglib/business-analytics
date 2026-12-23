# Prompt 01 — Khám phá một bộ dữ liệu lạ và đặt câu hỏi mô tả

**Dùng ở:** Dự án vận dụng Sáu Phố, Chặng 1 – Mô tả (và bước đầu của dự án riêng của bạn).

**Mục đích:** nhờ AI đọc từ điển dữ liệu, chỉ ra đơn vị quan sát, đề xuất các bảng
tổng hợp đáng làm đầu tiên, *trước khi* bạn tự tính. AI không được thấy dữ liệu
thật ở bước này; bạn chỉ dán từ điển cột và vài dòng mẫu.

## Prompt

```
Bạn là một nhà phân tích kinh doanh đang nhận bàn giao một bộ dữ liệu lạ.

BỐI CẢNH: [mô tả doanh nghiệp trong 2–3 câu, ví dụ: chuỗi 6 cửa hàng cà phê tại
TP.HCM, năm 2025, bán tại quầy và qua ứng dụng giao hàng]
NGƯỜI ĐẶT HÀNG PHÂN TÍCH: [chức danh, ví dụ: giám đốc vận hành]
MỐI LO CỦA HỌ: [nguyên văn, ví dụ: "Nửa cuối năm có cửa hàng đi xuống, tôi chưa rõ là cửa hàng nào"]

TỪ ĐIỂN CỘT:
[dán bảng từ điển cột, kèm đơn vị đo]

NĂM DÒNG ĐẦU:
[dán 5 dòng CSV]

Hãy làm đúng bốn việc, đánh số:
1. Nói rõ một dòng dữ liệu đại diện cho điều gì (đơn vị quan sát) và các cấp tổng
   hợp có thể dựng lên từ đó.
2. Đề xuất tối đa 5 chỉ số mô tả nên tính đầu tiên. Với mỗi chỉ số: tử số, mẫu số,
   cấp tổng hợp và vì sao nó liên quan tới mối lo ở trên.
3. Chỉ ra 3 chỗ trong dữ liệu dễ làm người phân tích tính sai (ví dụ: cột nào bị
   kiểm duyệt, cột nào đã là kết quả của cột khác, ngày nào có thể thiếu).
4. Đề xuất cách so sánh công bằng giữa các cửa hàng có quy mô khác nhau.

Không tự bịa con số. Nếu cần một thông tin không có trong từ điển, hãy hỏi lại.
```

## Kết quả kỳ vọng

- Việc 1 nêu được: mỗi dòng là **một ca của một cửa hàng trong một ngày**; gộp lên
  được cửa hàng × ngày, cửa hàng × tháng, cửa hàng × kỳ.
- Việc 2 có ít nhất doanh thu bình quân mỗi ngày mở cửa (không dùng tổng doanh thu,
  vì các kỳ dài ngắn khác nhau) và tỷ lệ hủy đơn ứng dụng.
- Việc 3 nhắc được rằng `ly_tai_quay` không ghi khách bỏ về, và `ly_ud_giao` đã
  trừ đơn hủy.

## Lưu ý kiểm chứng

- Đối chiếu từng chỉ số AI đề xuất với từ điển: tử số và mẫu số có thật sự tồn tại
  trong dữ liệu không? AI hay đề xuất chỉ số cần cột không có (ví dụ "lợi nhuận").
- Tự tính 1–2 chỉ số bằng PivotTable rồi so với `MoTa` trong `du-an-sau-pho.xlsx`.
- Người chịu trách nhiệm cho câu hỏi là bạn. Ghi lại câu hỏi cuối cùng vào
  phiếu tóm tắt SOAR của chặng.
