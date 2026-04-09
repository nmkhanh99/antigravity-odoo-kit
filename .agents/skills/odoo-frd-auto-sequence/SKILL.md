---
name: odoo-frd-auto-sequence
description: Hướng dẫn đặc tả Auto-sequence trong FRD - cách mô tả trường tự động sinh mã. Use when the user asks to specify auto-sequence fields, document sequence patterns, or write FRD sequence specifications.
---

# FRD Auto-Sequence Specification

## Goal
Giúp agent viết đặc tả cho các trường tự động sinh mã (Auto-sequence) trong tài liệu FRD Odoo 19.

## When to use this skill
- "đặc tả sequence", "auto sequence spec"
- "mã tự động", "auto numbering"
- "FRD sequence", "document numbering"

## Instructions

### 1. Nguyên tắc Mô tả
Mỗi trường auto-sequence trong FRD cần:
- **Format Pattern**: `PREFIX/YYYY/NNNNN` (ví dụ: `PO/2026/00001`)
- **Prefix**: Mã module/document type
- **Year**: Dynamic `%(year)s` hoặc `%(y)s`
- **Padding**: Số chữ số (5 = 00001)
- **Reset**: Hàng năm, hàng tháng, hoặc không reset

### 2. Bảng Đặc tả
| Field | Format | Prefix | Padding | Reset | Example |
|-------|--------|--------|---------|-------|---------|
| Order Number | `{prefix}/{year}/{seq}` | `SO` | 5 | Yearly | `SO/2026/00001` |
| Invoice Number | `{prefix}/{year}{month}/{seq}` | `INV` | 4 | Monthly | `INV/202601/0001` |

### 3. Implementation Guide
```xml
<record id="seq_order" model="ir.sequence">
    <field name="name">Sale Order</field>
    <field name="code">sale.order</field>
    <field name="prefix">SO/%(year)s/</field>
    <field name="padding">5</field>
    <field name="use_date_range" eval="True"/>
</record>
```

## Constraints
- Format PHẢI rõ ràng, có ví dụ cụ thể.
- Chỉ rõ quy tắc reset (yearly/monthly/never).
- Company-specific sequences cần ghi rõ.

## Best practices
- Dùng prefix ngắn gọn (2-3 ký tự).
- Padding >= 4 để tránh overflow.
- `use_date_range=True` cho yearly reset.
