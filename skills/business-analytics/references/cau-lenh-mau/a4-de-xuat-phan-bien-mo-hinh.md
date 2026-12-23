# Prompt 04 — Phản biện một mô hình quyết định trước khi đem dùng

**Dùng ở:** Dự án vận dụng Sáu Phố, Chặng 4 – Đề xuất.

**Mục đích:** một mô hình tối ưu chỉ tốt bằng các giả định của nó. Prompt này đảo
vai: AI không xây mô hình, AI **tìm chỗ mô hình của bạn có thể sai** và chỉ ra sai
theo hướng nào.

## Prompt

```
Dưới đây là một mô hình quyết định xếp ca. Hãy đóng vai một quản lý cửa hàng
nhiều kinh nghiệm và hoài nghi.

MÔ HÌNH:
- Biến quyết định: số nhân viên s (từ [2] đến [7]) cho mỗi ca của mỗi ngày trong tuần.
- Nhu cầu: dự báo D của từng ca, đưa vào dưới dạng [5] kịch bản bằng nhau
  (D nhân [0,866; 0,964; 1,015; 1,065; 1,179]).
- Mức sử dụng u = D / (s × 4 giờ × [20] ly/người/giờ), chặn ở 0,9.
- Tỷ lệ hủy đơn ứng dụng h = 1/(1 + e^-(α + β·u/(1 − u))), α = [−3,752], β = [0,638].
- Mục tiêu: tối đa hóa số dư đảm phí kỳ vọng trừ tiền lương; lương [140.000] đồng/ca.
- Bỏ qua: [liệt kê, ví dụ: khách tại quầy bỏ về khi chờ lâu; chi phí đào tạo; mong
  muốn của nhân viên về lịch làm].

KẾT QUẢ: [dán lịch tối ưu và so sánh với lịch hiện hành]

Hãy:
1. Liệt kê tối đa 6 giả định ngầm của mô hình mà người lập có thể chưa nói ra.
2. Với mỗi giả định trong danh sách "Bỏ qua" và ở bước 1: nếu thực tế khác, lịch
   tối ưu sẽ THỪA hay THIẾU người? Lợi ích ước tính bị phóng đại hay bị đánh giá thấp?
3. Đề xuất 3 phép thử độ nhạy cụ thể (đổi thông số nào, đổi bao nhiêu) đáng làm nhất.
4. Nêu 2 điều quản lý cửa hàng sẽ hỏi trước khi chịu áp dụng lịch này.

Không đề xuất mô hình mới phức tạp hơn. Chỉ phản biện mô hình đã cho.
```

## Kết quả kỳ vọng

- Nhận ra rằng bỏ qua khách tại quầy bỏ về làm **đánh giá thấp** lợi ích của việc
  thêm người, tức sai lệch đi về phía thận trọng.
- Nhận ra mô hình giả định công suất 20 ly/người/giờ như nhau cho mọi nhân viên và
  mọi ca. Nhân viên mới vào thường chậm hơn.
- Đề xuất thử độ nhạy với: định mức công suất (18 và 22), độ rộng của các kịch bản
  và hệ số β.

## Lưu ý kiểm chứng

- Với mỗi phép thử độ nhạy AI đề xuất, **tự làm** trên sheet `DeXuat` (sửa ô vàng)
  rồi xem lịch tối ưu có đổi không. Nếu lịch không đổi trong cả dải hợp lý thì
  khuyến nghị của bạn vững; nếu đổi thì phải nói rõ trong báo cáo.
- AI có thể nêu "rủi ro" chung chung (dữ liệu không đầy đủ, thị trường biến động).
  Gạch bỏ mọi ý không chỉ ra được *hướng* sai lệch của kết quả.
