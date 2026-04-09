# Antigravity Knowledge Utilization

## Activation
- Model Decision (Kích hoạt khi Agent chuẩn bị nghiên cứu, tìm kiếm API, tìm kiếm mẫu chuẩn, cấu hình).

## Rules
- **KI LÀ ƯU TIÊN SỐ 1**: Lấy quy tắc và mẫu code chuẩn Odoo 19 từ thư mục `<appDataDir>/knowledge` (KI - Knowledge Items). 
- **Không suy diễn hoặc đoán** API nội bộ của Odoo nếu chưa đọc qua KI hoặc file code gốc.
- Khi tạo code Odoo 19 mới (đặc biệt các module phức tạp hoặc controller), luôn quét lịch sử hoặc quy tắc thiết kế hạ tầng đã được lưu.
- Nếu tìm ra kiến thức mới chưa có trong KIs, **phải** tạo ra một artifact / KI mới để lưu lại cho tương lai thay vì lạm dụng `.claude.md` cũ. 
- Mọi tài liệu thiết kế (FRD/PRD) phải đồng nhất với chuẩn kiến thức KI.

## Thứ tự Ưu tiên
1. Knowledge Items Summaries (RAG)
2. Conversation Context (History)
3. Source file trực tiếp
4. Kết quả tìm kiếm / Tư duy logic cá nhân
