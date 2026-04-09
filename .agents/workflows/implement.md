---
description: Pipeline implement feature Odoo 19 từ spec đến code đến test đến commit. Orchestrate @odoo-lead, @odoo-backend, @odoo-frontend, @tester, @committer.
---

# Workflow: Implement

Pipeline implement feature/module Odoo 19 end-to-end.

## Yêu cầu
- dev-spec.md + architecture.md
- Module path

## Các bước

### Bước 1: Validate Input
Kiểm tra dev-spec.md + architecture.md tồn tại.
Thiếu → yêu cầu chạy @architect trước.

### Bước 2: Backend (@odoo-backend)
- Đọc dev-spec + architecture
- Tạo: models/*.py, security/*, data/*, wizard/*.py, __init__.py

### Bước 3: Frontend (@odoo-frontend)
- Đọc dev-spec + model files vừa tạo
- Tạo: views/*.xml, menus.xml, wizard views, reports

### Bước 4: Review (@odoo-lead)
- Check manifest ordering
- Check model-view alignment
- Check security completeness
- Fix issues

### Bước 5: Tests (@tester)
- Đọc qa-spec + implemented code
- Tạo: tests/*.py

### Bước 6: Commit (@committer)
- Review + stage + conventional commits

## Thứ tự: Backend → Frontend → Review → Tests → Commit

## Verify
```bash
python3 -c "import py_compile; py_compile.compile('<module>/models/<model>.py', doraise=True)"
./odoo-bin -d testdb -i <module> --test-enable --stop-after-init
```
