---
name: odoo-reports
description: Hướng dẫn toàn diện về Reports trong Odoo 19 - QWeb reports, PDF generation, Excel exports, và custom report actions. Use when the user asks to create report, generate PDF, export Excel, or build custom report in Odoo 19.
---

# Odoo 19 Reports

## Goal
Giúp agent tạo PDF reports, Excel exports và custom report actions trong Odoo 19.

## When to use this skill
- "tạo report", "PDF report", "in báo cáo"
- "Excel export", "export data"
- "report action", "QWeb report"

## Instructions

### 1. PDF Report Action
```xml
<record id="action_report_my_model" model="ir.actions.report">
    <field name="name">My Report</field>
    <field name="model">my.model</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">my_module.report_template</field>
    <field name="report_file">my_module.report_template</field>
    <field name="binding_model_id" ref="model_my_model"/>
    <field name="paperformat_id" ref="base.paperformat_euro"/>
</record>
```

### 2. Report QWeb Template
```xml
<template id="report_template">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="doc">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2><span t-out="doc.name"/></h2>
                    <div class="row mt-4">
                        <div class="col-6">
                            <strong>Customer:</strong>
                            <span t-out="doc.partner_id.name"/>
                        </div>
                        <div class="col-6">
                            <strong>Date:</strong>
                            <span t-out="doc.date" t-options="{'widget': 'date'}"/>
                        </div>
                    </div>
                    <table class="table table-sm mt-4">
                        <thead><tr>
                            <th>Product</th><th>Qty</th><th>Price</th><th>Subtotal</th>
                        </tr></thead>
                        <tbody>
                            <t t-foreach="doc.line_ids" t-as="line" t-key="line.id">
                                <tr>
                                    <td t-out="line.product_id.name"/>
                                    <td t-out="line.quantity"/>
                                    <td t-out="line.price_unit"
                                        t-options="{'widget': 'monetary', 'display_currency': doc.currency_id}"/>
                                    <td t-out="line.price_subtotal"
                                        t-options="{'widget': 'monetary', 'display_currency': doc.currency_id}"/>
                                </tr>
                            </t>
                        </tbody>
                    </table>
                    <div class="text-end mt-3">
                        <strong>Total: <span t-out="doc.amount_total"
                            t-options="{'widget': 'monetary', 'display_currency': doc.currency_id}"/></strong>
                    </div>
                </div>
            </t>
        </t>
    </t>
</template>
```

### 3. Custom Paper Format
```xml
<record id="paperformat_custom" model="report.paperformat">
    <field name="name">Custom A4</field>
    <field name="format">A4</field>
    <field name="orientation">Portrait</field>
    <field name="margin_top">40</field>
    <field name="margin_bottom">20</field>
    <field name="header_spacing">30</field>
</record>
```

### 4. Excel Export (via controller)
```python
import io, xlsxwriter
from odoo import http
from odoo.http import request

class ExcelReport(http.Controller):
    @http.route('/report/excel/<int:record_id>', type='http', auth='user')
    def export_excel(self, record_id):
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output)
        sheet = workbook.add_worksheet('Report')
        record = request.env['my.model'].browse(record_id)
        sheet.write(0, 0, record.name)
        workbook.close()
        output.seek(0)
        return request.make_response(output.read(), headers=[
            ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
            ('Content-Disposition', f'attachment; filename="{record.name}.xlsx"'),
        ])
```

## Constraints
- Report templates PHẢI extend `web.html_container` + `web.external_layout`.
- Dùng `t-options="{'widget': 'monetary'}"` cho currency formatting.
- KHÔNG inline CSS nặng — dùng Bootstrap classes.

## Best practices
- Dùng `web.external_layout` để tự động include company header/footer.
- Dùng `t-options` cho date/monetary formatting.
- Đọc `resources/reference.md` cho advanced layouts, barcode generation.
