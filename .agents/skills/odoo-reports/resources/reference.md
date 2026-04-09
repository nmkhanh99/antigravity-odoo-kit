---
name: Odoo Reports
description: Hướng dẫn toàn diện về Reports trong Odoo - QWeb reports, PDF generation, Excel exports, và custom report actions
---

# Odoo Reports Skill

## 📋 Mục Lục

1. [Tổng Quan](#tổng-quan)
2. [QWeb Reports](#qweb-reports)
3. [Report Actions](#report-actions)
4. [PDF Reports](#pdf-reports)
5. [Excel Reports](#excel-reports)
6. [Custom Report Logic](#custom-report-logic)
7. [Report Printing](#report-printing)
8. [Best Practices](#best-practices)
9. [Ví Dụ Thực Tế](#ví-dụ-thực-tế)

---

## Tổng Quan

### Reports Trong Odoo

Odoo hỗ trợ nhiều loại reports:
- **QWeb PDF Reports**: Reports được render từ QWeb templates thành PDF
- **QWeb HTML Reports**: Reports hiển thị trực tiếp trên browser
- **Excel Reports**: Export data ra Excel files
- **Custom Reports**: Reports với logic phức tạp tùy chỉnh

### Cấu Trúc Report

```
my_module/
├── __manifest__.py
├── models/
│   └── report_model.py      # Custom report models
├── report/
│   ├── report_templates.xml # QWeb templates
│   └── report_actions.xml   # Report actions
└── views/
    └── report_views.xml     # Report views (if needed)
```

---

## QWeb Reports

### 1. Basic QWeb Report Template

```xml
<!-- report/report_templates.xml -->
<odoo>
    <template id="report_invoice_document">
        <t t-call="web.external_layout">
            <t t-foreach="docs" t-as="o">
                <div class="page">
                    <h2>Invoice: <span t-field="o.name"/></h2>
                    
                    <!-- Customer Information -->
                    <div class="row mt-4">
                        <div class="col-6">
                            <strong>Customer:</strong><br/>
                            <span t-field="o.partner_id.name"/><br/>
                            <span t-field="o.partner_id.street"/><br/>
                            <span t-field="o.partner_id.city"/>
                        </div>
                        <div class="col-6">
                            <strong>Invoice Date:</strong> 
                            <span t-field="o.invoice_date"/><br/>
                            <strong>Due Date:</strong> 
                            <span t-field="o.invoice_date_due"/>
                        </div>
                    </div>
                    
                    <!-- Invoice Lines -->
                    <table class="table table-sm mt-4">
                        <thead>
                            <tr>
                                <th>Product</th>
                                <th class="text-right">Quantity</th>
                                <th class="text-right">Unit Price</th>
                                <th class="text-right">Subtotal</th>
                            </tr>
                        </thead>
                        <tbody>
                            <t t-foreach="o.invoice_line_ids" t-as="line">
                                <tr>
                                    <td><span t-field="line.product_id.name"/></td>
                                    <td class="text-right">
                                        <span t-field="line.quantity"/>
                                    </td>
                                    <td class="text-right">
                                        <span t-field="line.price_unit"/>
                                    </td>
                                    <td class="text-right">
                                        <span t-field="line.price_subtotal"/>
                                    </td>
                                </tr>
                            </t>
                        </tbody>
                    </table>
                    
                    <!-- Totals -->
                    <div class="row justify-content-end">
                        <div class="col-4">
                            <table class="table table-sm">
                                <tr>
                                    <td><strong>Subtotal:</strong></td>
                                    <td class="text-right">
                                        <span t-field="o.amount_untaxed"/>
                                    </td>
                                </tr>
                                <tr>
                                    <td><strong>Tax:</strong></td>
                                    <td class="text-right">
                                        <span t-field="o.amount_tax"/>
                                    </td>
                                </tr>
                                <tr class="border-top">
                                    <td><strong>Total:</strong></td>
                                    <td class="text-right">
                                        <strong><span t-field="o.amount_total"/></strong>
                                    </td>
                                </tr>
                            </table>
                        </div>
                    </div>
                </div>
            </t>
        </t>
    </template>
</odoo>
```

### 2. Report với Custom Layout

```xml
<!-- Custom report layout -->
<template id="custom_external_layout">
    <div class="header">
        <div class="row">
            <div class="col-6">
                <img t-att-src="'/logo.png'" style="max-height: 80px;"/>
            </div>
            <div class="col-6 text-right">
                <h3>Company Name</h3>
                <p>Address Line 1<br/>City, Country</p>
            </div>
        </div>
    </div>
    
    <div class="article">
        <t t-raw="0"/>
    </div>
    
    <div class="footer">
        <div class="text-center">
            <p>Page <span class="page"/> of <span class="topage"/></p>
            <p>Thank you for your business!</p>
        </div>
    </div>
</template>

<!-- Use custom layout -->
<template id="report_with_custom_layout">
    <t t-call="my_module.custom_external_layout">
        <t t-foreach="docs" t-as="o">
            <div class="page">
                <!-- Report content here -->
            </div>
        </t>
    </t>
</template>
```

### 3. Report với Conditional Content

```xml
<template id="report_conditional">
    <t t-call="web.external_layout">
        <t t-foreach="docs" t-as="o">
            <div class="page">
                <h2>Order: <span t-field="o.name"/></h2>
                
                <!-- Show only if order is confirmed -->
                <t t-if="o.state == 'sale'">
                    <div class="alert alert-success">
                        This order is confirmed
                    </div>
                </t>
                
                <!-- Show different content based on state -->
                <t t-if="o.state == 'draft'">
                    <p>This is a quotation</p>
                </t>
                <t t-elif="o.state == 'sale'">
                    <p>This is a confirmed order</p>
                </t>
                <t t-else="">
                    <p>This order is cancelled</p>
                </t>
                
                <!-- Loop with conditions -->
                <t t-foreach="o.order_line" t-as="line">
                    <t t-if="line.product_uom_qty > 0">
                        <p><span t-field="line.product_id.name"/></p>
                    </t>
                </t>
            </div>
        </t>
    </t>
</template>
```

---

## Report Actions

### 1. Basic Report Action

```xml
<!-- report/report_actions.xml -->
<odoo>
    <record id="action_report_invoice" model="ir.actions.report">
        <field name="name">Invoice Report</field>
        <field name="model">account.move</field>
        <field name="report_type">qweb-pdf</field>
        <field name="report_name">my_module.report_invoice_document</field>
        <field name="report_file">my_module.report_invoice_document</field>
        <field name="binding_model_id" ref="account.model_account_move"/>
        <field name="binding_type">report</field>
    </record>
</odoo>
```

### 2. Report Action với Paperformat

```xml
<!-- Custom paper format -->
<record id="paperformat_custom" model="report.paperformat">
    <field name="name">Custom A4</field>
    <field name="default" eval="True"/>
    <field name="format">A4</field>
    <field name="orientation">Portrait</field>
    <field name="margin_top">40</field>
    <field name="margin_bottom">23</field>
    <field name="margin_left">7</field>
    <field name="margin_right">7</field>
    <field name="header_line" eval="False"/>
    <field name="header_spacing">35</field>
    <field name="dpi">90</field>
</record>

<!-- Report with custom paperformat -->
<record id="action_report_custom" model="ir.actions.report">
    <field name="name">Custom Report</field>
    <field name="model">sale.order</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">my_module.report_custom</field>
    <field name="paperformat_id" ref="paperformat_custom"/>
</record>
```

### 3. Multiple Report Formats

```xml
<!-- PDF Report -->
<record id="action_report_pdf" model="ir.actions.report">
    <field name="name">Order Report (PDF)</field>
    <field name="model">sale.order</field>
    <field name="report_type">qweb-pdf</field>
    <field name="report_name">my_module.report_order</field>
</record>

<!-- HTML Report -->
<record id="action_report_html" model="ir.actions.report">
    <field name="name">Order Report (HTML)</field>
    <field name="model">sale.order</field>
    <field name="report_type">qweb-html</field>
    <field name="report_name">my_module.report_order</field>
</record>
```

---

## PDF Reports

### 1. Generate PDF Programmatically

```python
# models/sale_order.py
from odoo import models, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_generate_pdf(self):
        """Generate PDF report"""
        self.ensure_one()
        
        # Get report
        report = self.env.ref('my_module.action_report_order')
        
        # Generate PDF
        pdf_content, _ = report._render_qweb_pdf([self.id])
        
        # Create attachment
        attachment = self.env['ir.attachment'].create({
            'name': f'Order_{self.name}.pdf',
            'type': 'binary',
            'datas': base64.b64encode(pdf_content),
            'res_model': self._name,
            'res_id': self.id,
            'mimetype': 'application/pdf',
        })
        
        return {
            'type': 'ir.actions.act_url',
            'url': f'/web/content/{attachment.id}?download=true',
            'target': 'new',
        }
```

### 2. Custom PDF Report với wkhtmltopdf Options

```python
class CustomReport(models.AbstractModel):
    _name = 'report.my_module.report_custom'
    _description = 'Custom Report'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare report data"""
        docs = self.env['sale.order'].browse(docids)
        
        return {
            'doc_ids': docids,
            'doc_model': 'sale.order',
            'docs': docs,
            'data': data,
            'custom_data': self._get_custom_data(docs),
        }
    
    def _get_custom_data(self, orders):
        """Calculate custom data for report"""
        return {
            'total_orders': len(orders),
            'total_amount': sum(orders.mapped('amount_total')),
            'average_amount': sum(orders.mapped('amount_total')) / len(orders) if orders else 0,
        }
```

---

## Excel Reports

### 1. Basic Excel Report

```python
# models/report_excel.py
from odoo import models
import base64
from io import BytesIO

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill
except ImportError:
    pass

class PartnerExcelReport(models.AbstractModel):
    _name = 'report.my_module.partner_excel'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Partner Excel Report'
    
    def generate_xlsx_report(self, workbook, data, partners):
        """Generate Excel report"""
        # Create worksheet
        sheet = workbook.add_worksheet('Partners')
        
        # Define formats
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#4472C4',
            'font_color': 'white',
            'align': 'center',
            'valign': 'vcenter',
            'border': 1,
        })
        
        cell_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'border': 1,
        })
        
        # Write headers
        headers = ['Name', 'Email', 'Phone', 'City', 'Country']
        for col, header in enumerate(headers):
            sheet.write(0, col, header, header_format)
        
        # Write data
        row = 1
        for partner in partners:
            sheet.write(row, 0, partner.name or '', cell_format)
            sheet.write(row, 1, partner.email or '', cell_format)
            sheet.write(row, 2, partner.phone or '', cell_format)
            sheet.write(row, 3, partner.city or '', cell_format)
            sheet.write(row, 4, partner.country_id.name or '', cell_format)
            row += 1
        
        # Set column widths
        sheet.set_column('A:A', 30)
        sheet.set_column('B:B', 30)
        sheet.set_column('C:C', 15)
        sheet.set_column('D:D', 20)
        sheet.set_column('E:E', 20)
```

### 2. Excel Report Action

```xml
<!-- Report action for Excel -->
<record id="action_partner_excel_report" model="ir.actions.report">
    <field name="name">Partner Excel Report</field>
    <field name="model">res.partner</field>
    <field name="report_type">xlsx</field>
    <field name="report_name">my_module.partner_excel</field>
    <field name="report_file">my_module.partner_excel</field>
    <field name="binding_model_id" ref="base.model_res_partner"/>
    <field name="binding_type">report</field>
</record>
```

### 3. Advanced Excel Report với Charts

```python
class SalesExcelReport(models.AbstractModel):
    _name = 'report.my_module.sales_excel'
    _inherit = 'report.report_xlsx.abstract'
    
    def generate_xlsx_report(self, workbook, data, orders):
        """Generate sales report with charts"""
        sheet = workbook.add_worksheet('Sales Report')
        
        # Formats
        bold = workbook.add_format({'bold': True})
        money = workbook.add_format({'num_format': '$#,##0.00'})
        
        # Headers
        sheet.write('A1', 'Order', bold)
        sheet.write('B1', 'Customer', bold)
        sheet.write('C1', 'Date', bold)
        sheet.write('D1', 'Amount', bold)
        
        # Data
        row = 1
        for order in orders:
            sheet.write(row, 0, order.name)
            sheet.write(row, 1, order.partner_id.name)
            sheet.write(row, 2, str(order.date_order))
            sheet.write(row, 3, order.amount_total, money)
            row += 1
        
        # Add chart
        chart = workbook.add_chart({'type': 'column'})
        chart.add_series({
            'name': 'Sales Amount',
            'categories': f'=Sales Report!$A$2:$A${row}',
            'values': f'=Sales Report!$D$2:$D${row}',
        })
        chart.set_title({'name': 'Sales by Order'})
        chart.set_x_axis({'name': 'Order'})
        chart.set_y_axis({'name': 'Amount'})
        
        sheet.insert_chart('F2', chart)
```

---

## Custom Report Logic

### 1. Report Model với Custom Data

```python
class CustomReportModel(models.AbstractModel):
    _name = 'report.my_module.custom_report'
    _description = 'Custom Report Model'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare custom report data"""
        # Get base documents
        orders = self.env['sale.order'].browse(docids)
        
        # Calculate statistics
        stats = self._calculate_statistics(orders)
        
        # Get related data
        products = self._get_top_products(orders)
        
        return {
            'doc_ids': docids,
            'doc_model': 'sale.order',
            'docs': orders,
            'statistics': stats,
            'top_products': products,
            'report_date': fields.Date.today(),
        }
    
    def _calculate_statistics(self, orders):
        """Calculate report statistics"""
        return {
            'total_orders': len(orders),
            'total_amount': sum(orders.mapped('amount_total')),
            'average_amount': sum(orders.mapped('amount_total')) / len(orders) if orders else 0,
            'total_qty': sum(orders.mapped('order_line.product_uom_qty')),
        }
    
    def _get_top_products(self, orders):
        """Get top selling products"""
        product_data = {}
        
        for line in orders.mapped('order_line'):
            product = line.product_id
            if product.id not in product_data:
                product_data[product.id] = {
                    'product': product,
                    'qty': 0,
                    'amount': 0,
                }
            product_data[product.id]['qty'] += line.product_uom_qty
            product_data[product.id]['amount'] += line.price_subtotal
        
        # Sort by amount
        top_products = sorted(
            product_data.values(),
            key=lambda x: x['amount'],
            reverse=True
        )[:10]
        
        return top_products
```

### 2. Report Template sử dụng Custom Data

```xml
<template id="report_custom_data">
    <t t-call="web.external_layout">
        <div class="page">
            <h2>Sales Report</h2>
            <p>Report Date: <span t-esc="report_date"/></p>
            
            <!-- Statistics -->
            <div class="row mt-4">
                <div class="col-3">
                    <div class="card">
                        <div class="card-body text-center">
                            <h4><t t-esc="statistics['total_orders']"/></h4>
                            <p>Total Orders</p>
                        </div>
                    </div>
                </div>
                <div class="col-3">
                    <div class="card">
                        <div class="card-body text-center">
                            <h4><t t-esc="statistics['total_amount']" 
                                   t-options="{'widget': 'monetary'}"/></h4>
                            <p>Total Amount</p>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Top Products -->
            <h3 class="mt-4">Top 10 Products</h3>
            <table class="table">
                <thead>
                    <tr>
                        <th>Product</th>
                        <th class="text-right">Quantity</th>
                        <th class="text-right">Amount</th>
                    </tr>
                </thead>
                <tbody>
                    <t t-foreach="top_products" t-as="item">
                        <tr>
                            <td><t t-esc="item['product'].name"/></td>
                            <td class="text-right"><t t-esc="item['qty']"/></td>
                            <td class="text-right">
                                <t t-esc="item['amount']" 
                                   t-options="{'widget': 'monetary'}"/>
                            </td>
                        </tr>
                    </t>
                </tbody>
            </table>
        </div>
    </t>
</template>
```

---

## Report Printing

### 1. Print Report từ Button

```python
class SaleOrder(models.Model):
    _inherit = 'sale.order'
    
    def action_print_report(self):
        """Print report"""
        return self.env.ref('my_module.action_report_order').report_action(self)
```

```xml
<!-- Button in form view -->
<button name="action_print_report" 
        string="Print Report" 
        type="object" 
        class="btn-primary"/>
```

### 2. Email Report as Attachment

```python
def action_send_report_email(self):
    """Send report via email"""
    self.ensure_one()
    
    # Generate PDF
    report = self.env.ref('my_module.action_report_order')
    pdf_content, _ = report._render_qweb_pdf([self.id])
    
    # Create attachment
    attachment = self.env['ir.attachment'].create({
        'name': f'Order_{self.name}.pdf',
        'type': 'binary',
        'datas': base64.b64encode(pdf_content),
        'mimetype': 'application/pdf',
    })
    
    # Send email
    template = self.env.ref('my_module.email_template_order')
    template.send_mail(
        self.id,
        force_send=True,
        email_values={'attachment_ids': [(6, 0, [attachment.id])]}
    )
    
    return {
        'type': 'ir.actions.client',
        'tag': 'display_notification',
        'params': {
            'title': 'Email Sent',
            'message': 'Report sent successfully',
            'type': 'success',
        }
    }
```

---

## Best Practices

### 1. Performance Optimization

```python
class OptimizedReport(models.AbstractModel):
    _name = 'report.my_module.optimized'
    
    @api.model
    def _get_report_values(self, docids, data=None):
        """Optimized report data preparation"""
        # Use read() instead of browse for large datasets
        orders = self.env['sale.order'].browse(docids)
        
        # Prefetch related fields
        orders.mapped('partner_id.name')
        orders.mapped('order_line.product_id.name')
        
        # Use SQL for complex calculations
        self.env.cr.execute("""
            SELECT 
                product_id,
                SUM(product_uom_qty) as total_qty,
                SUM(price_subtotal) as total_amount
            FROM sale_order_line
            WHERE order_id IN %s
            GROUP BY product_id
            ORDER BY total_amount DESC
            LIMIT 10
        """, (tuple(docids),))
        
        top_products = self.env.cr.dictfetchall()
        
        return {
            'docs': orders,
            'top_products': top_products,
        }
```

### 2. Error Handling

```python
def _get_report_values(self, docids, data=None):
    """Report with error handling"""
    try:
        docs = self.env['sale.order'].browse(docids)
        
        # Validate data
        if not docs:
            raise UserError('No documents to print')
        
        # Check permissions
        docs.check_access_rights('read')
        docs.check_access_rule('read')
        
        return {
            'docs': docs,
            'data': self._prepare_data(docs),
        }
        
    except Exception as e:
        _logger.error(f'Report generation failed: {str(e)}')
        raise UserError(f'Failed to generate report: {str(e)}')
```

---

## Ví Dụ Thực Tế

### 1. Invoice Report với Payment Details

```xml
<template id="report_invoice_with_payments">
    <t t-call="web.external_layout">
        <t t-foreach="docs" t-as="o">
            <div class="page">
                <h2>Invoice: <span t-field="o.name"/></h2>
                
                <!-- Invoice details -->
                <!-- ... -->
                
                <!-- Payment History -->
                <t t-if="o.payment_state == 'paid'">
                    <h3 class="mt-4">Payment History</h3>
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Date</th>
                                <th>Payment Method</th>
                                <th class="text-right">Amount</th>
                            </tr>
                        </thead>
                        <tbody>
                            <t t-foreach="o._get_reconciled_payments()" t-as="payment">
                                <tr>
                                    <td><span t-field="payment.date"/></td>
                                    <td><span t-field="payment.journal_id.name"/></td>
                                    <td class="text-right">
                                        <span t-field="payment.amount"/>
                                    </td>
                                </tr>
                            </t>
                        </tbody>
                    </table>
                </t>
            </div>
        </t>
    </t>
</template>
```

### 2. Delivery Order Report với Barcode

```xml
<template id="report_delivery_with_barcode">
    <t t-call="web.external_layout">
        <t t-foreach="docs" t-as="o">
            <div class="page">
                <h2>Delivery Order: <span t-field="o.name"/></h2>
                
                <!-- Barcode -->
                <div class="text-center mt-4">
                    <img t-att-src="'/report/barcode/?type=Code128&amp;value=%s&amp;width=600&amp;height=100' % o.name"/>
                    <p><span t-field="o.name"/></p>
                </div>
                
                <!-- Products -->
                <table class="table mt-4">
                    <thead>
                        <tr>
                            <th>Product</th>
                            <th>Barcode</th>
                            <th class="text-right">Quantity</th>
                        </tr>
                    </thead>
                    <tbody>
                        <t t-foreach="o.move_ids_without_package" t-as="move">
                            <tr>
                                <td><span t-field="move.product_id.name"/></td>
                                <td>
                                    <img t-if="move.product_id.barcode"
                                         t-att-src="'/report/barcode/?type=Code128&amp;value=%s&amp;width=300&amp;height=50' % move.product_id.barcode"/>
                                </td>
                                <td class="text-right">
                                    <span t-field="move.product_uom_qty"/>
                                </td>
                            </tr>
                        </t>
                    </tbody>
                </table>
            </div>
        </t>
    </t>
</template>
```

---

## 🎯 Checklist

Khi tạo Reports, đảm bảo:

- [ ] Template ID unique và có ý nghĩa
- [ ] Sử dụng `t-call="web.external_layout"` cho PDF reports
- [ ] Report action được khai báo đúng
- [ ] Paperformat phù hợp (A4, Letter, etc.)
- [ ] Styling consistent và professional
- [ ] Performance optimization (prefetch, SQL queries)
- [ ] Error handling
- [ ] Access rights checking
- [ ] Responsive design cho HTML reports
- [ ] Test với nhiều records (1, 10, 100+)

---

## 📚 Tài Liệu Tham Khảo

- [Odoo QWeb Reports](https://www.odoo.com/documentation/19.0/developer/reference/backend/reports.html)
- [QWeb Templates](https://www.odoo.com/documentation/19.0/developer/reference/frontend/qweb.html)
- [Report Actions](https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html#report-actions)
