---
description: Quy trình debug hệ thống Odoo 19 — reproduce, isolate, root cause, fix, verify. Áp dụng cho bugs, errors, performance issues.
---

# Workflow: Debug

Quy trình debug hệ thống Odoo 19.

## Yêu cầu
- Mô tả bug / error message
- Module name / affected area

// turbo-all

## Các bước

### Bước 1: Thu thập thông tin
- Đọc error message / traceback đầy đủ
- Xác định module, model, method liên quan

### Bước 2: Reproduce
- Reproduce trong dev environment
- Ghi lại exact steps

### Bước 3: Isolate
- Dùng skill `odoo-debugging`
- Check: Data issue? Code logic? Security? View? Config? Performance?

### Bước 4: Root Cause Analysis
Phân loại: Data | Logic | Security | View | Config | Performance | Core

### Bước 5: Fix & Verify
- Implement fix nhỏ nhất
- Remove debug logging
- Test với user role (not admin)

### Bước 6: Document
- Root cause + fix applied
- Cân nhắc regression test

## Common Errors
| Error | Cause | Check |
|-------|-------|-------|
| AccessError | Missing ACL | security/ folder |
| ValidationError | Constraint | @api.constrains |
| KeyError | Missing field | default values |
| MissingError | Deleted record | cascade/restrict |
| RecursionError | Circular compute | @api.depends chain |
