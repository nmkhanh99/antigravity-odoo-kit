# Odoo 19 Coding Standards

## Activation
- Always On (cho mọi file Python/XML trong custom modules)

## Rules

### Python Models
- Model class: PascalCase, `_name`: dot.separated, `_description`: bắt buộc
- Field ordering: Char/Text → Integer/Float → Date → Boolean → Selection → Relational → Computed
- Many2one ends `_id`, One2many/Many2many ends `_ids`, Boolean prefix `is_`/`has_`
- Method naming: `_compute_<field>`, `_onchange_<field>`, `_check_<rule>`, `action_<verb>`

### Odoo 19 Mandatory
- `<list>` KHÔNG `<tree>` (deprecated từ Odoo 17)
- Direct modifiers: `invisible="expr"` KHÔNG `attrs={'invisible': [...]}`
- `<chatter/>` KHÔNG `<div class="oe_chatter">`
- `models.Constraint()` KHÔNG `_sql_constraints`
- `search_fetch()` KHÔNG `search_read()` (performance)
- `@api.model_create_multi` cho create() override
- `@api.private` cho internal methods
- `res.groups.privilege` KHÔNG `ir.module.category` cho group categories

### Deprecated (KHÔNG dùng)
- `name_get()` → dùng `_rec_name` hoặc `_compute_display_name`
- `@api.multi` → removed
- `_cr`, `_uid`, `_context` → dùng `self.env.cr`, `self.env.uid`, `self.env.context`
- `_sql_constraints` → dùng `models.Constraint`, `models.UniqueIndex`

### Security
- Mọi model PHẢI có ir.model.access.csv
- Groups load trước ACL trong manifest
- `sudo()` chỉ cho system operations, KHÔNG dùng để bypass security

### Code Style
- Comments tiếng Việt cho business logic
- Strings/Labels tiếng Việt
- Code syntax English
- Version format: `19.0.X.Y.Z`
