# Odoo 19 OWL First Rule

## Activation
- Always On (đặc biệt khi viết source code hoặc tài liệu kỹ thuật FRD, PRD liên quan đến Giao diện / Frontend / Portal).

## Rules
- **KHÔNG** sử dụng cách viết Javascript legacy của Odoo 14-15 (Widgets, `core.action_registry`, Backbone JS).
- **MỌI** component UI, Custom View, Field Widget mới đều phải được thiết kế và triển khai bằng **OWL 2 (Odoo Web Library)**.
- Khi đặc tả FRD:
  - Phải chỉ định rõ Component mở rộng từ hook nào của OWL (`@odoo/owl`).
  - Giao tiếp phải dùng `useState`, `props`, và `env.services`.
  - Nếu sửa đổi View hiện tại, ưu tiên dùng `patch` thay vì đè template.

## Chế tài
- Nếu vi phạm (tạo ra code JS legacy), Agent buộc phải tự huỷ bỏ thay đổi và viết lại bằng OWL.
