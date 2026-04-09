# Skill: Đặc tả Thành phần OWL (OWL Component Specification)

Skill này hướng dẫn cách đặc tả các giao diện tùy chỉnh sử dụng khung làm việc OWL (Odoo Web Library) trong tài liệu FRD, đảm bảo Dev có đủ thông tin về cấu trúc, dữ liệu và tương tác.

## 1. Khi nào sử dụng?
Sử dụng khi tính năng yêu cầu giao diện phức tạp mà các View tiêu chuẩn (Form, List, Pivot) của Odoo không đáp ứng được. VD: Matrix Grid, Dashboard tùy chỉnh, Kế hoạch đồ họa.

## 2. Cấu trúc đặc tả OWL Component quy chuẩn

Một đặc tả OWL cần bao gồm các phần sau:

### 2.1. Thông tin chung (Metadata)
- **Tên Component**: [Tên định danh, VD: `MissingItemsMain`]
- **Loại đăng ký (Registry)**: `actions` (Action Client), `fields` (Field Widget), hoặc `component` (Internal).
- **Template XML**: [Tên template định nghĩa trong XML].

### 2.2. Đặc tả dữ liệu & Trạng thái (Data & State)
Mô tả các nguồn dữ liệu mà Component quản lý:
- **Nguồn dữ liệu**: ORM (Model nào?), API tùy chỉnh, hay tệp tĩnh.
- **Biến trạng thái (State)**: Các thông số thay đổi giao diện (VD: `offset`, `limit`, `selectedIds`).
- **Logic tải dữ liệu (Loading Logic)**: Các bước thực hiện trong `onWillStart` hoặc `onWillUpdateProps`.

### 2.3. Đặc tả Giao diện (UI Structure)
Mô tả cấu trúc phân cấp của giao diện:
- **Phần Header/Control Panel**: Các nút bấm, thanh tìm kiếm, bộ lọc.
- **Phần Nội dung (Main Content)**: Cấu trúc bảng (Table), lưới (Grid), hay cây (Tree).
- **Slots**: Các vùng nội dung có thể thay thế.

### 2.4. Bảng đặc tả Tương tác (Interactions)
| Thao tác (Event) | Thành phần | Logic thực thi (Behavior) |
|---|---|---|
| Click | Nút [Xác nhận] | Gọi hàm `action_confirm` để cập nhật database và render lại UI. |
| Double Click | Dòng dữ liệu | Mở bản ghi tương ứng trong Form View. |
| Change | Checkbox | Cập nhật tập hợp `selectedRecords`. |

### 2.5. Tích hợp Hệ thống (Integration)
- **Services sử dụng**: `orm`, `action`, `dialog`, `notification`, `view`.
- **Search Integration**: Có sử dụng SearchModel và SearchBar mặc định của Odoo không?

---
*Ghi chú: Luôn tham khảo mẫu tại [missing_items](../../addons-scx/scx_mrp_mps/static/src/missing_items) để hiểu cách tổ chức code thực tế.*
