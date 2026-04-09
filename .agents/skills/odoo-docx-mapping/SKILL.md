---
name: odoo-docx-mapping
description: Hướng dẫn phân tích chuyên sâu mối quan hệ giữa Template DOCX và Markdown, lập Ma trận Ánh xạ. Use when the user asks to map DOCX template, analyze document structure, or create mapping matrix.
---

# DOCX Mapping Analysis

## Goal
Giúp agent phân tích mối quan hệ giữa Template DOCX và Markdown data, tạo ma trận ánh xạ chính xác.

## When to use this skill
- "phân tích DOCX", "mapping DOCX"
- "ánh xạ template", "ma trận mapping"
- "DOCX to Markdown", "template analysis"

## Instructions

### 1. Phân tích Template DOCX
- Xác định các placeholder/merge fields trong template
- Phân loại: static text vs dynamic content
- Xác định tables, loops, conditional sections

### 2. Ma trận Ánh xạ
| # | DOCX Element | Type | MD Section | Data Source | Notes |
|---|-------------|------|------------|-------------|-------|
| 1 | `{project_name}` | Text | H1 Title | `doc.title` | Required |
| 2 | `{table_requirements}` | Table | Section 3 | `requirements[]` | Loop |
| 3 | `{logo}` | Image | - | `company.logo` | Optional |

### 3. Quy trình
1. Parse template → list tất cả placeholders
2. Parse markdown → list tất cả sections/data
3. Tạo mapping matrix (1:1, 1:N, N:1)
4. Xác định gaps (missing data, unused placeholders)
5. Tạo fill instructions JSON

### 4. Fill Instructions Template
```json
{
  "mappings": [
    {"placeholder": "{project_name}", "source": "title", "transform": "none"},
    {"placeholder": "{table_*}", "source": "requirements", "transform": "table_loop"}
  ]
}
```

## Constraints
- Mapping PHẢI cover 100% placeholders trong template.
- Xác định rõ transform type: none, table_loop, conditional, image.
- Report gaps rõ ràng cho user review.

## Best practices
- Phân tích template trước, markdown sau.
- Dùng scripts/ cho automated analysis khi có thể.
