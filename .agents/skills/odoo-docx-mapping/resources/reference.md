---
name: DOCX Mapping Analysis & Clarification Skill
description: Hướng dẫn AI phân tích chuyên sâu mối quan hệ giữa Template DOCX và Markdown, lập Ma trận Ánh xạ và thực hiện giao tiếp làm rõ với người dùng.
---

# Skill: Phân tích Ánh xạ & Giao tiếp trong Tự động hóa DOCX

Kỹ năng này giúp AI chuyển đổi từ việc "điền dữ liệu máy móc" sang "hiểu và thiết kế tài liệu chuyên nghiệp".

## 1. Nguyên tắc cốt lõi (Core Philosophy)

1. **Hiểu bản chất trước khi Ánh xạ (Understanding over Indexing)**:
    - Không chỉ đếm số bảng (Table Index). Phải đọc tiêu đề (Header/Caption) và các đoạn văn xung quanh để hiểu ý nghĩa của bảng (VD: "Đây là bảng thiết kế dữ liệu" hay "Đây là bảng phân quyền").
2. **Deep Content Extraction**:
    - Phải trích xuất **tất cả** các trường dữ liệu, tham số kỹ thuật từ MD. Tuyệt đối không được tóm tắt hoặc chỉ đưa ví dụ sơ sài khi tạo `fill_instructions.json`.
3. **Chuyên nghiệp hóa đầu ra**:
    - Nếu Template thiếu slot cho các phần dữ liệu quan trọng (VD: OWL Specs, Business Logic), AI phải chủ động đề xuất tạo bảng hoặc cấu trúc Paragraph mới thay vì bỏ qua.

## 2. Quy trình lập Ma trận Ánh xạ (Mapping Matrix)

Trước khi sinh bất kỳ dòng JSON nào, AI **PHẢI** trình bày Ma trận Ánh xạ để người dùng phê duyệt:

| Vị trí (Context/Header trong DOCX) | Nguồn dữ liệu từ MD | Chiến lược thực thi / Điểm mập mờ |
|---|---|---|
| VD: Bảng "Thiết kế dữ liệu" đầu tiên | Section 2.1.4 - Bảng Header | Sẽ điền đầy đủ 12 fields kỹ thuật. |
| VD: Mục "Tree View" (P[070]) | Section 2.1.5 - OWL Logic | **Đề xuất**: Tự tạo bảng 2 cột [UI Component | Logic]. |

## 3. Quy tắc đặt câu hỏi làm rõ (Human-Readable Questions)

**CẤM TUYỆT ĐỐI**: Dùng các thuật ngữ "Table Index 4", "Offset 2", "Paragraph 15" khi hỏi người dùng.
**BẮT BUỘC**: Dùng tiêu đề thực tế và ngữ cảnh:

*   **Dựa trên Tiêu đề**: "Bảng 'Danh mục tham chiếu' (Mẫu 4) đang trùng với bảng mẫu 5. Bạn muốn dồn dữ liệu hay xóa bảng dư?"
*   **Dựa trên Ý nghĩa**: "Tôi thấy mục 'Luồng dữ liệu' trong MD rất dài nhưng Template chỉ có 1 Paragraph ngắn. Tôi nên cắt bớt hay tạo thêm bảng Đối soát?"
*   **Dựa trên Thiết kế**: "Bạn muốn trình bày phần Logic bảo mật (ACL/Record Rules) chi tiết cho từng chức năng hay dồn về bảng tổng ở cuối tài liệu?"

## 4. Các mẫu Mapping chuẩn cho Odoo 19 (Odoo Patterns)

1. **Reference Fields (Danh mục tham chiếu)**:
    - Thường Template có nhiều slot (Table 4, 5). Nếu MD chỉ có 1 bảng tổng -> Gộp vào bảng 1, xóa bảng 2.
2. **Data Design (Thiết kế Dữ liệu)**:
    - Template thường có 4 bảng (8, 9, 10, 11). Map theo thứ tự: 1=Header, 2=Line, 3=Wizard/Other, 4=Xóa (nếu dư).
3. **UI/OWL Specs**:
    - Nếu Template chỉ có Heading (VD: "Tree View", "Action Button") mà không có bảng -> Đề xuất tạo bảng Spec 2 cột để trình bày kỹ thuật (RPC, Client Action, UI Logic).
4. **Security Matrix**:
    - Mặc định đề xuất điền chi tiết vào từng khối chức năng để đảm bảo tính module hóa.

## 5. Phân tích Thừa/Thiếu & Cleanup (Redundancy Analysis)

Đây là bước quan trọng để làm sạch tài liệu, loại bỏ các "bảng mẫu trống" (placeholders).

1.  **Nhận diện "Table Gap"**:
    - So sánh số lượng bảng phục vụ cùng mục đích giữa Template và MD.
    - Ví dụ: Template có 2 bảng "Danh mục hệ thống", MD chỉ có 1 danh sách -> Bảng thứ 2 là dư thừa.
2.  **Đề xuất Xóa (Delete Proposal)**:
    - Trong Ma trận Ánh xạ, AI phải ghi rõ: `[DELETE] Bảng Danh mục 2 & Tiêu đề đi kèm`.
    - Dùng lệnh `delete: true` trong JSON cho cả `replace_paragraphs` (để xóa tiêu đề) và `fill_tables` (để xóa bảng).
3.  **Xử lý nội dung mặc định**:
    - Tuyệt đối không để lại các văn bản như `<BA cân nhắc...>`, `BR-xxx-yy`, `TÊN DANH MỤC`. Nếu không có dữ liệu điền vào, phải đề xuất xóa toàn bộ đoạn văn đó.

## 6. Cổng kiểm soát (Clarification Gate)

AI phải coi việc người dùng phê duyệt Ma trận Ánh xạ là **điều kiện tiên quyết** để chuyển sang bước sinh `fill_instructions.json`. Nếu có bất kỳ nghi ngờ nào về việc "Dữ liệu này nên đặt vào đâu?", AI phải dừng lại và hỏi.

## 7. Paragraph Mapping Audit Checklist (MANDATORY)

Trước khi gửi `fill_instructions.json`, AI phải tự kiểm tra các đầu mục văn bản mẫu (Placeholders) sau:

1.  **[ ] Kỹ thuật**: Mỗi đối tượng (Header/Line) đã được điền đủ 3 Paragraph: `Mô hình/Mô tả`, `Logic nghiệp vụ`, `Trigger`.
2.  **[ ] Diễn giải (Elaborate)**: Không sao chép nguyên văn MD nếu MD quá ngắn. Phải dùng văn phong Odoo 19 (VD: "Sử dụng `m2o` link tới...", "Hệ thống tự động nổ BoM qua method `_sync_...`").
3.  **[ ] UI/Actions**: Các nút bấm phải được mô tả kèm Actor và Logic state change cụ thể trong từng View.
4.  **[ ] Cleanup**: Các paragraph dư thừa từ bảng mẫu bị xóa phải được đánh dấu xóa hoặc ghi đè bằng nội dung trống.

## 8. Chiến lược xử lý nội dung lớn (Large Docs)

- Quét MD theo từng Functional Unit (H2/H3).
- Xây dựng mapping cho từng đơn vị này.
- Khi sinh JSON, đảm bảo tính nhất quán của `table_offset` và `replace_paragraphs` trong phạm vi từng block clone.
- **Tham khảo cấu hình chuẩn tại**: [fill_instructions_template.json](file:///Users/khanhnm/Desktop/odoo-19.0/business-specs/templates/fill_instructions_template.json)
