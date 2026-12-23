# Phân tích kinh doanh: học liệu và skill

Kho này đi kèm sách *Phân tích kinh doanh — Từ dữ liệu đến quyết định* của Nguyễn Ngọc Bình Phương (11 chương). Kho có hai phần:

| Thư mục | Nội dung |
|---|---|
| [`hoc-lieu/`](hoc-lieu/) | Dữ liệu ví dụ và câu lệnh mẫu theo từng chương, dự án vận dụng Sáu Phố |
| [`skills/business-analytics/`](skills/business-analytics/) | Skill cho Claude Code, Codex và Antigravity, dẫn trợ lý AI làm phân tích theo đúng quy trình SOAR của sách |

Để tải cả kho, bấm **Code → Download ZIP** trên GitHub, hoặc chạy:

```bash
git clone https://github.com/phuonglib/business-analytics.git
```

## Học liệu

| Bạn cần | Mở |
|---|---|
| Hướng dẫn chung về học liệu | [`hoc-lieu/README.md`](hoc-lieu/README.md) |
| Số liệu của hình, bảng trong một chương | `hoc-lieu/chuong-NN/du-lieu-vi-du/` (tệp Excel có công thức, đổi số là thấy kết quả đổi theo) |
| Câu lệnh mẫu để làm việc với AI | `hoc-lieu/chuong-NN/prompt/` |
| Dự án Sáu Phố: một bộ dữ liệu, năm loại hình phân tích | [`hoc-lieu/du-an-sau-pho/`](hoc-lieu/du-an-sau-pho/) |
| Làm dự án Sáu Phố trên Google Colab | [`Sau-Pho-Colab.zip`](hoc-lieu/du-an-sau-pho/Sau-Pho-Colab.zip) và [hướng dẫn](hoc-lieu/du-an-sau-pho/colab/HUONG-DAN-COLAB.md) |

Sáu Phố là chuỗi cà phê giả định và dữ liệu của dự án là dữ liệu mô phỏng. Đừng gán số liệu này cho doanh nghiệp có thật nào.

## Skill

Skill `business-analytics` giúp trợ lý AI đi từ một nỗi lo mơ hồ của quản lý đến câu hỏi phân tích, chọn đúng loại hình, kết luận đúng mức bằng chứng và tự kiểm con số trước khi giao.

Cài trên Windows (PowerShell), cho cả Claude Code, Codex và Antigravity:

```powershell
powershell -ExecutionPolicy Bypass -File .\skills\business-analytics\install.ps1
```

Cài trên macOS hoặc Linux, cho Claude Code:

```bash
mkdir -p ~/.claude/skills/business-analytics && cp -R skills/business-analytics/SKILL.md skills/business-analytics/references ~/.claude/skills/business-analytics/
```

Chạy các lệnh trên trong thư mục gốc của kho. Cách cài cho từng công cụ hoặc cho một dự án riêng có trong [README của skill](skills/business-analytics/README.md). Xem skill làm việc trên dữ liệu Sáu Phố ở [phần demo](skills/business-analytics/demo/README.md).
