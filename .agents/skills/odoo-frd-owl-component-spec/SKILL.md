---
name: odoo-frd-owl-component-spec
description: Đặc tả thành phần OWL Component trong FRD - cấu trúc, dữ liệu và tương tác. Use when the user asks to specify OWL components, document custom widgets, or write FRD for frontend features in Odoo 19.
---

# FRD OWL Component Specification

## Goal
Giúp agent viết đặc tả OWL Component trong FRD, đảm bảo dev có đủ thông tin về cấu trúc, dữ liệu và tương tác.

## When to use this skill
- "đặc tả OWL", "OWL component spec"
- "custom widget spec", "frontend spec"
- "FRD client action"

## Instructions

### 1. Khi nào cần Custom OWL
- Giao diện phức tạp vượt khả năng views chuẩn
- Dashboard/analytics custom
- Interactive widgets (drag-drop, real-time)
- Matrix/grid views

### 2. Template Đặc tả
```markdown
#### Component: [Tên Component]
- **Type**: Client Action / Custom Widget / Form Widget
- **Trigger**: Menu item / Button / Field widget
- **Layout**: [Mô tả bố cục]

**Dữ liệu đầu vào (Props/Context)**:
| Prop | Type | Required | Description |
|------|------|----------|-------------|
| recordId | Number | ✅ | ID of parent record |
| mode | String | ❌ | 'edit' or 'readonly' |

**State Management**:
| State | Type | Default | Description |
|-------|------|---------|-------------|
| records | Array | [] | Fetched data |
| loading | Boolean | true | Loading indicator |

**User Interactions**:
| Action | Trigger | Effect |
|--------|---------|--------|
| Confirm | Click button | Call ORM method, refresh |
| Filter | Input change | Re-fetch filtered data |

**API Calls**:
| Method | Model | Purpose |
|--------|-------|---------|
| search_read | my.model | Load initial data |
| action_confirm | my.model | Confirm selected records |
```

## Constraints
- Mỗi component PHẢI có Props, State, Interactions tables.
- Xác định rõ API calls (model + method).
- Mô tả error handling cho mỗi interaction.

## Best practices
- Wireframe/mockup nếu UI phức tạp.
- Liệt kê rõ OWL services cần dùng (orm, notification, action).
- Đặc tả responsive behavior nếu cần.
