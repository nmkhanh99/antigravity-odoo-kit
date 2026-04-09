# Doc Open Questions Rule

## Activation
- Model Decision (kích hoạt khi bắt đầu viết BRD/PRD/FRD hoặc khi gặp thông tin chưa đủ để viết)

## Rules

Áp dụng quy trình 4 bước bắt buộc khi có thông tin chưa rõ:

**Bước 1 — Hỏi trước khi viết:**
- Trước khi bắt đầu viết tài liệu, liệt kê toàn bộ các câu hỏi chưa rõ.
- Hỏi người dùng và **chờ trả lời** trước khi bắt đầu viết.
- **KHÔNG** tự ghi câu hỏi vào tài liệu thay vì hỏi trực tiếp.

**Bước 2 — Phân tích câu trả lời và hỏi tiếp nếu cần:**
- Sau khi nhận câu trả lời, kiểm tra xem có phát sinh thêm câu hỏi không (edge case, mâu thuẫn).
- Nếu có → hỏi tiếp vòng 2. Lặp đến khi không còn câu hỏi tồn đọng.

**Bước 3 — Xử lý sau khi hỏi:**
- Câu hỏi đã được trả lời → áp dụng vào nội dung, **KHÔNG** đưa vào bảng Open Questions.
- Chỉ ghi vào bảng Open Questions trong tài liệu khi **user xác nhận rõ ràng** một trong các trường hợp:
  - "Chưa biết" / "Cần hỏi lại KH"
  - "Ghi lại để theo dõi sau"
  - "Chờ bộ phận X xác nhận"
- **KHÔNG** tự quyết định ghi Open Questions vào tài liệu khi chưa có xác nhận từ user.

**Bước 4 — Phân loại impact cho mỗi OQ (chỉ khi được phép ghi):**

```
| # | Câu hỏi | Trạng thái | Blocking? | Trả lời |
|---|---------|------------|-----------|---------|
| 1 | [Câu hỏi cụ thể] | Chờ KH | Blocking F3 / Không blocking | |
```

- **Blocking**: Không thể code/config nếu chưa trả lời — ghi rõ feature nào bị block.
- **Non-blocking**: Có workaround tạm — ghi rõ workaround (ví dụ: "nhập 0 trước, cập nhật sau").
- Ưu tiên **tìm workaround** trước khi đánh dấu blocking.
- **KHÔNG** tự điền vào cột "Trả lời" nếu chưa có xác nhận từ người dùng.
