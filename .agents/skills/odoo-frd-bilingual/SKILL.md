---
name: odoo-frd-bilingual
description: Quy chuẩn song ngữ FRD - đảm bảo tính nhất quán trình bày labels và selection values. Use when the user asks about bilingual FRD format, label conventions, or selection field translations in Odoo FRD documents.
---

# FRD Bilingual Specification

## Goal
Đảm bảo tính nhất quán trong việc trình bày labels và selection values song ngữ (Vietnamese/English) trong tài liệu FRD Odoo 19.

## When to use this skill
- "song ngữ FRD", "bilingual labels"
- "label convention", "selection translation"
- "FRD format", "bilingual format"

## Instructions

### 1. Label Format
```
Vietnamese Label (English Label)
```
Ví dụ:
- `Tên khách hàng (Customer Name)`
- `Trạng thái (Status)`
- `Số lượng (Quantity)`

### 2. Selection Values
```
| Value | Vietnamese | English |
|-------|-----------|---------|
| draft | Nháp | Draft |
| confirmed | Đã xác nhận | Confirmed |
| done | Hoàn thành | Done |
| cancelled | Đã hủy | Cancelled |
```

### 3. Table Headers trong FRD
| Tên trường (Field Name) | Loại (Type) | Bắt buộc (Required) | Mô tả (Description) |
|-------------------------|-------------|---------------------|---------------------|
| Tên (Name) | Char | ✅ | Tên record |
| Khách hàng (Customer) | Many2one | ✅ | Link to res.partner |

### 4. Button & Action Labels
```
[Xác nhận (Confirm)] [Hủy (Cancel)] [In báo cáo (Print Report)]
```

## Constraints
- Vietnamese LUÔN đứng trước, English trong ngoặc đơn.
- Selection values: Vietnamese cho display, English cho code value.
- KHÔNG dùng Vietnamese cho Python code hay XML IDs.

## Best practices
- Giữ format nhất quán xuyên suốt FRD.
- Dùng bảng cho selection values.
- Vietnamese labels phải tự nhiên, không dịch máy.
