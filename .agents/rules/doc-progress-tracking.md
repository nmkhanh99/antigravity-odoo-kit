# Doc Progress Tracking Rule

## Activation
- Model Decision (kích hoạt khi bắt đầu session làm việc với tài liệu BRD/PRD/FRD, hoặc sau khi tạo/cập nhật bất kỳ file tài liệu nào)

## Rules

**Khi bắt đầu session mới:**
- Đọc `PROGRESS.md` ngay lập tức trước khi thực hiện bất kỳ thao tác nào.

**Sau mỗi thay đổi:**
- Sau khi tạo hoặc cập nhật bất kỳ file BRD/PRD/FRD nào → cập nhật `PROGRESS.md` ngay trong cùng lượt làm việc đó.

**Trạng thái hợp lệ trong PROGRESS.md:**

| Status | Ý nghĩa |
|--------|---------|
| `Not Started` | Chưa bắt đầu |
| `In Progress` | Đang viết |
| `Pending Questions` | Chờ xác nhận từ KH trước khi tiếp tục |
| `Done` | Hoàn thành, đã review |
| `Deferred – Phase 2` | Chuyển sang Phase 2, ghi rõ lý do |

**Đánh dấu hạng mục deferred trong tài liệu:**

Dùng blockquote sau để đánh dấu — KHÔNG xóa hạng mục deferred:

```
> ⏸ **DEFERRED – Phase 2**
> **Lý do:** [ghi rõ lý do]
> **Tham chiếu:** BRD section 4.2 – Ngoài phạm vi
```

**File naming conventions:**

| Loại file | Thư mục | Pattern |
|-----------|---------|---------|
| BRD | `brds/` | `BRD-NEW-MAN-xx-[tên].md` |
| PRD | `prds/` | `PRD-NEW-MAN-xx-[tên]-01.md` |
| FRD-STG | `frds/` | `FRD-NEW-MAN-STG-Kiến trúc module-01.md` |
| FRD | `frds/` | `FRD-NEW-MAN-xx-[tên]-01.md` |
