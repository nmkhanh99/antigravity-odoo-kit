# Module Structure Skill - Odoo 19

## 1. Module Anatomy

### 1.1 Complete Module Structure

```
my_module/
├── __init__.py                     # Python package init
├── __manifest__.py                 # Module metadata
│
├── models/                         # Business logic
│   ├── __init__.py
│   ├── my_model.py
│   └── res_partner.py             # Extending existing models
│
├── views/                          # UI definitions
│   ├── my_model_views.xml
│   ├── menu.xml
│   └── templates.xml
│
├── security/                       # Access control
│   ├── ir.model.access.csv
│   └── security.xml
│
├── data/                           # Master data
│   ├── data.xml
│   └── sequence.xml
│
├── demo/                           # Demo/test data
│   └── demo.xml
│
├── wizards/                        # Transient models
│   ├── __init__.py
│   └── my_wizard.py
│
├── controllers/                    # HTTP controllers
│   ├── __init__.py
│   └── main.py
│
├── reports/                        # Report templates
│   ├── report_template.xml
│   └── report_action.xml
│
├── static/                         # Static files
│   ├── description/
│   │   ├── icon.png               # 128x128 module icon
│   │   ├── index.html             # Module description page
│   │   └── banner.png             # Optional banner
│   ├── src/
│   │   ├── js/
│   │   │   └── my_widget.js
│   │   ├── css/
│   │   │   └── my_style.css
│   │   └── xml/
│   │       └── my_template.xml
│   └── lib/                       # External libraries
│
├── tests/                          # Unit tests
│   ├── __init__.py
│   ├── test_my_model.py
│   └── test_wizard.py
│
├── i18n/                           # Translations
│   ├── my_module.pot              # Translation template
│   ├── vi.po                      # Vietnamese
│   └── en.po                      # English
│
└── README.md                       # Documentation
```

---

## 2. __manifest__.py

### 2.1 Complete Manifest Example

```python
# -*- coding: utf-8 -*-
{
    'name': 'My Module',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': 'Short description of the module',
    'description': """
        Long description of the module.
        
        Features:
        * Feature 1
        * Feature 2
        * Feature 3
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'license': 'LGPL-3',
    
    # Dependencies
    'depends': [
        'base',
        'sale',
        'account',
    ],
    
    # Data files (loaded in order)
    'data': [
        # Security
        'security/security.xml',
        'security/ir.model.access.csv',
        
        # Data
        'data/sequence.xml',
        'data/data.xml',
        
        # Views
        'views/menu.xml',
        'views/my_model_views.xml',
        
        # Reports
        'reports/report_template.xml',
        
        # Wizards
        'wizards/my_wizard_views.xml',
    ],
    
    # Demo data
    'demo': [
        'demo/demo.xml',
    ],
    
    # Assets (JS, CSS)
    'assets': {
        'web.assets_backend': [
            'my_module/static/src/js/**/*',
            'my_module/static/src/css/**/*',
        ],
        'web.assets_frontend': [
            'my_module/static/src/js/frontend.js',
        ],
    },
    
    # Additional metadata
    'images': ['static/description/banner.png'],
    'installable': True,
    'application': True,  # True if standalone app
    'auto_install': False,
    'sequence': 10,
    
    # External dependencies
    'external_dependencies': {
        'python': ['requests', 'pandas'],
        'bin': ['wkhtmltopdf'],
    },
    
    # Post-install hook
    'post_init_hook': 'post_init_hook',
    'uninstall_hook': 'uninstall_hook',
}
```

### 2.2 Version Numbering

Format: `{odoo_version}.{major}.{minor}.{patch}`

```python
'version': '19.0.1.0.0'
#          ^^    ^ ^ ^
#          ||    | | +-- Patch (bug fixes)
#          ||    | +---- Minor (new features, backward compatible)
#          ||    +------ Major (breaking changes)
#          |+----------- Odoo version
```

### 2.3 Categories

Common categories:
```python
'category': 'Sales'           # Sales Management
'category': 'Accounting'      # Accounting & Finance
'category': 'Inventory'       # Inventory & MRP
'category': 'Human Resources' # HR
'category': 'Website'         # Website
'category': 'Marketing'       # Marketing
'category': 'Services'        # Services
'category': 'Productivity'    # Productivity
'category': 'Administration'  # Administration
'category': 'Customizations'  # Technical Settings
'category': 'Hidden'          # Hidden modules
```

---

## 3. __init__.py Files

### 3.1 Root __init__.py

```python
# -*- coding: utf-8 -*-

from . import models
from . import wizards
from . import controllers

# Post-install hook
def post_init_hook(cr, registry):
    """
    Called after module installation
    """
    from odoo import api, SUPERUSER_ID
    
    env = api.Environment(cr, SUPERUSER_ID, {})
    # Your initialization code here
    # Example: Create default data
    env['my.model'].create({
        'name': 'Default Record',
    })

# Uninstall hook
def uninstall_hook(cr, registry):
    """
    Called before module uninstallation
    """
    # Cleanup code here
    pass
```

### 3.2 models/__init__.py

```python
# -*- coding: utf-8 -*-

from . import my_model
from . import res_partner
from . import sale_order
```

### 3.3 wizards/__init__.py

```python
# -*- coding: utf-8 -*-

from . import my_wizard
from . import export_wizard
```

---

## 4. Data Loading Order

### 4.1 Recommended Order

```python
'data': [
    # 1. Security (always first)
    'security/security.xml',           # Groups
    'security/ir.model.access.csv',    # ACL
    
    # 2. Master data
    'data/sequence.xml',               # Sequences
    'data/data.xml',                   # Master data
    
    # 3. Views
    'views/menu.xml',                  # Menus
    'views/my_model_views.xml',        # Views
    
    # 4. Reports
    'reports/report_template.xml',
    
    # 5. Wizards
    'wizards/my_wizard_views.xml',
    
    # 6. Other
    'data/email_template.xml',
],
```

### 4.2 noupdate Flag

```xml
<!-- Data that should not be updated on module upgrade -->
<odoo noupdate="1">
    <record id="my_data" model="my.model">
        <field name="name">Production Data</field>
    </record>
</odoo>

<!-- Data that will be updated on module upgrade -->
<odoo noupdate="0">
    <record id="my_view" model="ir.ui.view">
        <field name="name">my.view</field>
    </record>
</odoo>
```

---

## 5. Dependencies

### 5.1 Module Dependencies

```python
'depends': [
    'base',           # Always required
    'web',            # Web interface
    'mail',           # Messaging
    'sale',           # Sales module
    'account',        # Accounting
],
```

### 5.2 Dependency Rules

- **Direct dependencies only**: List only modules you directly use
- **Order matters**: Dependencies loaded sequentially
- **Avoid circular**: Module A depends on B, B cannot depend on A
- **Minimal dependencies**: Keep list as short as possible

### 5.3 External Dependencies

```python
'external_dependencies': {
    'python': [
        'requests',      # pip install requests
        'pandas',        # pip install pandas
        'pillow',        # pip install pillow
    ],
    'bin': [
        'wkhtmltopdf',   # System binary
    ],
}
```

---

## 6. Assets (JS/CSS)

### 6.1 Backend Assets

```python
'assets': {
    'web.assets_backend': [
        # JavaScript
        'my_module/static/src/js/my_widget.js',
        'my_module/static/src/js/**/*',  # All JS files
        
        # CSS
        'my_module/static/src/css/my_style.css',
        
        # XML templates
        'my_module/static/src/xml/my_template.xml',
    ],
}
```

### 6.2 Frontend Assets

```python
'assets': {
    'web.assets_frontend': [
        'my_module/static/src/js/frontend.js',
        'my_module/static/src/css/frontend.css',
    ],
}
```

### 6.3 Asset Bundles

```python
'assets': {
    # Backend (Odoo interface)
    'web.assets_backend': [...],
    
    # Frontend (Website)
    'web.assets_frontend': [...],
    
    # Common (both)
    'web.assets_common': [...],
    
    # QWeb templates
    'web.qweb': [...],
}
```

---

## 7. Module Types

### 7.1 Application Module

```python
{
    'name': 'My Application',
    'application': True,  # Standalone app
    'sequence': 10,       # Order in apps menu
}
```

### 7.2 Extension Module

```python
{
    'name': 'Sales Extension',
    'application': False,  # Not standalone
    'depends': ['sale'],   # Extends sale module
}
```

### 7.3 Auto-install Module

```python
{
    'name': 'Integration Module',
    'auto_install': True,  # Auto-install when dependencies met
    'depends': ['sale', 'account'],
}
```

---

## 8. Module Icon

### 8.1 Icon Requirements

- **Location**: `static/description/icon.png`
- **Size**: 128x128 pixels
- **Format**: PNG
- **Transparent background**: Recommended

### 8.2 Default Icon

If no icon provided, Odoo uses default icon.

---

## 9. Module Description

### 9.1 index.html

File: `static/description/index.html`

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>My Module</title>
</head>
<body>
    <section class="oe_container">
        <div class="oe_row oe_spaced">
            <h2 class="oe_slogan">My Module</h2>
            <h3 class="oe_slogan">Short Description</h3>
        </div>
    </section>
    
    <section class="oe_container oe_dark">
        <div class="oe_row oe_spaced">
            <h2 class="oe_slogan">Features</h2>
            <div class="oe_span6">
                <p class="oe_mt32">
                    <ul>
                        <li>Feature 1</li>
                        <li>Feature 2</li>
                        <li>Feature 3</li>
                    </ul>
                </p>
            </div>
            <div class="oe_span6">
                <img class="oe_picture oe_screenshot" src="screenshot1.png">
            </div>
        </div>
    </section>
</body>
</html>
```

---

## 10. Translations

### 10.1 Generate POT File

```bash
# Generate translation template
python3 odoo-bin -d mydb --i18n-export=my_module.pot -l en_US --modules=my_module
```

### 10.2 Translation Files

File: `i18n/vi.po`

```po
# Translation for my_module in Vietnamese
msgid ""
msgstr ""
"Language: vi\n"

msgid "My Model"
msgstr "Mô hình của tôi"

msgid "Customer"
msgstr "Khách hàng"
```

### 10.3 In Code

```python
from odoo import _

# Translate string
raise ValidationError(_('This is an error message'))

# With variables
raise ValidationError(_('Record %s not found') % name)
```

---

## 11. Module Lifecycle

### 11.1 Installation

```bash
# Install module
odoo-bin -d mydb -i my_module

# Install with dependencies
odoo-bin -d mydb -i my_module,sale,account
```

### 11.2 Upgrade

```bash
# Upgrade module
odoo-bin -d mydb -u my_module

# Upgrade all
odoo-bin -d mydb -u all
```

### 11.3 Uninstall

```bash
# Via UI: Apps > My Module > Uninstall

# Via code
self.env['ir.module.module'].search([
    ('name', '=', 'my_module')
]).button_immediate_uninstall()
```

---

## 12. Best Practices

### DO ✅

```python
# Clear module name
'name': 'Sales Commission'

# Proper versioning
'version': '19.0.1.0.0'

# List all dependencies
'depends': ['base', 'sale']

# Organized data files
'data': [
    'security/security.xml',
    'security/ir.model.access.csv',
    'views/menu.xml',
]

# Proper category
'category': 'Sales'
```

### DON'T ❌

```python
# Vague name
'name': 'Module'  # ❌

# Wrong version format
'version': '1.0'  # ❌ Should be '19.0.1.0.0'

# Missing dependencies
'depends': ['base']  # ❌ Missing 'sale' if you use it

# Wrong data order
'data': [
    'views/menu.xml',  # ❌ Should load security first
    'security/ir.model.access.csv',
]
```

---

## 13. Module Checklist

Before publishing:

- [ ] __manifest__.py complete and correct
- [ ] All dependencies listed
- [ ] Security files (ACL, groups)
- [ ] Views properly structured
- [ ] Icon (128x128 PNG)
- [ ] Description (index.html)
- [ ] README.md
- [ ] Tests written
- [ ] Translations (if applicable)
- [ ] No hardcoded values
- [ ] Code follows Odoo guidelines

---

**Status**: ✅ Complete  
**Last Updated**: 23/02/2026
