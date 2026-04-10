---
name: mermaid-flow
description: Hiểu, vẽ mới và sửa Mermaid flowchart trong BRD/FRD Odoo — tuân thủ style guide màu sắc và pattern của dự án SPS (flowchart TD, 8 loại node màu, annotation transparent, multi-source diamond). Kích hoạt khi user nói "giải thích luồng", "vẽ mermaid", "sửa luồng", "thêm bước", "cập nhật flowchart", "mermaid bị lỗi", "so sánh luồng".
---

# Mermaid Flow Skill

## Goal
Xử lý Mermaid diagram trong BRD theo 3 chế độ (Hiểu, Vẽ, Sửa). Luôn tham chiếu `@resources/style-guide.md` và `@resources/patterns.md`. Khác biệt với BRD thì dùng `analyze-docx-flows` để so sánh.

## When to use
- "giải thích luồng", "vẽ luồng", "sửa luồng", "thêm bước", "đổi actor"
- "mermaid lỗi không render", "so sánh luồng BRD với ảnh docx"

## Instructions

### 1. HIỂU — Giải thích diagram
1. **Đọc diagram**. Xác định loại pattern (linear / decision / multi-source / approval).
2. **Mô tả**: Liệt kê Actor, Các bước chính, Điều kiện rẽ nhánh (Diamond `text` → Nếu A/B), Subprocess `[[...]]`, và Ngoài ERP (dash border).
3. (Tùy chọn) So sánh với ảnh docx dùng `analyze-docx-flows`.

### 2. VẼ — Tạo diagram mới
1. **Thu nhập thông tin**: Các bước, Actor, rẽ nhánh, ngoài ERP, subprocess.
2. **Chọn pattern** (`@resources/patterns.md`): Linear, Decision, Multi-source, Approval, Subprocess.
3. **Viết diagram**: `flowchart TD` + nodes (ID ngắn, không dấu) + diamonds + end node (màu pink) + note annotations + style blocks.
4. **Kiểm tra**: Mọi node ID duy nhất; bọc label có ký tự đặc biệt `"..."`; số `note` = số `step` annotation.
5. **Xuất**: Đưa vào section tương ứng trong BRD.

### 3. SỬA — Cập nhật diagram
1. **Đọc diagram hiện tại**.
2. **Xác định loại thay đổi**: Đổi tên (sửa label), Thêm bước (thêm node/arrow), Bỏ bước (xóa node/arrow), Thêm nhanh/nguồn, Đổi in-ERP thành ngoài ERP (đổi style thành `#F5F5F5` `stroke-dasharray:4`), Đổi thành Subprocess (`[["..."]]`).
3. **Cập nhật `linkStyle`**: Rất quan trọng khi thêm/xóa node hoặc mũi tên. Đếm lại thứ tự link nối từ trên xuống để style cho transparent link.
4. **Apply**: Edit trực tiếp block mermaid trong file BRD.

### 4. SO SÁNH Mermaid vs Ảnh Docx
1. Đọc Mermaid từ BRD (nodes + edges).
2. Dùng `analyze-docx-flows` đọc ảnh tương ứng.
3. Báo cáo Delta: Actor đổi, Bước mới, Bước bỏ, Đổi thứ tự.

## Constraints
- Luôn dùng `flowchart TD` (top-down), không dùng `LR`, `BT`.
- KHÔNG tự bịa actor hay tên bước.
- Annotation transparent link bắt buộc khi có note nodes.
- Theo `doc-no-inference`: nếu diagram docx và BRD mâu thuẫn → báo cáo, không tự chọn.
- Khi sửa BRD: chỉ sửa block mermaid.

## Best practices
- Diagram > 15 nodes: hỏi user tách thành 2 sub-diagrams.
- `note00` anchor node luôn cần, dù chỉ có 1 note.
- Luôn kiểm tra lại index của `linkStyle` trước khi output.
