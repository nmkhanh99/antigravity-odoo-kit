# Odoo 19 Security Checklist

## Activation
- Always On (review trước mỗi commit/deploy)

## Rules

### ACL (ir.model.access.csv)
- [ ] Mọi model (kể cả TransientModel) có ít nhất 1 dòng ACL
- [ ] SQL view (`_auto = False`) cũng cần ACL (thường read-only: 1,0,0,0)
- [ ] Group hierarchy: Manager inherits from User
- [ ] `model_id:id` format: `model_<_name thay . bằng _>`

### Record Rules
- [ ] Multi-company: `[('company_id','in',company_ids)]` cho models có company_id
- [ ] User-level rules nếu cần data isolation
- [ ] Global rules (`global=True`) cho company isolation

### Groups
- [ ] Dùng `res.groups.privilege` (Odoo 19) KHÔNG `ir.module.category`
- [ ] Privilege → Groups hierarchy rõ ràng
- [ ] Admin user auto-added vào manager group

### Method Security
- [ ] `@api.private` cho internal methods (prevent RPC access)
- [ ] `sudo()` có comment giải thích lý do
- [ ] `check_access('write')` trước operations sensitive

### Portal/Website
- [ ] Portal routes kiểm tra ownership
- [ ] `auth='public'` chỉ cho pages thực sự public
- [ ] CSRF enabled cho mọi form (không disable trừ external API)

### Data Protection
- [ ] Sensitive fields: không expose qua API/views cho unauthorized groups
- [ ] File downloads: kiểm tra quyền trước khi serve
- [ ] Log audit: tracking=True cho fields quan trọng

### Manifest
- [ ] Security files load TRƯỚC views: security.xml → ir.model.access.csv → views
- [ ] License declared
