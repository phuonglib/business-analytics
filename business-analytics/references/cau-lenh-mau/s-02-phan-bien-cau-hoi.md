# Câu lệnh mẫu 2: Nhờ AI phản biện một câu hỏi phân tích

**Dùng ở:** Chương 2, mục “Xác định câu hỏi trong kỷ nguyên trí tuệ nhân tạo tạo sinh”.

**Mục đích:** đảo vai. AI không viết câu hỏi thay bạn, nó chỉ ra những chỗ câu hỏi của bạn còn có thể hiểu theo hai cách. Câu lệnh in trong sách có năm điểm; bản này thêm điểm (5) về hành động. Dùng sau khi đã có một câu hỏi mình tin là tốt (chẳng hạn câu được chọn từ bảng của câu lệnh mẫu 1).

## Câu lệnh

```
Bạn là một nhà phân tích kinh doanh nhiều kinh nghiệm. Tôi đang chuẩn bị một dự án
phân tích cho [tên doanh nghiệp hoặc bộ phận]. Kết quả sẽ giúp [ai] quyết định [điều gì].
Câu hỏi phân tích hiện tại là: "[câu hỏi]". Dữ liệu dự kiến lấy từ [nguồn], trong đó mỗi
dòng dữ liệu là [một đơn hàng / một khách hàng / ...].

Đừng viết lại câu hỏi thay tôi. Hãy phản biện nó theo sáu điểm:
(1) Câu hỏi đang nói về thực thể hoặc sự kiện nào? Có chỗ nào hai người có thể hiểu
    thành hai đối tượng khác nhau không?
(2) Đơn vị quan sát của dữ liệu có khớp với cấp mà câu hỏi muốn kết luận không?
(3) Với mỗi chỉ số trong câu hỏi, liệt kê các cách chọn tử số, mẫu số hoặc điều kiện
    loại trừ có thể cho ra con số khác nhau.
(4) Câu hỏi thuộc loại hình phân tích nào? Có dấu hiệu nào cho thấy người hỏi thực ra
    cần một loại hình khác không (ví dụ câu "nếu... thì..." bị coi là đề xuất, câu
    "có... không?" giấu một câu hỏi nhân quả)?
(5) Hai kết quả khả dĩ của câu hỏi có dẫn tới hai hành động khác nhau không?
(6) Nêu tối đa ba rủi ro suy luận, chẳng hạn gộp nhóm làm che khuất xu hướng, hoặc
    nhầm khả năng dự đoán với quan hệ nhân quả.
Trả lời ngắn, đúng sáu mục.
```

## Kết quả kỳ vọng

Sáu nhóm nhận xét ngắn, mỗi nhóm chỉ ra một chỗ câu hỏi còn mơ hồ. Thứ cần nhận về là danh sách những điều phải hỏi lại người đặt hàng phân tích, không phải một câu hỏi mới viết sẵn.

## Lưu ý kiểm chứng

- AI không nhìn thấy hệ thống dữ liệu của doanh nghiệp: mọi nhận xét về đơn vị quan sát hay định nghĩa chỉ số phải được đối chiếu với người quản lý dữ liệu và với chính bảng dữ liệu.
- Gạch bỏ các nhận xét chung chung không chỉ ra được *hai cách hiểu cụ thể* của câu hỏi.
