# Skill: Phân Tích & Lựa Chọn Loại Giao Diện (Odoo View Selection)

Kỹ năng này giúp Agent/BA đánh giá mức độ phức tạp của giao diện từ PRD để đưa ra quyết định: Dùng **Giao diện chuẩn của Odoo** (List, Form, Kanban, Pivot) hay xây dựng **Giao diện tùy chỉnh (Custom OWL Component/Client Action)**.

## 1. Dấu hiệu Nhận diện (Detection)
Khi đọc PRD, nếu gặp các từ khóa sau, Agent PHẢI kích hoạt quy trình phân tích UI:
- **Matrix / Grid**: Ma trận, lưới dữ liệu động, xoay trục.
- **Hierarchy / Tree**: Cấu trúc phả hệ, cây đa tầng (từ 3 tầng trở lên).
- **Real-time / Reactive**: Tính toán tức thì trên UI khi sửa ô (không cần lưu record).
- **Drag & Drop**: Kéo thả để sắp xếp, điều phối.
- **Dynamic Columns**: Cột thay đổi theo thời gian hoặc tham số.
- **Pivot / Report**: Nhu cầu xem tổng hợp dữ liệu theo nhiều chiều.

## 2. Quy trình Phân tích & Đặt câu hỏi (Analysis & Consultation)
[!IMPORTANT]
**Tuyệt đối không tự ý quyết định dùng OWL mà chưa hỏi ý kiến người dùng.**

### Bước 1: Đánh giá khả năng của List View chuẩn
Tự hỏi: "Nếu dùng List View chuẩn của Odoo và Group by + Cột computed thì có đáp ứng được 80% nhu cầu không?"
- Nếu CÓ: Ưu tiên dùng List View.
- Nếu KHÔNG (ví dụ: cần hiện 3 tầng lồng nhau): Chuyển sang Bước 2.

### Bước 2: Câu hỏi vàng & Bộ lọc "Phân cấp giả" (Selection & Filtering)
Agent cần phân biệt giữa **"Nhu cầu hiển thị"** (thấy được quan hệ mẹ-con) và **"Nhu cầu cấu trúc"** (cần thụt đầu dòng, đóng/mở khối).

> [!CAUTION]
> **Nhận diện "Phân cấp giả" (Pseudo-Hierarchy):**
> Nếu người dùng nói "muốn thấy BoM nhiều tầng" nhưng thực tế chỉ cần:
> 1. Thấy các thành phần thuộc về cùng một Root (Thành phẩm cuối).
> 2. Các tầng chỉ cần hiện theo thứ tự (Sort) mà không cần lồng nhau (Nested).
> 3. Không có nhu cầu tính toán kéo thả giữa các tầng.
> => **Đề xuất dùng List View chuẩn + Group by**. Đây là giải pháp "Ngon - Bổ - Rẻ".

#### Bộ câu hỏi tư vấn nâng cao:
Agent phải dừng lại và HỎI người dùng để xác nhận nhu cầu thực tế:
> "Dựa trên PRD, tôi thấy anh có nhắc đến 'Phân cấp BoM nhiều tầng'. Để tối ưu thời gian thực hiện, anh cho tôi làm rõ 2 phương án:
> 1. **Phương án Phẳng (Smart List View - Đề xuất)**: Hiển thị tất cả thành phần ra một mặt phẳng, **Group by theo [Root Product]** và sắp xếp theo [Mã cấp]. Anh vẫn thấy đủ mọi linh kiện nhưng giao diện dạng bảng bảng chuẩn Odoo. Làm cực nhanh.
> 2. **Phương án Phân cấp sâu (OWL Hierarchy)**: Phải có nút Xoè/Gập (>), thụt lề cho từng tầng linh kiện con lồng trong linh kiện mẹ. Làm lâu và phức tạp hơn.
>
> **Nhu cầu của anh là cần thụt lề đóng/mở hay chỉ cần hiện đủ và nhóm theo thành phẩm cuối cùng?**"

### Bước 3: Câu hỏi về "Sửa ô" (Cell Editing Check)
[!IMPORTANT]
**Odoo Pivot View chỉ dùng để XEM (Read-only).** Nếu PRD yêu cầu "Sửa số ngay trên ô ma trận" (VD: Sửa số Forecast từng ngày), Pivot sẽ THẤT BẠI.

#### Câu hỏi tư vấn cho Ma trận/Cột động:
> "Về phần **Cột Động (Dynamic Columns)** cho màn hình [Tên], tôi cần xác nhận nhu cầu thao tác của anh:
> 1. **Phương án Pivot View (XEM)**: Nếu anh chỉ cần xem tổng hợp, xoay trục dữ liệu để phân tích báo cáo. Giao diện này có sẵn, làm rất nhanh.
> 2. **Phương án OWL Matrix (SỬA)**: Nếu anh cần **gõ sửa giá trị trực tiếp vào từng ô** trên lưới. Đây là tính năng Odoo chuẩn không làm được, bắt buộc phải viết OWL.
>
> **Anh cần SỬA trực tiếp trên ô hay chỉ XEM báo cáo?**"

## 4. Ma trận Quyết định Nâng cao (Decision Matrix)

| Tiêu chí | Chọn Standard View (List/Pivot) | Chọn Custom OWL |
|---|---|---|
| **Độ sâu phân cấp** | <= 1 tầng (Phẳng) | >= 2 tầng (BoM sâu) |
| **Tính tương tác** | Read-only / Sửa - Lưu | **Chỉnh sửa ô trực tiếp (Cell Editing)** |
| **Dữ liệu ngang** | Cột cố định (List) / Cột động (Pivot) | Cột động + Có thể sửa (OWL) |
| **Ưu tiên dự án** | Tốc độ bàn giao (Speed) | Trải nghiệm người dùng (UX) |

## 5. Đặc tả sau khi quyết định (Output)
- **Nếu chọn Standard**: Đặc tả dựa trên **Rule 3, 4, 5** (Model, Form, List) hoặc **Pivot View configuration**.
- **Nếu chọn OWL**: Đặc tả dựa trên **Rule 26** (4 trụ cột: Hierarchy, State, Data Flow, Interactions).

---
*Tài liệu này là một phần của bộ quy chuẩn thiết kế Odoo nâng cao.*
