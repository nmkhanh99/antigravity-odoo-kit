---
name: Odoo QWeb Templates
description: Hướng dẫn QWeb templating engine - reports, views, và dynamic content rendering
---

# Odoo QWeb Templates Skill

## 📋 Mục Lục

1. [QWeb Basics](#qweb-basics)
2. [T-Directives](#t-directives)
3. [Report Templates](#report-templates)
4. [Web Templates](#web-templates)

---

## QWeb Basics

### Basic Template

```xml
<template id="my_template">
    <div class="container">
        <h1 t-esc="title"/>
        <p t-esc="description"/>
    </div>
</template>
```

---

## T-Directives

### t-esc (Escape)

```xml
<p t-esc="partner.name"/>
```

### t-raw (No Escape)

```xml
<div t-raw="html_content"/>
```

### t-if / t-elif / t-else

```xml
<div t-if="state == 'draft'">Draft</div>
<div t-elif="state == 'done'">Done</div>
<div t-else="">Other</div>
```

### t-foreach

```xml
<t t-foreach="lines" t-as="line">
    <tr>
        <td t-esc="line.name"/>
        <td t-esc="line.quantity"/>
    </tr>
</t>
```

### t-set

```xml
<t t-set="total" t-value="0"/>
<t t-foreach="lines" t-as="line">
    <t t-set="total" t-value="total + line.amount"/>
</t>
<p>Total: <t t-esc="total"/></p>
```

### t-call

```xml
<t t-call="my_module.header">
    <t t-set="title" t-value="'My Title'"/>
</t>
```

---

## Report Templates

### PDF Report

```xml
<template id="report_invoice">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="o">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2>Invoice <span t-esc="o.name"/></h2>
                    
                    <div class="row">
                        <div class="col-6">
                            <strong>Customer:</strong>
                            <p t-esc="o.partner_id.name"/>
                        </div>
                        <div class="col-6">
                            <strong>Date:</strong>
                            <p t-esc="o.date_invoice"/>
                        </div>
                    </div>
                    
                    <table class="table">
                        <thead>
                            <tr>
                                <th>Product</th>
                                <th>Qty</th>
                                <th>Price</th>
                                <th>Total</th>
                            </tr>
                        </thead>
                        <tbody>
                            <t t-foreach="o.invoice_line_ids" t-as="line">
                                <tr>
                                    <td t-esc="line.product_id.name"/>
                                    <td t-esc="line.quantity"/>
                                    <td t-esc="line.price_unit"/>
                                    <td t-esc="line.price_subtotal"/>
                                </tr>
                            </t>
                        </tbody>
                    </table>
                    
                    <div class="row">
                        <div class="col-6 ml-auto">
                            <table class="table">
                                <tr>
                                    <td>Subtotal:</td>
                                    <td t-esc="o.amount_untaxed"/>
                                </tr>
                                <tr>
                                    <td>Tax:</td>
                                    <td t-esc="o.amount_tax"/>
                                </tr>
                                <tr class="border-top">
                                    <td><strong>Total:</strong></td>
                                    <td><strong t-esc="o.amount_total"/></td>
                                </tr>
                            </table>
                        </div>
                    </div>
                </div>
            </t>
        </t>
    </t>
</template>
```

---

## Web Templates

### Website Page

```xml
<template id="website_page" name="My Page">
    <t t-call="website.layout">
        <div id="wrap">
            <div class="container">
                <h1>Welcome</h1>
                <p>Content here</p>
            </div>
        </div>
    </t>
</template>
```

---

## 📚 Tài Liệu Tham Khảo

- [QWeb Documentation](https://www.odoo.com/documentation/19.0/developer/reference/frontend/qweb.html)
