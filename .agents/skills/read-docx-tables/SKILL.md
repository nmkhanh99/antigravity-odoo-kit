---
name: read-docx-tables
description: Trích xuất tất cả bảng từ file .docx — tách rõ struck/surviving/colored per cell, phân tích cấu trúc và thay đổi cột (tên cột, ý nghĩa cột), loại bỏ duplicate merged-cell rows, tóm tắt bảng cần so sánh với BRD. Dùng độc lập hoặc làm bước chuẩn bị cho analyze-brd-changes. Kích hoạt khi user nói "đọc bảng docx", "xem bảng trong file word", "lấy bảng từ docx", "so sánh bảng", "bảng nhân sự trong docx", "extract table".
---

# Read DOCX Tables

## Goal
Trích xuất tất cả bảng DOCX giữ thứ tự tài liệu, hỗ trợ: cell-level markup (`~~struck~~ surviving [+colored]`), phân tích cột (tên đổi, thêm/xóa cột), phát hiện duplicate do merged cell, và tóm tắt bảng cần so sánh với BRD.

## When to use
- "đọc bảng docx", "xem bảng trong file word", "lấy bảng từ docx", "so sánh bảng docx vs BRD"
- Trước khi chạy `analyze-brd-changes` để xem nội dung bảng.

## Instructions

### B1: Xác định cấu hình và Chạy Script
1. Đặt `DOCX_PATH`. Nếu user muốn lọc module: `BRD_SECTION_FILTER = "INV-01"`. Ngược lại `None`.
2. Chạy python template từ `@scripts/table-extractor.py` (dùng dạng heredoc để thay path). Kỹ thuật xử lý:
   - Dùng `body.iterchildren()` map block -> table.
   - So sánh `row_key` tránh merged cell duplicate row.
   - Scan `commentRangeStart` từ XML của cell.
   - Chỉ in bảng ≥ 2 cột và ≥ 2 row.

### B2: Đọc Output
Output gồm 3 phần chính cần phân tích:
- **Phần A (Chi tiết)**: Bảng thống kê `[T4] Module`, có số rows, cell có markup. Cột có markup. Chi tiết từng `HDR`, `R01`.
- **Phần B (Phân tích cột)**: ⚠️ Cột `[1]` đổi tên, cột `[0]` mới hoàn toàn.
- **Phần C (Tóm tắt)**: Bảng nào có nhiều cell markup/comments → BẢNG CẦN SO SÁNH.

### B3: Đọc Markup Cell (Quy Tắc)
- `~~text~~`: Bị gạch bỏ = nội dung CŨ (Xóa)
- `text`: Bình thường = Nội dung CÒN LẠI (Giữ)
- `[HL:text]`: Highlight = Nội dung chú ý / MỚI (Xác nhận/Giữ)
- `[+text]`: Colored = Reviewer TỰ THÊM (Thêm)
- `💬C{id}:text`: Comment = Đọc & Áp dụng
**Mixed:**
- `~~A~~ [HL:B]`: Xóa A thay bằng B.
- `~~A~~`: Bỏ A.
- Nếu markup nhập nhằng hoặc `~~struck~~ [HL:]` thiếu comment: Hỏi lại user.

### B4: Phân Tích Thay Đổi Cột
Dựa trên header có markup `⚠️`:
- **Đổi tên / Mới hoàn toàn**: Cập nhật tên hoặc thêm cột vào BRD. (Nếu thêm mới -> hỏi user ý nghĩa cột).
- **Đổi ý nghĩa (nhiều dòng highlight)**: VD cột "Kho" 10/14 dòng bị highlight -> Cần duyệt từng dòng, không replace toàn cục.
- **Bị xóa**: Header bị `~~struck~~` toàn bộ -> Xóa cột.
- **Structural change (thêm chiều phân loại)**: Bảng cũ 4 cột, bảng mới 5 cột -> Viết lại toàn bộ bảng (Loại "Cập nhật bảng").

### B5: Xuất kết quả
(Tùy chọn) Lưu ra `docs/tables_{tên_file}_{ngày}.md`.

## Constraints
- Dùng bash heredoc `python3 - << 'PYEOF' ... PYEOF` tránh lỗi trắng trong path.
- KHÔNG tự suy diễn chiều thay đổi từ markup — chỉ trích xuất và báo cáo, nếu mâu thuẫn phải hỏi user.
- Bảng có duplicate do merged cell -> skip âm thầm, không báo lỗi.

## Best practices
- Đọc "Phần Phân Tích Cột" trước: có structural change thì không so sánh dòng-by-dòng.
- Bảng phân quyền: ✓ -> ✗ struck là thu hẹp quyền.
- Cột highlight toàn bộ: thường là thêm chiều phân loại địa lý/cấp bậc.
