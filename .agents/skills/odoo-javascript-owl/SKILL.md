---
name: odoo-javascript-owl
description: Hướng dẫn JavaScript development trong Odoo 19 sử dụng Owl framework, custom widgets, và frontend customization. Use when the user asks to write JavaScript, create OWL component, customize widget, or build frontend feature in Odoo 19.
---

# Odoo 19 JavaScript & OWL Framework

## Goal
Giúp agent viết JavaScript frontend cho Odoo 19 sử dụng OWL framework, custom widgets, và client actions.

## When to use this skill
- "viết JavaScript", "OWL component"
- "custom widget", "frontend"
- "client action", "web client"
- "owl", "component", "template"

## Instructions

### 1. OWL Component
```javascript
/** @odoo-module */
import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class MyComponent extends Component {
    static template = "my_module.MyComponent";
    static props = {
        recordId: { type: Number, optional: true },
    };

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = useState({ records: [], loading: true });

        onWillStart(async () => {
            this.state.records = await this.orm.searchRead(
                "my.model", [], ["name", "state"]
            );
            this.state.loading = false;
        });
    }

    async onConfirm(recordId) {
        await this.orm.call("my.model", "action_confirm", [[recordId]]);
        this.notification.add("Confirmed!", { type: "success" });
    }
}
```

### 2. QWeb Template (XML)
```xml
<?xml version="1.0" encoding="UTF-8"?>
<templates xml:space="preserve">
    <t t-name="my_module.MyComponent">
        <div class="o_my_component">
            <t t-if="state.loading"><div class="text-center">Loading...</div></t>
            <t t-else="">
                <t t-foreach="state.records" t-as="record" t-key="record.id">
                    <div class="card mb-2" t-on-click="() => this.onConfirm(record.id)">
                        <span t-out="record.name"/>
                    </div>
                </t>
            </t>
        </div>
    </t>
</templates>
```

### 3. Client Action
```javascript
import { registry } from "@web/core/registry";
const actionRegistry = registry.category("actions");
actionRegistry.add("my_module.my_action", MyComponent);
```

```xml
<record id="action_my_client" model="ir.actions.client">
    <field name="name">My Dashboard</field>
    <field name="tag">my_module.my_action</field>
</record>
```

### 4. Asset Registration (manifest)
```python
'assets': {
    'web.assets_backend': [
        'my_module/static/src/js/**/*',
        'my_module/static/src/xml/**/*',
        'my_module/static/src/scss/**/*',
    ],
}
```

### 5. Available Services
`orm`, `notification`, `action`, `dialog`, `rpc`, `user`, `company`, `router`

## Constraints
- Luôn dùng `/** @odoo-module */` ở đầu file JS.
- Template dùng `t-out` (KHÔNG `t-esc`) cho output trong Odoo 19.
- Static files đặt trong `static/src/js/`, templates trong `static/src/xml/`.

## Best practices
- Dùng `useService()` hook thay vì import services trực tiếp.
- Dùng `useState()` cho reactive state.
- Đọc `resources/reference.md` cho custom fields widgets, form renderer override.
