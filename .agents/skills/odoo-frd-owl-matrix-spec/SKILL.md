---
name: odoo-frd-owl-matrix-spec
description: Đặc tả Custom OWL Matrix trong FRD - Ma trận điều phối, Rolling Balance, Phân cấp đa tầng. Use when the user asks to specify matrix views, grid components, or complex OWL layouts in Odoo 19 FRD.
---

# FRD OWL Matrix Specification

## Goal
Giúp agent viết đặc tả cho giao diện phức tạp dạng ma trận: grid views, rolling balance, phân bổ đa tầng.

## When to use this skill
- "ma trận", "matrix spec", "grid view"
- "rolling balance", "phân bổ"
- "complex OWL layout"

## Instructions

### 1. Bốn Trụ cột Đặc tả

#### Trụ 1: Data Structure
| Dimension | Source | Type |
|-----------|--------|------|
| Rows | Products | Many2one → product.product |
| Columns | Work Centers | Many2one → mrp.workcenter |
| Cells | Allocation qty | Float |
| Aggregation | Sum per row/col | Computed |

#### Trụ 2: Layout
```
┌──────────┬──────────┬──────────┬───────┐
│ Product  │ WC-1     │ WC-2     │ Total │
├──────────┼──────────┼──────────┼───────┤
│ Prod A   │ [input]  │ [input]  │ 100   │
│ Prod B   │ [input]  │ [input]  │ 200   │
├──────────┼──────────┼──────────┼───────┤
│ Total    │ 150      │ 150      │ 300   │
└──────────┴──────────┴──────────┴───────┘
```

#### Trụ 3: Interactions
| Action | Trigger | Validation | Effect |
|--------|---------|------------|--------|
| Edit cell | Click/Type | >= 0, <= capacity | Update state |
| Save | Button | All cells valid | Persist to DB |
| Recalculate | On change | Auto | Update totals |

#### Trụ 4: Performance
- Lazy loading cho datasets lớn
- Debounce input changes (300ms)
- Virtual scrolling nếu > 50 rows

## Constraints
- PHẢI specify cả 4 trụ cột.
- Cell validation rules PHẢI rõ ràng.
- Performance spec bắt buộc cho matrix > 100 cells.

## Best practices
- Dùng ASCII art cho layout wireframe.
- Xác định rõ aggregation logic (sum, avg, count).
- Document keyboard navigation nếu cần.
