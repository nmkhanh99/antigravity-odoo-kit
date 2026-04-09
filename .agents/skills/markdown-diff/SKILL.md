---
name: markdown-diff
description: Kỹ năng so sánh nội dung 2 file Markdown, tìm ra sự khác biệt về cấu trúc và văn bản. Use when the user asks to compare markdown files, diff markdown, or analyze changes between two markdown files.
---

# Kỹ năng: So sánh Markdown (Markdown Diff)

## Goal
Cung cấp phân tích và so sánh chính xác giữa hai file Markdown. Kỹ năng này giúp xác định những thay đổi về nội dung, cấu trúc (Headers, Lists, Tables) và định dạng giữa các phiên bản tài liệu.

## When to use this skill
- Khi người dùng yêu cầu "so sánh 2 file markdown".
- Khi cần tìm sự khác biệt (diff) giữa các bản nháp (drafts) hoặc tài liệu FRD/BRD.
- Khi cần review những thay đổi trước khi gộp (merge) tiến độ công việc.

## Instructions
1. **Xác định các tệp (Identify Files):** Xác định đường dẫn tuyệt đối (Absolute Path) của 2 file Markdown cần so sánh.
2. **Đọc Nội dung (Read Content):**
   - Sử dụng công cụ `view_file` để đọc nội dung cả hai file nếu chúng không quá dài (dưới 800 dòng).
   - Nếu file quá dài, hãy cân nhắc sử dụng công cụ `run_command` với lệnh `diff -u <file1> <file2>` hoặc một script Python nhỏ sử dụng `difflib` để lấy sự khác biệt.
3. **Phân tích Ngữ nghĩa (Semantic Analysis):**
   - Đừng chỉ so sánh từng dòng (line-by-line) một cách máy móc. Hãy tập trung vào **ngữ nghĩa**.
   - Tìm kiếm Header nào được thêm/sửa/xoá.
   - Bảng (Tables) có thay đổi cột hay dòng dữ liệu nào không?
   - Các danh sách (Lists), link hoặc format có gì thay đổi?
4. **Trình bày Kết quả (Present Results):**
   - Trình bày cho người dùng một bản tóm tắt các thay đổi.
   - Nếu có ít thay đổi, có thể dùng code block `diff` để hiển thị:
     ```diff
     - Dòng cũ
     + Dòng mới
     ```
   - Nếu thay đổi lớn, hãy tóm tắt theo từng phần (Section) của tài liệu. Khuyên dùng bảng (table) hoặc gạch đầu dòng chi tiết.
   - Nếu được yêu cầu, có thể tạo Artifact Markdown (ví dụ `markdown_comparison.md`) để dễ dàng đọc báo cáo chi tiết.

## Constraints
- **KHÔNG** chỉnh sửa nội dung trừ khi người dùng yêu cầu cập nhật lại file.
- **KHÔNG** trả về toàn bộ text của file, chỉ tập trung vào "Sự khác biệt".
- Phải dùng ngôn ngữ Tiếng Việt khi giải thích kết quả cho người dùng.

## Best practices
- Dùng Markdown Diff Format `diff` để làm nổi bật sự khác biệt nhỏ.
- Đối với các tài liệu tài chính / yêu cầu (như BRD, FRD): Cần đặc biệt chú ý đến các thay đổi về "con số", "điều kiện logic", hoặc "bảng quy tắc".
