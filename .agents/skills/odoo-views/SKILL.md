---
name: odoo-views
description: Hướng dẫn tạo Views XML trong Odoo 19 - Form, List, Kanban, Search, Calendar, Graph, Pivot, view inheritance và widgets. Use when the user asks to create view, design form, build list/kanban, add search filters, or customize Odoo 19 UI.
---

# Odoo 19 Views

## Goal
Giúp agent tạo và tùy chỉnh các loại views trong Odoo 19, bao gồm form, list, kanban, search views, widgets, actions, menus và view inheritance.

## When to use this skill
- "tạo view", "create view", "design form"
- "form view", "list view", "kanban view", "search view"
- "thêm filter", "add widget", "statusbar"
- "view inheritance", "extend view", "xpath"
- "menu", "action", "window action"

## Instructions

### 1. Form View Structure (3-layer)
```xml
<form string="My Model">
    <header>
        <button name="action_confirm" string="Confirm"
                type="object" class="btn-primary" states="draft"/>
        <field name="state" widget="statusbar"
               statusbar_visible="draft,confirmed,done"/>
    </header>
    <sheet>
        <div class="oe_title"><h1><field name="name"/></h1></div>
        <group>
            <group><field name="partner_id"/></group>
            <group><field name="amount"/></group>
        </group>
        <notebook>
            <page string="Lines"><field name="line_ids"/></page>
        </notebook>
    </sheet>
    <chatter/>  <!-- Odoo 19 shorthand -->
</form>
```

### 2. List View (Odoo 19: dùng `<list>`, KHÔNG dùng `<tree>`)
```xml
<list decoration-success="state == 'done'"
      decoration-danger="state == 'cancelled'">
    <field name="name"/>
    <field name="amount_total" sum="Total"/>
    <field name="state" widget="badge"/>
</list>
```

### 3. Dynamic Modifiers (Odoo 19 — KHÔNG dùng attrs dict)
```xml
<!-- ✅ Odoo 19: Direct modifier expressions -->
<field name="reason" required="state == 'cancelled'"/>
<field name="amount" readonly="state in ('done', 'cancel')"/>
<page string="Tab" invisible="state == 'draft'"/>

<!-- ❌ DEPRECATED: attrs dict -->
<!-- <field name="x" attrs="{'invisible': [('state','=','draft')]}"/> -->
```

### 4. Search View
```xml
<search>
    <field name="name" filter_domain="['|',('name','ilike',self),('code','ilike',self)]"/>
    <filter string="Draft" name="draft" domain="[('state','=','draft')]"/>
    <group expand="0" string="Group By">
        <filter string="Partner" name="group_partner" context="{'group_by':'partner_id'}"/>
    </group>
</search>
```

### 5. View Inheritance
```xml
<record id="view_partner_form_inherit" model="ir.ui.view">
    <field name="inherit_id" ref="base.view_partner_form"/>
    <field name="arch" type="xml">
        <field name="email" position="after">
            <field name="custom_field"/>
        </field>
    </field>
</record>
```

### 6. Common Widgets
`many2many_tags`, `statusbar`, `badge`, `priority`, `boolean_toggle`, `monetary`, `percentage`, `image`, `html`, `phone`, `email`, `url`, `progressbar`, `handle`

## Constraints
- KHÔNG dùng `<tree>` — luôn dùng `<list>` trong Odoo 19.
- KHÔNG dùng `attrs="{...}"` — dùng direct modifiers (`invisible=`, `readonly=`, `required=`).
- Luôn đặt `name` attribute cho `<page>` và `<group>` để hỗ trợ inheritance.

## Best practices
- Dùng `<chatter/>` shorthand thay vì div class="oe_chatter".
- Đặt smart buttons trong `<div class="oe_button_box" name="button_box">`.
- Đọc `resources/reference.md` để xem đầy đủ calendar/gantt/graph/pivot views.
