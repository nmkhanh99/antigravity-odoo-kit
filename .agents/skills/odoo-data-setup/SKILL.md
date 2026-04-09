---
name: odoo-data-setup
description: Hướng dẫn thiết lập dữ liệu cấu hình (Metadata) trong Odoo bao gồm Groups, Rules, Sequences, Menus và Actions. Use when the user asks to setup data, configure groups, sequences, menus, or initialize module data in Odoo 19.
---

# Odoo 19 Data Setup

## Goal
Giúp agent thiết lập dữ liệu cấu hình ban đầu cho module Odoo 19: groups, sequences, menus, actions, và metadata.

## When to use this skill
- "setup data", "cấu hình dữ liệu"
- "tạo menu", "tạo action"
- "sequence setup", "initial data"

## Instructions

### 1. Security Groups & Privileges
```xml
<!-- Odoo 19: dùng res.groups.privilege thay ir.module.category -->
<record id="privilege_my_module" model="res.groups.privilege">
    <field name="name">My Module</field>
</record>

<record id="group_user" model="res.groups">
    <field name="name">User</field>
    <field name="privilege_id" ref="privilege_my_module"/>
    <field name="implied_ids" eval="[(4, ref('base.group_user'))]"/>
</record>

<record id="group_manager" model="res.groups">
    <field name="name">Manager</field>
    <field name="privilege_id" ref="privilege_my_module"/>
    <field name="implied_ids" eval="[(4, ref('group_user'))]"/>
    <field name="users" eval="[(4, ref('base.user_admin'))]"/>
</record>
```

### 2. Sequences
```xml
<odoo noupdate="1">
    <record id="seq_my_model" model="ir.sequence">
        <field name="name">My Model</field>
        <field name="code">my.model</field>
        <field name="prefix">MY/%(year)s/</field>
        <field name="padding">5</field>
        <field name="company_id" eval="False"/>
    </record>
</odoo>
```

### 3. Menus & Window Actions
```xml
<record id="action_my_model" model="ir.actions.act_window">
    <field name="name">My Models</field>
    <field name="res_model">my.model</field>
    <field name="view_mode">list,form,kanban</field>
</record>

<menuitem id="menu_root" name="My Module" sequence="50"/>
<menuitem id="menu_config" name="Configuration"
          parent="menu_root" sequence="90"
          groups="group_manager"/>
<menuitem id="menu_my_model" name="My Models"
          parent="menu_root" action="action_my_model" sequence="10"/>
```

### 4. Default Configuration Data
```xml
<odoo noupdate="1">
    <record id="config_default" model="my.config">
        <field name="name">Default Config</field>
        <field name="active" eval="True"/>
    </record>
</odoo>
```

### 5. ACL (ir.model.access.csv)
```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_user,my.model.user,model_my_model,group_user,1,1,1,0
access_manager,my.model.manager,model_my_model,group_manager,1,1,1,1
```

## Constraints
- Groups & sequences PHẢI trong `noupdate="1"` block.
- Security files load trước views trong manifest `data` list.
- Menu `groups` attribute dùng XML ID (không phải group name).

## Best practices
- Tổ chức: `security/security.xml` (groups) → `security/ir.model.access.csv` (ACL) → `data/data.xml` (sequences, config).
- Dùng `company_id eval="False"` cho sequences dùng chung.
- Menu sequence: 10 (chính), 90 (cấu hình).
