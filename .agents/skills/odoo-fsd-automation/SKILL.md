---
name: odoo-fsd-automation
description: Hệ thống tự động hóa FSD - tạo tài liệu Functional Specification Document từ Markdown sang Corporate DOCX Template. Use when the user asks to automate FSD creation, generate DOCX from markdown, or build document automation pipeline.
---

# FSD Automation

## Goal
Giúp agent tự động hóa việc tạo tài liệu Functional Specification Document (FSD) từ Markdown sang Corporate DOCX Template.

## When to use this skill
- "tạo FSD", "generate FSD"
- "markdown to DOCX", "document automation"
- "FSD pipeline", "automated documentation"

## Instructions

### 1. Pipeline Overview
```
Markdown Data → Analyze → Map to Template → Fill DOCX → Verify → Output
```

### 2. Components
| Component | Purpose | Location |
|-----------|---------|----------|
| `analyze_md_data.py` | Parse markdown structure | scripts/ |
| `analyze_docx_template.py` | Parse DOCX template placeholders | scripts/ |
| `md_to_docx_engine.py` | Fill DOCX from markdown data | scripts/ |
| `verify_docx_output.py` | Validate output completeness | scripts/ |

### 3. Quy trình
1. **Analyze Template**: Parse DOCX template → extract placeholders
2. **Analyze Data**: Parse markdown → extract sections, tables, data
3. **Map**: Create mapping matrix (placeholder → data source)
4. **Fill**: Run engine to populate template
5. **Verify**: Check output for missing data, formatting issues

### 4. Mapping Matrix (JSON)
```json
{
  "document_title": {"source": "h1", "transform": "text"},
  "table_requirements": {"source": "section_3.table", "transform": "table"},
  "version": {"source": "frontmatter.version", "transform": "text"}
}
```

### 5. Execution
```bash
python scripts/analyze_docx_template.py template.docx > template_analysis.json
python scripts/analyze_md_data.py data.md > data_analysis.json
python scripts/md_to_docx_engine.py --template template.docx --data data.md --output output.docx
python scripts/verify_docx_output.py output.docx
```

## Constraints
- Template placeholders PHẢI match mapping keys.
- Output PHẢI pass verification (100% placeholders filled).
- Backup template trước khi modify.

## Best practices
- Dry-run verify trước khi final output.
- Keep mapping matrix updated khi template changes.
- Version control cho templates.
