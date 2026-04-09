# FSD Automation Skill (Hệ thống tự động hóa FSD)

Kỹ năng này giúp tự động hóa việc tạo tài liệu Functional Specification Document (FSD) từ Markdown sang Corporate DOCX Template dành cho Odoo 19.

## 🛠️ Thành phần (Components)

- **Engine:** `scripts/md_to_docx.py` (Xử lý XML, Paragraph Normalization, Cloning).
- **Mapping Plan:** `KHSX/mapping_plan.md` (Định nghĩa ánh xạ từ MD sang DOCX Anchor).

## 🚀 Cách vận hành (Execution)

Chạy lệnh sau tại thư mục gốc của dự án:

```bash
python3 business-specs/scripts/md_to_docx.py \
  -i business-specs/KHSX/PLA-00_fsd_khsx_master.md \
  -t business-specs/KHSX/FSD.docx \
  -o business-specs/KHSX/PLA-00_fsd_khsx_master.docx \
  -p business-specs/KHSX/mapping_plan.md
```

## 📋 Ghi chú Kỹ thuật (Key Features)

1. **Sub-rule Filling (FIXED "Trắng tinh"):** Engine hiện đã hỗ trợ đệ quy để điền nội dung con (Danh mục, Tham số, Giao diện...) cho từng phân hệ được nhân bản.
2. **Traceability Matrix:** Tự động điền mã FRD-PLA-02-X và trạng thái vào đúng bảng truy vết trong template.
3. **Metadata Mapping:** Hỗ trợ Placeholder toàn cục như `[DỰ ÁN:]`, `[PHIÊN BẢN:]` lấy từ bảng đầu tiên trong Markdown.
4. **Scorched Earth Normalization:** Làm sạch XML của Word để đảm bảo tìm thấy mọi placeholder dù bị chia cắt bởi format.

---
Bàn giao bởi Antigravity Orchestrator.
