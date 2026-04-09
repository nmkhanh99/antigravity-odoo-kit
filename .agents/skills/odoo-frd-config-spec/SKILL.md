---
name: odoo-frd-config-spec
description: Đặc tả Danh mục & Cấu hình Tham số trong FRD Odoo 19. Use when the user asks to specify catalogs, configuration parameters, or system settings in Odoo FRD documents.
---

# FRD Catalog & Configuration Spec

## Goal
Giúp agent xác định và đặc tả các danh mục hệ thống và tham số cấu hình trong FRD Odoo 19.

## When to use this skill
- "danh mục hệ thống", "catalog spec"
- "tham số cấu hình", "config parameters"
- "system settings", "FRD section 7"

## Instructions

### 1. Danh mục Hệ thống (§7.1)
Các master data models cần thiết lập ban đầu:

| Danh mục (Catalog) | Model | Loại (Type) | Quản lý (Managed by) |
|---------------------|-------|-------------|----------------------|
| Loại sản phẩm (Product Type) | `product.category` | Odoo standard | Admin |
| Khu vực kho (Warehouse Zone) | `custom.zone` | Custom | Manager |
| Trạng thái đơn hàng (Order Status) | Selection field | In model | System |

### 2. Tham số Cấu hình (§7.2)
| Tham số (Parameter) | Key | Type | Default | Mô tả |
|---------------------|-----|------|---------|-------|
| Giới hạn tín dụng (Credit Limit) | `my.credit_limit` | Float | 50000.0 | Max credit per customer |
| Auto-confirm | `my.auto_confirm` | Boolean | False | Tự động xác nhận đơn |

```python
# Implementation
limit = float(self.env['ir.config_parameter'].sudo().get_param(
    'my.credit_limit', default='50000.0'))
```

### 3. Quy trình Xác định
1. Trích xuất entities từ BRD → phân loại Odoo standard vs custom
2. Xác định selection fields vs master data models
3. Liệt kê system parameters cần thiết
4. Ghi rõ default values và validation rules

## Constraints
- Phân biệt rõ: Odoo standard catalog vs Custom catalog.
- Mỗi parameter PHẢI có default value.
- Config parameters dùng `ir.config_parameter`, KHÔNG hardcode.

## Best practices
- Ưu tiên dùng Selection fields cho danh mục nhỏ (< 10 items).
- Dùng dedicated model cho danh mục lớn hoặc cần thêm fields.
- Document migration plan cho initial data loading.
