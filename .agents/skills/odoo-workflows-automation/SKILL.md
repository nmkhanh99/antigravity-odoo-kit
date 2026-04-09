---
name: odoo-workflows-automation
description: Hướng dẫn toàn diện về automated workflows, server actions, và scheduled actions trong Odoo 19. Use when the user asks to automate workflow, create server action, setup cron job, or build automated process in Odoo 19.
---

# Odoo 19 Workflows & Automation

## Goal
Giúp agent tạo automated workflows, server actions, scheduled actions và business process automation.

## When to use this skill
- "tạo workflow", "automated action"
- "server action", "cron job", "scheduled action"
- "tự động hóa", "automation"
- "state machine", "business process"

## Instructions

### 1. State Machine Pattern
```python
class MyModel(models.Model):
    _name = 'my.model'
    _inherit = ['mail.thread']

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True)

    def action_confirm(self):
        self.filtered(lambda r: r.state == 'draft').write({'state': 'confirmed'})

    def action_done(self):
        self.filtered(lambda r: r.state in ('confirmed', 'in_progress')).write({
            'state': 'done', 'done_date': fields.Datetime.now()
        })

    def action_cancel(self):
        self.filtered(lambda r: r.state != 'done').write({'state': 'cancelled'})

    def action_reset(self):
        self.filtered(lambda r: r.state == 'cancelled').write({'state': 'draft'})
```

### 2. Automated Action (Base Automation)
```xml
<record id="auto_action_notify" model="base.automation">
    <field name="name">Notify on creation</field>
    <field name="model_id" ref="model_my_model"/>
    <field name="trigger">on_create</field>
    <field name="state">code</field>
    <field name="code">
        for rec in records:
            rec.message_post(body="New record created!")
    </field>
</record>
```

Triggers: `on_create`, `on_write`, `on_unlink`, `on_create_or_write`, `on_time`

### 3. Scheduled Action (Cron)
```xml
<record id="cron_auto_close" model="ir.cron">
    <field name="name">Auto Close Expired</field>
    <field name="model_id" ref="model_my_model"/>
    <field name="state">code</field>
    <field name="code">model._cron_auto_close()</field>
    <field name="interval_number">1</field>
    <field name="interval_type">hours</field>
    <field name="numbercall">-1</field>
</record>
```

```python
@api.model
def _cron_auto_close(self):
    expired = self.search([
        ('state', '=', 'confirmed'),
        ('deadline', '<', fields.Date.today()),
    ])
    expired.write({'state': 'cancelled'})
```

### 4. Server Action (for UI buttons)
```xml
<record id="action_mass_confirm" model="ir.actions.server">
    <field name="name">Mass Confirm</field>
    <field name="model_id" ref="model_my_model"/>
    <field name="binding_model_id" ref="model_my_model"/>
    <field name="binding_view_types">list</field>
    <field name="state">code</field>
    <field name="code">records.action_confirm()</field>
</record>
```

## Constraints
- Cron methods PHẢI dùng `@api.model` (no recordset).
- KHÔNG tạo infinite loops (action → trigger → action).
- Automated actions với `on_time` trigger cần field `trg_date_id`.

## Best practices
- Dùng `filtered()` trong state transitions để validate trạng thái hiện tại.
- Dùng `tracking=True` trên `state` field để log changes tự động.
- Đọc `resources/reference.md` cho complex workflow patterns.
