---
description: Tự động điền dữ liệu từ file Markdown vào Corporate Template DOCX. Pipeline analyze → map → fill → verify.
---

# Workflow: DOCX Filler

Tự động ánh xạ Markdown data và điền vào Corporate DOCX Template.

## Nguyên tắc
- AI phân tích, Script thực thi
- Không hardcode, No Empty Bullets

## Yêu cầu
- File DOCX template
- File Markdown data
- Skill: `odoo-docx-mapping`

## Các bước

### Bước 1: Phân tích Template (Script)
```bash
python3 scripts/analyze_docx_template.py --input <TEMPLATE.docx> --output <structure.json>
```

### Bước 2: Phân tích Markdown (AI trực tiếp)
AI đọc .md: metadata, sections, tables, data.

### Bước 3: Đề xuất Ma trận Ánh xạ
AI đối chiếu template vs data → bảng mapping.
**DỪNG LẠI** — hỏi user review.

### Bước 4: User Review
Duyệt mapping, điều chỉnh nếu cần.

### Bước 5: Execute
```bash
python3 scripts/md_to_docx_engine.py --instructions fill.json --template <T.docx> --output <result.docx>
python3 scripts/verify_docx_output.py --input <result.docx>
```

## Output: `result.docx` + verification report
