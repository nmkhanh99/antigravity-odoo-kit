---
description: Kiểm tra chất lượng FRD theo checklist chuẩn Odoo 19. Rà soát completeness, Odoo compliance, bilingual format, security spec, và traceability.
---

# Workflow: Audit FRD

Kiểm tra chất lượng FRD đã viết, đảm bảo đủ chi tiết và chuẩn Odoo 19.

## Yêu cầu
- File FRD cần audit (path)
- BRD/PRD gốc (nếu có)

## Các bước

### Bước 1: Check 14 sections
Verify mỗi section tồn tại: Overview, Scope, Glossary, User Roles, Data Model, Business Logic, Configuration, UI Spec, Reports, Security, Integration, Migration, Testing, Appendix.

### Bước 2: Check Odoo 19 Compliance
- `<list>` không `<tree>`?
- Direct modifiers không `attrs`?
- `res.groups.privilege` không `ir.module.category`?
- `models.Constraint` không `_sql_constraints`?
- `<chatter/>` shorthand?

### Bước 3: Check Bilingual Format
- Labels: `Vietnamese (English)` format?
- Selection values: table VN + EN?
- Consistency xuyên suốt document?

### Bước 4: Check Traceability
- Mỗi BRD requirement → FRD section?
- Mỗi model → security spec?
- Mỗi business rule → implementation spec?

### Bước 5: Tạo Audit Report
Scoring: 5/5 production-ready, 4/5 minor fixes, 3/5 cần bổ sung, <3 rewrite.

## Output: Audit report
