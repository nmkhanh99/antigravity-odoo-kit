# Kỹ năng Ánh xạ BRD sang FRD Chuẩn Odoo 19 (BRD to FRD Mapping Skill)

Kỹ năng này cung cấp các nguyên tắc và bước thực thi chi tiết để chuyển đổi từ một **Business Requirement Document (BRD)** mang tính nghiệp vụ sang một **Functional Requirement Document (FRD)** mang tính "Implementation-Ready" (Sẵn sàng lập trình) chuẩn Odoo 19 (14 Sections).

---

## 📌 1. NGUYÊN TẮC ÁNH XẠ CỐT LÕI (CORE MAPPING PRINCIPLES)

1. **Tuyệt đối tuân thủ Odoo Architecture**: Từ "Table" trong BRD phải thành "Model" trong FRD, "Column" thành "Field", "Role" thành "res.groups". 
2. **Không sao chép nguyên xi văn xuôi**: Mọi mô tả nghiệp vụ (VD: "Khi hàng về kho thì cập nhật trạng thái") phải được phân rã thành Technical Rules (VD: "Trigger: `stock.picking` state = `done` -> Action: `write({'state': 'received'})`).
3. **Giữ nguyên thuật ngữ nghiệp vụ (Business Glossary)**: Các thuật ngữ cốt lõi (Forecast, Chuyển Code, BOM Tận dụng, SXXK) phải được đồng nhất và đưa vào Section 11 (Glossary) hoặc tham chiếu `glossary_matching.md`.

---

## 🔄 2. QUY TRÌNH MAP DỮ LIỆU (BRD ➡️ FRD)

### Giai đoạn 1: Trích xuất Bối cảnh & Luồng xử lý (Context & Workflow)
- **Nguồn (BRD)**: Mục `1. Tổng quan`, `2.1 Hiện trạng/TO-BE`, `2.2 Luồng TO-BE (Mermaid)`.
- **Đích (FRD)**: 
  - `Section 1. OVERVIEW`: Gom bối cảnh, phạm vi. Lấy các Role từ Ma trận phân quyền đưa vào `1.3 Target Audience`.
  - `Section 2. BUSINESS WORKFLOW`: Vẽ lại (giữ nguyên) Mermaid chart. Biến đổi mô tả chữ thành kịch bản có tính tương tác hệ thống.
  - `Section 3. USE CASES`: Dựa vào sơ đồ Mermaid, chia tách thành các Use Case riêng biệt (VD: UC-01: Lập Kh, UC-02: Phê duyệt).

### Giai đoạn 2: Chuyển đổi Mô hình Dữ liệu (Data Model Transformation)
- **Nguồn (BRD)**: Mục `2.3 Dữ liệu đầu vào` (Header, Lines), `2.4 Dữ liệu đầu ra`.
- **Đích (FRD)**: `Section 4. DATA MODEL`.
  - **Kỹ thuật**: 
    - Master Data -> Chuyển thành model độc lập hoặc tham chiếu (`Many2one`).
    - Dòng chi tiết (Lines) -> `One2many`.
    - Trạng thái duyệt -> `Selection` (State).
    - Cần xác định rõ `required`, `readonly`, `tracking=True` cho từng field dựa trên mức độ quan trọng.
    - Chèn **Rule 31** (Auto-sequence) nếu BRD yêu cầu "Mã tự sinh".

### Giai đoạn 3: Đóng gói Giao diện (Screen Specification)
- **Nguồn (BRD)**: Các bảng mô tả nút bấm, hành động, hoặc danh sách view.
- **Đích (FRD)**: `Section 5. SCREEN SPECIFICATION`.
  - **Kỹ thuật**: 
    - Đóng gói toàn bộ UI dưới chuẩn **Vertical Technical Card** (Xem `skill/form_view_spec.skill.md`).
    - Các form nhập liệu -> Form View.
    - Các màn hình xem báo cáo tổng quan -> List View, Kanban hoặc Dashboard (Áp dụng `ui_view_selection.skill.md`).
    - Các Pop-up thao tác nhanh -> Wizard View (`TransientModel`).
    - Nhận diện hàm `onchange` (Tự động điền dữ liệu nọ khi chọn dữ liệu kia) và dồn vào `5.3.3 UI Reactive Logic`.

### Giai đoạn 4: Viết lại Business Rules & Logic (Code Mapping)
- **Nguồn (BRD)**: Mục `2.7 Logic Tính toán`, `2.8 Yêu cầu đặc thù`. Công thức, workflow rẽ nhánh.
- **Đích (FRD)**: `Section 7.3 BUSINESS RULES` & `Section 8. VALIDATION RULES`.
  - **Kỹ thuật**:
    - Mỗi cụm logic/công thức viết thành 1 Rule duy nhất (VD: `BR-001`, `BR-002`).
    - Cấu trúc: `[Trigger/Điều kiện] ➡️ [Action/Công thức Odoo tương ứng]`.
    - Ví dụ: `BR-001: Tính Nhu cầu Mua = Nhu cầu NVL - Tồn khả dụng. (Implement via @api.depends('need_qty', 'stock_qty'))`.
    - Dữ liệu lỗi chặn (Block) hoặc cảnh báo (Warning) đưa vào `V-001` (Validation Rule - Constraint).

### Giai đoạn 5: An ninh & Phân quyền (Security & Access Control)
- **Nguồn (BRD)**: Mục `2.6 Ma trận phân quyền`.
- **Đích (FRD)**: `Section 10. ACCESS CONTROL MATRIX`.
  - **Kỹ thuật**:
    - Dịch các chức danh nghiệp vụ sang Odoo Group (Ví dụ: "NV KHSX" -> `mrp.group_mrp_user`).
    - Điền đầy đủ matrix Create / Read / Write / Delete (`ir.model.access.csv`).
    - Khởi tạo `Record Rules` nếu BRD ghi: "Chỉ thấy dữ liệu của bộ phận mình".

---

## 🤖 3. PROMPT/SYSTEM INSTRUCTION DÀNH CHO AI GENERATOR

Khi nhận lệnh *"Hãy generate FRD cho tính năng X dựa trên BRD Y"*, System phải:

1. Đọc và hiểu toàn bộ nội dung của BRD (Input).
2. Load các tệp quy chuẩn:
   - `business-specs/rule/frd_template.md`
   - `business-specs/rule/frd_generation_rules.md`
   - `business-specs/skill/brd_to_frd_mapping.skill.md` (Tệp này)
   - Trọn bộ UI Skills (`skill/*_view_spec.skill.md`)
3. Thực hiện map theo 5 giai đoạn đã nêu.
4. Bắt buộc kiểm tra SOCRATIC GATE: Nếu BRD thiếu Modifiers (những trường nào Readonly? Có bắt buộc nhập không?) thì AI phải ngầm định dựa trên logic thực tế chuyên nghiệp hoặc ghi chú Warning `[?]` để người dùng confirm, tuyệt đối không bịa đặt logic thiếu cơ sở.
5. In ra nội dung Markdown chuẩn chỉnh, đúng form 14 phần.
