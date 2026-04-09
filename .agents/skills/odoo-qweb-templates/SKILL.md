---
name: odoo-qweb-templates
description: Hướng dẫn QWeb templating engine trong Odoo 19 - reports, dynamic views, và content rendering. Use when the user asks to create QWeb template, render report, or build dynamic content in Odoo 19.
---

# Odoo 19 QWeb Templates

## Goal
Giúp agent viết QWeb templates cho reports, website pages, và dynamic content rendering.

## When to use this skill
- "QWeb template", "t-if", "t-foreach"
- "report template", "render HTML"
- "website page", "portal template"

## Instructions

### 1. QWeb Syntax
```xml
<!-- Conditions -->
<t t-if="record.state == 'done'"><span>Done</span></t>
<t t-elif="record.state == 'draft'"><span>Draft</span></t>
<t t-else=""><span>Other</span></t>

<!-- Loops -->
<t t-foreach="records" t-as="rec" t-key="rec.id">
    <tr>
        <td t-out="rec.name"/>
        <td t-out="rec.amount"/>
    </tr>
    <!-- Loop variables: rec_index, rec_first, rec_last, rec_odd, rec_even -->
</t>

<!-- Output (Odoo 19: use t-out, NOT t-esc) -->
<span t-out="record.name"/>      <!-- escaped -->
<div t-out="record.html_field"/> <!-- raw HTML -->

<!-- Attributes -->
<div t-att-class="'active' if record.active else 'inactive'"/>
<a t-att-href="'/my/record/' + str(record.id)"/>
<div t-attf-class="card #{record.state}"/>

<!-- Set variables -->
<t t-set="total" t-value="sum(records.mapped('amount'))"/>

<!-- Call sub-templates -->
<t t-call="my_module.sub_template">
    <t t-set="data" t-value="record"/>
</t>
```

### 2. Report Template
```xml
<template id="report_my_document">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="doc">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2 t-out="doc.name"/>
                    <table class="table">
                        <t t-foreach="doc.line_ids" t-as="line" t-key="line.id">
                            <tr>
                                <td t-out="line.product_id.name"/>
                                <td t-out="line.quantity"/>
                            </tr>
                        </t>
                    </table>
                </div>
            </t>
        </t>
    </t>
</template>
```

### 3. Report Action
```xml
<record id="action_report_my" model="ir.actions.report">
    <field name="name">My Report</field>
    <field name="model">my.model</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">my_module.report_my_document</field>
    <field name="binding_model_id" ref="model_my_model"/>
</record>
```

## Constraints
- Dùng `t-out` thay `t-esc` (deprecated trong Odoo 19).
- Report templates PHẢI wrap trong `web.html_container` + `web.external_layout`.
- Luôn dùng `t-key` trong `t-foreach` loops.

## Best practices
- Dùng `t-call` cho reusable sub-templates.
- Dùng `t-attf-class` cho dynamic CSS classes.
- Đọc `resources/reference.md` cho advanced formatting, paper size config.
