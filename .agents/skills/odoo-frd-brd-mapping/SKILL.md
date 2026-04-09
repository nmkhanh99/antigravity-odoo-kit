---
name: odoo-frd-brd-mapping
description: Kỹ năng ánh xạ BRD sang FRD chuẩn Odoo 19 - chuyển đổi Business Requirements sang Implementation-Ready FRD. Use when the user asks to map BRD to FRD, convert business requirements, or create functional specification from BRD.
---

# BRD to FRD Mapping (Odoo 19)

## Goal
Giúp agent chuyển đổi Business Requirement Document (BRD) sang Functional Requirement Document (FRD) implementation-ready cho Odoo 19.

## When to use this skill
- "chuyển BRD sang FRD", "BRD to FRD"
- "mapping requirements", "functional spec"
- "từ yêu cầu nghiệp vụ sang FRD"

## Instructions

### 1. FRD 14-Section Template
1. **Overview** — Tổng quan module
2. **Scope** — Phạm vi
3. **Glossary** — Thuật ngữ
4. **User Roles** — Nhóm người dùng
5. **Data Model** — Models & fields
6. **Business Logic** — Computed fields, constraints, workflows
7. **Configuration** — Catalogs & parameters
8. **UI Specification** — Views (Form, List, Kanban...)
9. **Reports** — PDF/Excel reports
10. **Security** — Groups, ACL, record rules
11. **Integration** — API, external systems
12. **Migration** — Data migration plan
13. **Testing** — Test scenarios
14. **Appendix** — Diagrams, references

### 2. BRD → FRD Mapping Logic
| BRD Element | FRD Section | Action |
|-------------|-------------|--------|
| Business process | §6 Business Logic | Extract state machine, workflows |
| User story | §8 UI Spec | Design views, buttons, filters |
| Data entity | §5 Data Model | Define models, fields, relations |
| Access control | §10 Security | Define groups, ACL, rules |
| Report needs | §9 Reports | Specify report templates |
| Business rules | §6 Constraints | Convert to @api.constrains |

### 3. Quy trình
1. **Parse BRD** → Extract entities, processes, roles, rules
2. **Map to Odoo concepts** → Models, views, security, automation
3. **Enrich with Odoo patterns** → Mixins, sequences, mail.thread
4. **Generate FRD sections** → 14-section format
5. **Review gaps** → Missing specs, ambiguous requirements

## Constraints
- Mỗi BRD requirement PHẢI trace được đến FRD section.
- FRD PHẢI đủ chi tiết để developer implement mà không cần hỏi thêm.
- KHÔNG bỏ sót business rules từ BRD.

## Best practices
- Dùng traceability matrix (BRD req → FRD section → implementation).
- Identify Odoo standard features trước khi custom.
- Ghi rõ assumptions và out-of-scope items.
