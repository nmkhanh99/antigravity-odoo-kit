# Skill: Đặc tả Auto-sequence (Auto-sequence Specification)

Kỹ năng này hướng dẫn cách mô tả các trường dữ liệu tự động sinh mã (Auto-sequence) trong tài liệu FRD để đảm bảo tính minh bạch giữa thiết kế và cấu hình hệ thống.

## 1. Nguyên tắc mô tả
Mọi trường dữ liệu sử dụng Sequence (thường là trường `code` hoặc `name`) PHẢI được mô tả rõ ràng 3 thông số:
1.  **Mã Sequence (Sequence Code)**: XML ID hoặc Code định danh trong `ir.sequence`.
2.  **Định dạng (Format)**: Bao gồm tiền tố (Prefix), hậu tố (Suffix) và số lượng chữ số (Padding).
3.  **Ví dụ (Example)**: Một giá trị mẫu thực tế sau khi sinh ra.

## 2. Cấu trúc trong FRD
Thông tin Sequence phải được tách ra khỏi bảng Data Model để đảm bảo tính thẩm mỹ và dễ theo dõi.

### 2.1. Trong bảng Data Model (Mục 4)
Cột **Default** ghi: `Auto-sequence`.
Cột **Ghi chú (Note)** ghi: Thỏa mãn [Tên mã sequence].

### 2.2. Mục quy định riêng (Mục 4.x. Quy hoạch Sequence)
Tạo một mục con ngay sau bảng Data Model hoặc trong mục Business Rules để đặc tả kỹ thuật:
- **Mã Sequence (Sequence Code)**: XML ID.
- **Tiền tố (Prefix)**: Chuỗi ký tự bắt đầu.
- **Số chữ số (Padding)**: Độ dài phần số.
- **Ví dụ (Example)**: Mã mẫu.

### Ví dụ minh họa:
#### 4.x. Quy hoạch Sequence
| Trường (Field) | Sequence Code | Tiền tố (Prefix) | Số chữ số (Padding) | Ví dụ (Example) |
|---|---|---|:---:|---|
| `code` | `scx.forecast.plan.seq` | `FCS` | 6 | `FCS000001` |

---

## 3. Quy tắc đặt tên Sequence (Technical Labeling)
- **Sequence Name**: Nên đặt theo tên Nghiệp vụ (VD: `Forecast Plan Sequence`).
- **Sequence Code**: Nên đặt theo cấu trúc `[model.name].seq` để dễ tra cứu.

## 4. Checklist cho Agent khi viết FRD
- [ ] Trong bảng Data Model: Cột Default ghi `Auto-sequence`.
- [ ] Sau bảng Data Model: Tạo mục "Quy hoạch Sequence" với bảng chi tiết như trên.
