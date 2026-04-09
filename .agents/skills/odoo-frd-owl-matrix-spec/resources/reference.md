# Skill: Đặc tả Custom OWL Matrix (OWL Matrix Specification)

Kỹ năng này hướng dẫn viết đặc tả cho các giao diện cực kỳ phức tạp như Ma trận điều phối, Rolling Balance, hoặc Phân cấp đa tầng.

## 1. Bốn Trụ cột Đặc tả (The 4 Pillars)
Mọi đặc tả OWL PHẢI bao gồm 4 phần sau:

### trụ cột 1: Cấu trúc phân cấp (Hierarchy & Layout)
- **Cấu trúc Dòng (Rows)**: Thành phần nào nằm trên, thành phần nào nằm dưới? (VD: `Root Thành phẩm` > `Cụm BTP` > `Linh kiện NVL`).
- **Cấu trúc Cột (Columns)**: Cột cố định (Mã, Tên) và Cột động (Ngày, Tuần, Tháng).
- **Carousel API (Odoo 19)**: Sử dụng Carousel cho các màn hình trình chiếu data đa tab/khung hình.
- **Hiệu ứng**: Xoè/Gập (`Expand/Collapse`), Cố định cột (`Sticky Columns`).

### Trụ cột 2: Quản lý Trạng thái (State Management)
- **UI State**: Những gì chỉ tồn tại trên màn hình (VD: `is_collapsed`, `selected_cell_id`).
- **Data State**: Dữ liệu thực tế từ DB được đưa lên UI (VD: `matrix_data_json`).
- **Global Store**: Dữ liệu dùng chung cho toàn bộ component.

### Trụ cột 3: Luồng dữ liệu (Data Flow)
- **Khởi tạo (Load)**: Hàm Python nào cung cấp data cho UI? (`RPC call`).
- **Cập nhật (Update)**: Khi sửa ô, UI có tính toán lại tức thì không? (Reactivity chuẩn OWL Odoo 19).
- **Lưu (Save)**: Khi bấm lưu, dữ liệu được "đóng gói" và gửi về hàm nào? (`bulk_create` / `write`).

### Trụ cột 5: Logic xử lý (Behavior & Logic)
- **Cell Logic**: Logic tính toán giá trị ô, quy tắc tô màu ô dựa trên điều kiện (VD: đỏ khi thiếu hụt).
- **Batch Processing**: Cách thức xử lý khi chọn nhiều bản ghi hoặc thao tác trên toàn bộ ma trận.
- **Async Logic**: Xử lý các tác vụ chạy ngầm (VD: lưu dữ liệu lớn mà không treo UI).

## 2. Mẫu đặc tả tiêu chuẩn (Template)
### 5.4. Custom OWL Matrix — [Tên màn hình]
- **Hierarchy**: Phân cấp 3 tầng BoM. Cột động theo 12 tháng.
- **State**: Lưu mảng `cells[row_id][col_id]` trong `useState`.
- **Data Flow**: Gọi `action_get_matrix_data`, lưu bằng `action_save_matrix_data`.
- **Logic xử lý (Behavior & Logic)**:
    - **[Tên Logic]**: [Mô tả chi tiết cách hệ thống xử lý, tính toán hoặc phản hồi].
- **Interactions**: Tự động tính tổng dòng ngay khi User sửa số trong ô.
