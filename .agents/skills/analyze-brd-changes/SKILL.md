---
name: analyze-brd-changes
description: Phân tích file phản hồi (.docx) so sánh với BRD/PRD/FRD gốc — đọc toàn bộ nội dung docx (comments, strikethrough, highlight, màu reviewer, cấu trúc heading/paragraph/table) để tạo bảng thay đổi chi tiết và xuất Excel. Kích hoạt khi user nói "phân tích phản hồi", "đọc docx phản hồi", "so sánh BRD", "phân tích thay đổi", "tạo báo cáo thay đổi".
---

# Analyze BRD Changes

## Goal
Đọc **toàn bộ nội dung** file `.docx` phản hồi — không chỉ annotations mà còn cả thân bài tài liệu — so sánh với BRD/PRD/FRD gốc trong `brds/`, rồi tạo bảng phân tích thay đổi có cặp **"Nội dung hiện tại → Cần sửa thành"** đầy đủ.

**Nguồn thay đổi được đọc:**

| Nguồn | Ý nghĩa | Cách đọc |
|-------|---------|----------|
| **Comment** | Reviewer ghi chú yêu cầu sửa | `word/comments.xml` |
| **Strikethrough** | Nội dung cần XÓA | `run.font.strike == True` |
| **Highlight vàng** | Reviewer đánh dấu cần chú ý | `run.font.highlight_color is not None` |
| **Màu chữ đỏ** | Reviewer tự thêm/sửa trực tiếp | `rPr > w:color[@w:val]` trong `REVIEWER_COLORS` |
| **Nội dung paragraph/table** | Văn bản gốc bị đánh dấu | `para.text`, `cell.text` theo heading section |

## When to use this skill
- "phân tích phản hồi", "đọc docx phản hồi", "xem comment docx"
- "so sánh BRD", "phân tích thay đổi", "tạo báo cáo thay đổi"
- Sau khi nhận file `.docx` có comment/track changes từ KH hoặc reviewer

## Instructions

### Bước 1 — Chạy script trích xuất toàn bộ nội dung docx
Dùng skill `extract-docx-comments` để lấy 6 nhóm dữ liệu (comments, strike, tracked changes, highlights, colored text, comment map). Yêu cầu làm theo Hướng dẫn trong skill đó (chú ý Constraints không tự cài pip package ngầm).

**Lưu ý**: Nên chạy `inspect-docx-markup` trước nếu là file mới lần đầu.

Script trả về:
- **comments{}** — `{id: {author, date, text}}`
- **structure[]** — danh sách blocks theo thứ tự tài liệu: `heading | paragraph | table`
  - Mỗi paragraph block có: `section` (heading cha), `full_text`, `has_strike`, `strike_text`, `has_highlight`, `highlight_text`, `has_color`, `colored_text`, `comment_ids`
  - Mỗi table block có: `section`, `rows[][]` (cell data tương tự)
- **comment_map{}** — `{id: {section, context, strike, highlight, colored}}`

**Lưu ý kỹ thuật:**
- Dùng `body.iterchildren()` để giữ đúng thứ tự paragraph và table (không dùng `doc.paragraphs` riêng lẻ — mất thứ tự so với table)
- Map `{element: object}` cho para và table trước khi iterate để tra nhanh
- Strikethrough = text bị loại; highlight = text cần chú ý; colored = reviewer tự thêm
- Namespace `w:` = `http://schemas.openxmlformats.org/wordprocessingml/2006/main`

### Bước 2 — Đọc BRD gốc tương ứng
- Đọc file BRD trong `brds/` liên quan đến section đang phân tích
- Map heading trong docx → section trong BRD (thường khớp theo tên mục)
- **BẮT BUỘC**: Đọc **toàn bộ** BRD gốc (không skip section nào) — vì strike/highlight có thể nằm ở bảng tham chiếu §1.2, bảng phân quyền §2.6, hoặc bất kỳ bảng nào

### Bước 3 — Phân tích từng thay đổi — xây cặp hiện tại → đề xuất

> ⚠️ **CRITICAL**: PHẢI xử lý **TOÀN BỘ** entries (không limit "top 30" hay "top 50"). Nếu có 269 đoạn strike thì phải so sánh cả 269 đoạn. Đây là lỗi phổ biến nhất gây miss thay đổi.

Với **mỗi** thay đổi, xác định:
1. **Nguồn** = comment / strike / highlight / colored (hoặc kết hợp)
2. **Nội dung hiện tại** = text trong docx tại vị trí đó (`full_text` hoặc cell text)
3. **Nội dung bị gạch bỏ** = `strike_text` (phần bị xóa trong text hiện tại)
4. **Đề xuất sửa thành** = `full_text` SAU KHI loại bỏ `strike_text` + nội dung từ comment/colored text
5. **Loại thay đổi** = theo `resources/change-types.md`

**Quy tắc xây cặp:**

| Trường hợp | "Nội dung hiện tại" | "Cần sửa thành" |
|-----------|---------------------|-----------------|
| Comment trên đoạn text | `full_text` của đoạn | Text từ comment |
| Strikethrough (có comment) | Text bị gạch (`strike_text`) | Phần giữ lại + hướng dẫn từ comment |
| **Strikethrough (không có comment)** | **`full_text` chứa strike** | **`full_text` after removing `strike_text`** — so sánh kết quả với BRD, nếu BRD vẫn chứa phần strike → BRD chưa cập nhật |
| Highlight + comment kèm | Text được highlight | Hướng dẫn từ comment |
| Colored text (reviewer tự viết) | — (thêm mới) | `colored_text` = nội dung reviewer muốn thêm |
| Markup không có comment | Ghi rõ loại markup + text | "(cần xác nhận với reviewer)" |

### Bước 4 — Tạo bảng phân tích

| # | Section (BRD) | Nội dung hiện tại | Cần sửa thành | Loại thay đổi | Nguồn |
|---|--------------|-------------------|---------------|---------------|-------|

- **Section**: heading trong docx → ánh xạ đến section BRD gốc
- **Nguồn**: `C{id} – {author} – {date}: "{trích dẫn}"` hoặc `Strike – không có comment` hoặc `Highlight + C{id}`

### Bước 5 — Hỏi user về markup không rõ nghĩa
Theo `doc-open-questions` rule: với các đoạn có highlight/strike nhưng KHÔNG có comment kèm → hỏi user ý nghĩa trước khi phân loại. Không tự suy diễn.

### Bước 6 — Xuất Excel
Giao tiếp với hệ thống `export-excel` (Universal Builder):
- Tạo 1 file `docs/analysis_xyz.json` theo schema của `export-excel/SKILL.md`
- Thiết lập `color_mapping` chứa Bảng mã màu chuẩn từ `resources/change-types.md`
- Chạy bash command để xuất Excel:
```bash
python3 .agents/skills/export-excel/scripts/universal_builder.py docs/analysis_xyz.json
```

### Bước 7 — Cập nhật tài liệu gốc
Sau khi user xác nhận kết quả phân tích trên File Excel, áp dụng thay đổi vào BRD/PRD/FRD gốc.

## Constraints
- **KHÔNG** tự suy diễn — tuân thủ `doc-no-inference` rule
- **CẤM** tự động chạy lệnh `pip install` hoặc bất kỳ package nào ngầm
- Dùng `python3 - << 'PYEOF' ... PYEOF` heredoc tránh lỗi path ký tự đặc biệt
- Mỗi lần xử lý **một module** (INV-01, INV-02...) để tránh nhầm lẫn
- Highlight/Strike không có comment: **hỏi user** — không tự đặt thành "Bỏ" hay "Làm rõ"
- Tách biệt rõ giữa Bước 6 và Bước 7. Thường phải xin phép nghiệm thu file excel thay đổi trước khi sửa đổi file .md.
- **CẤM** limit/truncate danh sách strike/highlight ("top 30", "first 50"…). PHẢI xử lý TOÀN BỘ entries.

## Best practices
- In tổng số trước (`X comments | Y blocks strike | Z blocks highlight`) để user xác nhận
- Ưu tiên đọc "blocks có markup nhưng KHÔNG có comment" — đây thường là thay đổi bị bỏ sót
- Khi `strike_text` và `colored_text` xuất hiện cùng đoạn → strike = cũ bị xóa, colored = mới được thêm → đây là cặp thay thế rõ ràng nhất
- `comment_map` thiếu (~25 comments không map được) vì comment gắn vào table cell nested — đọc thêm section output "BLOCKS CÓ MARKUP" để bù
- Ghi đầy đủ `comment_id` cột cuối để kiểm chứng chéo với file word
- Tham chiếu `resources/change-types.md` cho bảng phân loại và màu sắc Excel
- **Đặc biệt chú ý bảng trong table cells** (§1.2 Tham chiếu, §2.6 Phân quyền, §3.x Validation) — strikes/highlights trong table cell rất dễ bị bỏ sót nếu chỉ scan paragraphs
- **Bước 7 (Cập nhật BRD)**: Sau khi sửa xong, PHẢI chạy verify script so sánh lại từng entry strike/highlight với BRD mới để đảm bảo không miss. Script verify cần duyệt **toàn bộ** entries, không truncate
