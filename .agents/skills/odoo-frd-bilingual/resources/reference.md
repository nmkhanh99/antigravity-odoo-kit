# Skill: Quy chuẩn Song ngữ FRD (Bilingual FRD Specification)

> **Mục tiêu**: Đảm bảo tính nhất quán trong việc trình bày các thành phần giao diện và dữ liệu lựa chọn trên tất cả tài liệu FRD, giúp đội ngũ Phát triển (Dev) dễ dàng cấu hình Label và Selection trong Odoo.

## 1. Phạm vi áp dụng (Scope)

Chỉ áp dụng định dạng song ngữ cho các thành phần **Hiển thị trên UI** đối với người dùng cuối:
- **Menus**: Tên menu chính, menu con.
- **Buttons**: Nút bấm trên Header, Smart Buttons, Nút trong Wizard.
- **Columns**: Tiêu đề cột trong danh sách (List View).
- **Labels**: Nhãn của các trường thông tin (Fields) trên Form View.
- **Selection/States**: Các giá trị lựa chọn cố định (ví dụ: Trạng thái bản ghi).

**KHÔNG** áp dụng cho:
- Các tiêu đề cột kỹ thuật trong bảng đặc tả (như XML ID, Method, Behavior, Phân quyền).
- Tên mô hình (Technical Name).
- Logic nghiệp vụ (Business Logic).

## 2. Quy tắc định dạng (Formatting Rules)

### 2.1. Cấu trúc cơ bản
Định dạng bắt buộc: **Tiếng Việt [Tiếng Anh]**
- Sử dụng dấu ngoặc vuông `[]` để bao quanh phần tiếng Anh.
- Giữa Tiếng Việt và dấu `[` phải có một khoảng trắng.

### 2.2. Quy tắc viết hoa
- **Tiếng Việt**: Viết hoa chữ cái đầu tiên (Sentence case) hoặc theo chuẩn nhãn Odoo.
- **Tiếng Anh**: Viết hoa chữ cái đầu tiên của mỗi từ quan trọng (Title Case) để đồng bộ với chuẩn Odoo English.

## 3. Ví dụ minh họa (Examples)

### 3.1. Menu & Button
- `Xác nhận [Confirm]`
- `Lập kế hoạch dự báo [Forecast Plan]`
- `Chi tiết kế hoạch [Plan Details]`

### 3.2. Trạng thái (Selection)
- `Bản nháp [Draft]`
- `Chờ duyệt [Submitted]`
- `Đã phê duyệt [Approved]`

### 3.3. Cột dữ liệu (List Columns)
- `Mã sản phẩm [Product Code]`
- `Số lượng [Quantity]`
- `Ngày bắt đầu [Start Date]`

## 4. Kiểm tra và Đối soát (Validation)

Trước khi hoàn tất FRD, cần rà soát:
1. Có thành phần UI nào thiếu Tiếng Anh không?
2. Có thành phần kỹ thuật nào bị "song ngữ hóa" dư thừa không?
3. Dấu ngoặc vuông `[]` có đúng định dạng không?
