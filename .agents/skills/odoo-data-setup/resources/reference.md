---
name: Odoo Data Setup
description: Skill này hướng dẫn cách thiết lập dữ liệu cấu hình (Metadata) trong Odoo bao gồm Groups, Rules, Sequences, Menus và Actions, đảm bảo tính bảo mật (noupdate) và hỗ trợ đa ngôn ngữ (i18n).
metadata:
  author: Antigravity
  version: 1.0.0
---

# Quy trình Thiết lập Dữ liệu Cấu hình Odoo

Tài liệu này quy định các tiêu chuẩn khi khai báo dữ liệu tĩnh (Configuration Data) để đảm bảo hệ thống ổn định, dễ bảo trì và hỗ trợ song ngữ.

## 🎯 Nguyên tắc Cốt lõi
1. **Bảo vệ dữ liệu**: Luôn sử dụng `<data noupdate="1">` cho các bản ghi cấu hình quan trọng (Groups, Rules, Sequences, System Parameters) để tránh bị ghi đè khi nâng cấp module.
2. **Song ngữ (i18n)**: Tuyệt đối không hardcode tiếng Việt vào trường `name` trong XML. Sử dụng tiếng Anh làm gốc và cung cấp bản dịch trong `i18n/vi.po`.
3. **Phân tách tệp**: 
   - `security/<module>_security.xml`: Chứa groups và rules.
   - `data/ir_sequence_data.xml`: Chứa sequences.
   - `data/ir_cron_data.xml`: Chứa cron jobs.

---

## 📋 Hướng dẫn chi tiết

### 1. Thiết lập Nhóm quyền (Groups)
Khai báo trong file `security.xml`.

```xml
<record id="group_example_manager" model="res.groups">
    <field name="name">Example Manager</field>
    <field name="category_id" ref="module_category_example"/>
    <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
</record>
```

**Dịch thuật (i18n):** Phải thêm vào `i18n/vi.po` theo định dạng:
```po
#. module: your_module
#: model:res.groups,name:your_module.group_example_manager
msgid "Example Manager"
msgstr "Quản lý ví dụ"
```

### 2. Thiết lập Quy tắc bản ghi (Record Rules)
Đảm bảo tính đa công ty và bảo mật dữ liệu.

```xml
<record id="rule_example_multi_company" model="ir.rule">
    <field name="name">Example Multi-Company</field>
    <field name="model_id" ref="model_example_table"/>
    <field name="domain_force">[('company_id', 'in', company_ids)]</field>
</record>
```

### 3. Thiết lập Chuỗi số (Sequences)
Sử dụng mã code rõ ràng và prefix theo chuẩn nghiệp vụ.

```xml
<record id="seq_example_feature" model="ir.sequence">
    <field name="name">Example sequence</field>
    <field name="code">example.feature.seq</field>
    <field name="prefix">EX/%(year)s/%(month)s/</field>
    <field name="padding">5</field>
</record>
```

---

## 🚨 Sai lầm cần tránh
- **Quên `noupdate="1"`**: Dẫn đến việc các thay đổi thủ công của Admin trên production bị mất khi deploy code mới.
- **Hardcode Tiếng Việt**: Gây khó khăn khi hệ thống mở rộng cho người dùng nước ngoài hoặc khi cần chuẩn hóa dữ liệu.
- **Tham chiếu sai `model_id`**: Luôn dùng `ref="model_<model_name_with_underscores>"` (Ví dụ: `model_stock_picking`).

---

## 🪜 Mẹo kiểm tra
- Sau khi thêm data, dùng lệnh `grep` để kiểm tra xem đã có bản dịch tương ứng trong thư mục `i18n` chưa.
- Kiểm tra file `__manifest__.py` đã khai báo tệp security đứng trước các tệp views và data khác chưa.
