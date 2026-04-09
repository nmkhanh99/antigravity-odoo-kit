---
name: odoo-frd-ui-view-selection
description: Phân tích & lựa chọn loại giao diện Odoo phù hợp cho FRD. Use when the user asks to choose view type, analyze UI complexity, or decide between standard views vs custom OWL components.
---

# FRD UI View Selection

## Goal
Giúp agent/BA đánh giá mức độ phức tạp giao diện từ requirements để chọn: Standard Odoo Views hay Custom OWL Component.

## When to use this skill
- "chọn loại view", "view selection"
- "standard vs custom", "UI complexity"
- "nên dùng form/list hay OWL"

## Instructions

### 1. Decision Matrix

| Complexity | Signals | Recommendation |
|-----------|---------|----------------|
| **Low** | CRUD đơn giản, danh sách + form | Standard Views (Form, List) |
| **Medium** | Workflow, kanban, filters phức tạp | Standard + Search View |
| **High** | Dashboard, analytics, matrix | Graph/Pivot/Calendar |
| **Very High** | Drag-drop, real-time, custom grid | Custom OWL Component |

### 2. Dấu hiệu Cần Custom OWL
- ❌ Tương tác drag-and-drop
- ❌ Real-time update (WebSocket)
- ❌ Grid/matrix editable
- ❌ Complex charts không có trong Odoo
- ❌ Multi-step wizard với logic phức tạp

### 3. Dấu hiệu Dùng Standard Views
- ✅ CRUD operations
- ✅ Master-detail (form + one2many)
- ✅ Danh sách có filter/group
- ✅ Kanban workflow
- ✅ Report PDF/Excel

### 4. View Type Selection
| Requirement | View Type |
|-------------|-----------|
| Hiển thị/chỉnh sửa 1 record | Form View |
| Danh sách records | List View |
| Visual workflow/cards | Kanban View |
| Tìm kiếm/lọc | Search View |
| Lịch/events | Calendar View |
| Biểu đồ/analytics | Graph View |
| Phân tích pivot | Pivot View |
| Custom interactive | Client Action (OWL) |

### 5. Quy trình Quyết định
1. Liệt kê tất cả UI requirements từ BRD/PRD
2. Phân loại theo Decision Matrix
3. Map sang view types
4. Nếu Very High → tạo OWL Component Spec (dùng skill `odoo-frd-owl-component-spec`)

## Constraints
- Luôn ưu tiên Standard Views trước Custom.
- Custom OWL CHỈ khi standard views không đáp ứng được.
- Document rõ lý do chọn custom.

## Best practices
- Kiểm tra Odoo 19 new features trước khi quyết định custom.
- Combine views (form + embedded list) trước khi tạo OWL.
- Prototype với mockup trước khi implement.
