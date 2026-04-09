---
name: Odoo Workflows & Automated Actions
description: Hướng dẫn toàn diện về automated workflows, server actions, và scheduled actions trong Odoo
---

# Odoo Workflows & Automated Actions Skill

## 📋 Mục Lục

1. [Tổng Quan](#tổng-quan)
2. [Server Actions](#server-actions)
3. [Automated Actions](#automated-actions)
4. [Scheduled Actions (Cron)](#scheduled-actions-cron)
5. [Email Automation](#email-automation)
6. [Best Practices](#best-practices)

---

## Tổng Quan

### Workflow Components

```
┌─────────────────────────────────┐
│   Trigger (Record Create/Write) │
├─────────────────────────────────┤
│   Automated Action (ir.cron.trigger) │
├─────────────────────────────────┤
│   Server Action (ir.actions.server) │
├─────────────────────────────────┤
│   Execute (Python, Email, etc.)  │
└─────────────────────────────────┘
```

---

## Server Actions

### 1. Python Code Action

```xml
<record id="action_update_product_price" model="ir.actions.server">
    <field name="name">Update Product Price</field>
    <field name="model_id" ref="product.model_product_product"/>
    <field name="binding_model_id" ref="product.model_product_product"/>
    <field name="state">code</field>
    <field name="code">
# Available variables:
# - env: Odoo Environment
# - model: Model of the record
# - record/records: Current record(s)
# - time, datetime, dateutil: Python libraries

for record in records:
    record.list_price = record.list_price * 1.1
    record.message_post(body='Price increased by 10%')
    </field>
</record>
```

### 2. Create Record Action

```xml
<record id="action_create_activity" model="ir.actions.server">
    <field name="name">Create Follow-up Activity</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="state">object_create</field>
    <field name="crud_model_id" ref="mail.model_mail_activity"/>
    <field name="fields_lines" eval="[(0, 0, {
        'col1': 'res_model',
        'value': 'sale.order',
    }), (0, 0, {
        'col1': 'res_id',
        'value': 'record.id',
    }), (0, 0, {
        'col1': 'activity_type_id',
        'value': 'ref(\'mail.mail_activity_data_todo\')',
    }), (0, 0, {
        'col1': 'summary',
        'value': '\'Follow up on order: \' + record.name',
    }), (0, 0, {
        'col1': 'user_id',
        'value': 'record.user_id.id',
    })]"/>
</record>
```

### 3. Update Record Action

```xml
<record id="action_confirm_order" model="ir.actions.server">
    <field name="name">Confirm Order</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="state">object_write</field>
    <field name="fields_lines" eval="[(0, 0, {
        'col1': 'state',
        'value': '\'sale\'',
    }), (0, 0, {
        'col1': 'date_order',
        'value': 'datetime.datetime.now()',
    })]"/>
</record>
```

### 4. Multi-Action

```xml
<record id="action_multi_step" model="ir.actions.server">
    <field name="name">Multi-Step Action</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="state">multi</field>
    <field name="child_ids" eval="[(6, 0, [
        ref('action_confirm_order'),
        ref('action_create_activity'),
        ref('action_send_email'),
    ])]"/>
</record>
```

---

## Automated Actions

### 1. On Create Trigger

```xml
<record id="automated_action_on_create" model="base.automation">
    <field name="name">Send Welcome Email on Partner Create</field>
    <field name="model_id" ref="base.model_res_partner"/>
    <field name="trigger">on_create</field>
    <field name="filter_domain">[('customer_rank', '>', 0)]</field>
    <field name="code">
# Send welcome email
template = env.ref('my_module.email_template_welcome')
template.send_mail(record.id, force_send=True)

# Create activity
env['mail.activity'].create({
    'res_model': 'res.partner',
    'res_id': record.id,
    'activity_type_id': env.ref('mail.mail_activity_data_call').id,
    'summary': 'Welcome call',
    'user_id': record.user_id.id or env.user.id,
})
    </field>
</record>
```

### 2. On Update Trigger

```xml
<record id="automated_action_on_write" model="base.automation">
    <field name="name">Notify on Order Amount Change</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="trigger">on_write</field>
    <field name="filter_pre_domain">[('state', '=', 'sale')]</field>
    <field name="filter_domain">[('amount_total', '>', 10000)]</field>
    <field name="code">
# Notify manager if order amount exceeds threshold
if record.amount_total > 10000:
    record.message_post(
        body=f'Order amount changed to {record.amount_total}',
        subject='High Value Order Alert',
        partner_ids=[record.user_id.partner_id.id],
        message_type='notification',
    )
    </field>
</record>
```

### 3. On Delete Trigger

```xml
<record id="automated_action_on_unlink" model="base.automation">
    <field name="name">Log Product Deletion</field>
    <field name="model_id" ref="product.model_product_product"/>
    <field name="trigger">on_unlink</field>
    <field name="code">
# Log deletion
env['audit.log'].create({
    'model': 'product.product',
    'record_id': record.id,
    'record_name': record.name,
    'action': 'delete',
    'user_id': env.user.id,
})
    </field>
</record>
```

### 4. Time-Based Trigger

```xml
<record id="automated_action_time_based" model="base.automation">
    <field name="name">Remind Overdue Orders</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="trigger">on_time</field>
    <field name="trg_date_id" ref="sale.field_sale_order__commitment_date"/>
    <field name="trg_date_range">-1</field>
    <field name="trg_date_range_type">days</field>
    <field name="filter_domain">[('state', '=', 'sale')]</field>
    <field name="code">
# Send reminder 1 day before commitment date
template = env.ref('my_module.email_template_order_reminder')
template.send_mail(record.id)
    </field>
</record>
```

---

## Scheduled Actions (Cron)

### 1. Basic Cron Job

```xml
<record id="ir_cron_update_stock" model="ir.cron">
    <field name="name">Update Stock Levels</field>
    <field name="model_id" ref="product.model_product_product"/>
    <field name="state">code</field>
    <field name="code">model.update_stock_levels()</field>
    <field name="interval_number">1</field>
    <field name="interval_type">hours</field>
    <field name="numbercall">-1</field>
    <field name="active" eval="True"/>
</record>
```

### 2. Daily Cleanup Cron

```xml
<record id="ir_cron_cleanup_old_records" model="ir.cron">
    <field name="name">Cleanup Old Records</field>
    <field name="model_id" ref="model_my_model"/>
    <field name="state">code</field>
    <field name="code">
# Delete records older than 90 days
from datetime import datetime, timedelta

cutoff_date = datetime.now() - timedelta(days=90)
old_records = env['my.model'].search([
    ('create_date', '&lt;', cutoff_date),
    ('state', '=', 'done'),
])
old_records.unlink()
    </field>
    <field name="interval_number">1</field>
    <field name="interval_type">days</field>
    <field name="nextcall" eval="(DateTime.now() + timedelta(days=1)).strftime('%Y-%m-%d 02:00:00')"/>
    <field name="numbercall">-1</field>
</record>
```

### 3. Weekly Report Cron

```xml
<record id="ir_cron_weekly_report" model="ir.cron">
    <field name="name">Send Weekly Sales Report</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="state">code</field>
    <field name="code">
# Generate and send weekly report
report = env['sale.report'].generate_weekly_report()
template = env.ref('my_module.email_template_weekly_report')

# Send to all sales managers
managers = env['res.users'].search([
    ('groups_id', 'in', env.ref('sales_team.group_sale_manager').id)
])

for manager in managers:
    template.with_context(report_data=report).send_mail(
        manager.partner_id.id,
        force_send=True
    )
    </field>
    <field name="interval_number">1</field>
    <field name="interval_type">weeks</field>
    <field name="nextcall" eval="(DateTime.now() + timedelta(weeks=1)).strftime('%Y-%m-%d 09:00:00')"/>
</record>
```

---

## Email Automation

### 1. Email Template with Automation

```xml
<record id="email_template_order_confirmed" model="mail.template">
    <field name="name">Order Confirmation</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="subject">Order ${object.name} Confirmed</field>
    <field name="email_from">${object.company_id.email}</field>
    <field name="email_to">${object.partner_id.email}</field>
    <field name="body_html"><![CDATA[
<p>Dear ${object.partner_id.name},</p>
<p>Your order <strong>${object.name}</strong> has been confirmed.</p>
<p>Order Details:</p>
<ul>
    <li>Order Date: ${object.date_order}</li>
    <li>Total Amount: ${object.amount_total} ${object.currency_id.name}</li>
</ul>
<p>Thank you for your business!</p>
    ]]></field>
</record>

<record id="automated_action_send_confirmation" model="base.automation">
    <field name="name">Send Order Confirmation Email</field>
    <field name="model_id" ref="sale.model_sale_order"/>
    <field name="trigger">on_write</field>
    <field name="filter_pre_domain">[('state', '=', 'draft')]</field>
    <field name="filter_domain">[('state', '=', 'sale')]</field>
    <field name="code">
template = env.ref('my_module.email_template_order_confirmed')
template.send_mail(record.id, force_send=True)
    </field>
</record>
```

---

## Best Practices

### 1. Error Handling

```python
# In automated action code
try:
    # Your automation logic
    record.action_confirm()
    
except Exception as e:
    # Log error
    _logger.error(f'Automation failed for {record.name}: {e}')
    
    # Notify admin
    env['mail.mail'].create({
        'subject': 'Automation Error',
        'body_html': f'Error in automation: {str(e)}',
        'email_to': 'admin@example.com',
    }).send()
```

### 2. Performance Optimization

```python
# Batch processing in cron
def process_records_batch(self):
    """Process records in batches"""
    batch_size = 100
    records = self.search([('state', '=', 'pending')])
    
    for i in range(0, len(records), batch_size):
        batch = records[i:i + batch_size]
        batch.process()
        
        # Commit after each batch
        self.env.cr.commit()
```

### 3. Idempotency

```python
# Ensure action can run multiple times safely
def automated_action_idempotent(self):
    """Idempotent automated action"""
    # Check if already processed
    if self.processed:
        return
    
    # Process
    self.do_processing()
    
    # Mark as processed
    self.processed = True
```

---

## 🎯 Checklist

- [ ] Server actions defined for common tasks
- [ ] Automated actions for business rules
- [ ] Cron jobs for scheduled tasks
- [ ] Email templates for notifications
- [ ] Error handling implemented
- [ ] Performance optimized
- [ ] Tested thoroughly

---

## 📚 Tài Liệu Tham Khảo

- [Odoo Automation](https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html)
- [Server Actions](https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html#server-actions)
- [Cron Jobs](https://www.odoo.com/documentation/19.0/developer/reference/backend/actions.html#scheduled-actions)
