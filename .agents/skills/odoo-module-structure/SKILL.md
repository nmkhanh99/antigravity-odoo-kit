---
name: odoo-module-structure
description: Hướng dẫn cấu trúc module Odoo 19 - thư mục, __manifest__.py, __init__.py, naming conventions. Use when the user asks to create module, scaffold module, setup manifest, or organize Odoo 19 module structure.
---

# Odoo 19 Module Structure

## Goal
Giúp agent tạo và tổ chức module Odoo 19 đúng chuẩn, bao gồm cấu trúc thư mục, manifest, init files và naming conventions.

## When to use this skill
- "tạo module", "scaffold module", "create module"
- "cấu trúc module", "module structure"
- "__manifest__.py", "manifest"
- "naming convention"

## Instructions

### 1. Module Directory Structure
```
my_module/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── my_model.py
├── views/
│   ├── my_model_views.xml
│   └── menu_views.xml
├── security/
│   ├── security.xml          # Groups
│   └── ir.model.access.csv   # ACL
├── data/
│   └── data.xml              # Default data
├── demo/
│   └── demo.xml              # Demo data
├── wizards/
│   ├── __init__.py
│   └── my_wizard.py
├── report/
│   ├── my_report.xml
│   └── my_report_template.xml
├── controllers/
│   ├── __init__.py
│   └── main.py
├── static/
│   ├── description/
│   │   └── icon.png          # Module icon (required)
│   └── src/
│       ├── js/
│       ├── xml/              # OWL templates
│       └── scss/
├── i18n/
│   └── vi_VN.po
└── tests/
    ├── __init__.py
    └── test_my_model.py
```

### 2. __manifest__.py
```python
{
    'name': 'My Module',
    'version': '19.0.1.0.0',
    'category': 'Category',
    'summary': 'Short description',
    'description': 'Detailed description',
    'author': 'Company Name',
    'website': 'https://example.com',
    'license': 'LGPL-3',
    'depends': ['base', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/my_model_views.xml',
        'views/menu_views.xml',
    ],
    'demo': ['demo/demo.xml'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'assets': {
        'web.assets_backend': [
            'my_module/static/src/js/**/*',
            'my_module/static/src/xml/**/*',
            'my_module/static/src/scss/**/*',
        ],
    },
}
```

### 3. __init__.py Files
```python
# Root __init__.py
from . import models
from . import wizards
from . import controllers

# models/__init__.py
from . import my_model
```

### 4. Naming Conventions
| Element | Convention | Example |
|---------|-----------|---------|
| Module | `snake_case` | `sale_custom` |
| Model name | `dot.separated` | `sale.order.custom` |
| Python file | `snake_case` | `sale_order.py` |
| XML ID | `snake_case` | `view_sale_order_form` |
| Field | `snake_case` | `partner_id` |

### 5. Data File Loading Order (trong manifest)
1. `security/security.xml` — Groups
2. `security/ir.model.access.csv` — ACL
3. `data/` — Configuration data
4. `views/` — UI views
5. `report/` — Reports

## Constraints
- Module PHẢI có `__manifest__.py` và `static/description/icon.png`.
- Version format: `19.0.X.Y.Z` (Odoo version.module version).
- `depends` PHẢI liệt kê đầy đủ tất cả modules mà code reference đến.

## Best practices
- Luôn khai báo `license` trong manifest.
- Security files PHẢI load trước views trong `data` list.
- Dùng `assets` dict cho static files (Odoo 19 chuẩn).
