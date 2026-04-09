---
name: Odoo JavaScript & Owl Framework
description: Hướng dẫn JavaScript development trong Odoo sử dụng Owl framework, widgets, và frontend customization
---

# Odoo JavaScript & Owl Framework Skill

## 📋 Mục Lục

1. [Owl Framework Basics](#owl-framework-basics)
2. [Components](#components)
3. [Custom Widgets](#custom-widgets)
4. [RPC Calls](#rpc-calls)
5. [Actions & Services](#actions--services)

---

## Owl Framework Basics

### Component Structure

```javascript
/** @odoo-module **/

import { Component, useState } from "@odoo/owl";

export class MyComponent extends Component {
    setup() {
        this.state = useState({
            count: 0,
        });
    }
    
    increment() {
        this.state.count++;
    }
}

MyComponent.template = "my_module.MyComponent";
```

```xml
<templates xml:space="preserve">
    <t t-name="my_module.MyComponent">
        <div class="my-component">
            <p>Count: <t t-esc="state.count"/></p>
            <button t-on-click="increment">Increment</button>
        </div>
    </t>
</templates>
```

---

## Components

### Form Widget Component

```javascript
/** @odoo-module **/

import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";

export class ColorPickerWidget extends Component {
    setup() {
        this.state = useState({
            color: this.props.value || '#000000',
        });
    }
    
    onColorChange(ev) {
        this.state.color = ev.target.value;
        this.props.update(this.state.color);
    }
}

ColorPickerWidget.template = "my_module.ColorPickerWidget";
ColorPickerWidget.supportedTypes = ["char"];

registry.category("fields").add("color_picker", ColorPickerWidget);
```

---

## Custom Widgets

### Kanban Widget

```javascript
/** @odoo-module **/

import { KanbanRecord } from "@web/views/kanban/kanban_record";
import { registry } from "@web/core/registry";

export class CustomKanbanRecord extends KanbanRecord {
    setup() {
        super.setup();
        this.state = useState({
            showDetails: false,
        });
    }
    
    toggleDetails() {
        this.state.showDetails = !this.state.showDetails;
    }
}

CustomKanbanRecord.template = "my_module.CustomKanbanRecord";

registry.category("views").add("custom_kanban", {
    ...registry.category("views").get("kanban"),
    Record: CustomKanbanRecord,
});
```

---

## RPC Calls

### Call Model Methods

```javascript
import { useService } from "@web/core/utils/hooks";

export class MyComponent extends Component {
    setup() {
        this.orm = useService("orm");
        this.rpc = useService("rpc");
    }
    
    async loadData() {
        // ORM service
        const records = await this.orm.searchRead(
            "res.partner",
            [["is_company", "=", true]],
            ["name", "email"],
            { limit: 10 }
        );
        
        // Direct RPC
        const result = await this.rpc("/my/custom/route", {
            param1: "value1",
        });
    }
}
```

---

## Actions & Services

### Custom Action

```javascript
/** @odoo-module **/

import { registry } from "@web/core/registry";

function myCustomAction(env, action) {
    // Custom action logic
    env.services.notification.add("Action executed!", {
        type: "success",
    });
}

registry.category("actions").add("my_custom_action", myCustomAction);
```

---

## 📚 Tài Liệu Tham Khảo

- [Owl Framework](https://github.com/odoo/owl)
- [Odoo JavaScript](https://www.odoo.com/documentation/19.0/developer/reference/frontend/javascript_reference.html)
