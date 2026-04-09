# Skill: Đặc tả Danh mục & Cấu hình Tham số (Odoo Catalog & Config Spec)

Skill này hướng dẫn cách xác định, trích xuất và đặc tả các Danh mục hệ thống (7.1) và Tham số cấu hình (7.2) từ hệ thống Odoo để đưa vào tài liệu FRD một cách chính xác và chuyên nghiệp.

## 1. Khi nào sử dụng?
Sử dụng khi viết **Phần 7: Business Rules** của FRD, nhằm cung cấp thông tin "Ready-to-Setup" cho đội ngũ triển khai và vận hành.

## 2. Phân loại chuẩn (Classification)

### 7.1 Danh mục hệ thống (System Catalogs)
- **Bản chất**: Là các thực thể dữ liệu nền tảng (Master Data) mà tính năng cần có để hoạt động.
- **Dấu hiệu nhận biết**:
    - Là các Model đối tượng (VD: `product.category`, `stock.location`, `res.partner`).
    - Xuất hiện dưới dạng trường `Many2one` trên màn hình chính của tính năng.
- **Câu hỏi xác định**: "Tính năng này cần chọn dữ liệu từ danh sách nào có sẵn?"

### 7.2 Cấu hình tham số (System Parameters)
- **Bản chất**: Là các biến cấu hình (Settings) cho phép người dùng thay đổi để điều chỉnh logic hệ thống.
- **Dấu hiệu nhận biết**:
    - Là các trường có thể nhập/chọn (Writable) bởi User.
    - Nằm trong màn hình Cấu hình (Settings/Configuration).
    - Các trường kiểu `Integer`, `Float`, `Boolean`, `Selection` dùng để "đóng/ngắt" hoặc "định lượng" một logic nào đó.
- **Câu hỏi xác định**: "Người dùng có thể thay đổi số liệu/lựa chọn nào để kết quả tính toán khác đi?"

## 3. Quy trình trích xuất & Tra cứu Kỹ thuật

### Bước 1: Identify Technical Field (Tìm tên trường)
- Bật **Developer Mode** trong Odoo.
- Hover vào field trên giao diện để xem: `Field: technical_name`, `Object: model.name`.
- Nếu là trường Compute: Kiểm tra code Python (`@api.depends`) -> Nếu không thể sửa tay, đây là **Quy tắc (7.3)**, không phải **Tham số (7.2)**.

### Bước 2: Identify Menu Path (Tìm đường dẫn menu)
- Tra cứu trong file `views/*.xml` hoặc `*menuitem.xml`.
- Tìm `menuitem` có `action` trỏ tới model cấu hình.
- Công thức ghi Menu Path: `Menu Gốc > Menu Con > ... > Tên màn hình`.

### Bước 3: Identify XML ID
- Tra cứu `xml_id` của action hoặc menu trong file XML để đảm bảo tính duy nhất.

## 4. Đặc tả vào FRD

### Mẫu bảng 7.1 (Danh mục):
| Tên trường hệ thống (Field) | Ý nghĩa | Model tham chiếu |
|---|---|---|
| `area_id` | Khu vực MRP áp dụng cho sản phẩm | `product.mrp.area` |

### Mẫu bảng 7.2 (Tham số cấu hình):
| Hạng mục Cấu hình | Vị trí / Menu Path | Tham số (Field) | Logic Hệ thống / Tác động |
|---|---|---|---|
| Tồn kho tối thiểu | `Kế hoạch sản xuất > Cấu hình > Tham số MRP Area` | `mrp_minimum_stock` | Hệ thống sẽ tạo yêu cầu bổ sung nếu số lượng tồn thực tế thấp hơn giá trị này. |

## 5. Phân biệt Tham số (7.2) vs Quy tắc (7.3)

| Đặc điểm | Tham số cấu hình (7.2) | Quy tắc nghiệp vụ (7.3) |
|---|---|---|
| **Khả năng thay đổi** | Người dùng nhập/chọn được | Hệ thống tự tính hoặc fix cứng |
| **Tính chất code** | Trình `fields.Float/Integer...` thông thường | Trường `Compute` hoặc logic Override trong hàm |
| **Ví dụ** | "Số ngày dự phòng" (`mrp_nbr_days`) | "Cách tính Lead Time tổng hợp" (`mrp_lead_time`) |

## 6. Checklist kiểm tra
- [ ] 7.1 đã liệt kê đủ các Many2one dependencies chưa?
- [ ] 7.2 có chứa trường nào là Compute không? (Nếu có hãy chuyển sang 7.3).
- [ ] Menu Path có khớp với thực tế giao diện không?
- [ ] XML ID của Menu/Action đã được kiểm tra trong code chưa?
