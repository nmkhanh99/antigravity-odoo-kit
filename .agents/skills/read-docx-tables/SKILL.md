---
name: read-docx-tables
description: Trích xuất tất cả bảng từ file .docx — tách rõ struck/surviving/colored per cell, phân tích cấu trúc và thay đổi cột (tên cột, ý nghĩa cột), loại bỏ duplicate merged-cell rows, tóm tắt bảng cần so sánh với BRD. Dùng độc lập hoặc làm bước chuẩn bị cho analyze-brd-changes. Kích hoạt khi user nói "đọc bảng docx", "xem bảng trong file word", "lấy bảng từ docx", "so sánh bảng", "bảng nhân sự trong docx", "extract table".
---

# Read DOCX Tables

## Goal
Trích xuất **tất cả bảng** trong file `.docx` theo đúng thứ tự tài liệu, kèm:
- **Cell-level markup tách rõ**: `~~struck~~ surviving [+colored]` — không merge text
- **Phân tích cột**: tên cột thay đổi, cột mới/bỏ, cột có thay đổi ý nghĩa (nhiều highlight)
- Phát hiện và bỏ duplicate rows (do merged cell trong Word tạo ra)
- Tóm tắt cuối: bảng nào có markup hoặc nhiều row → cần so sánh với BRD

## When to use
- "đọc bảng docx", "xem bảng trong file word", "lấy bảng từ docx"
- "bảng nhân sự trong docx", "bảng phân quyền trong word"
- "so sánh bảng docx vs BRD", "extract table", "phân tích cột"
- Trước khi chạy `analyze-brd-changes` để xem trước nội dung bảng

## Instructions

### Bước 1 — Xác định đường dẫn và filter
- Lấy `DOCX_PATH` từ user hoặc context
- Hỏi nếu user muốn lọc theo module cụ thể (ví dụ: chỉ bảng trong "INV-01")
  - Có filter → đặt `BRD_SECTION_FILTER = "INV-01"`
  - Không filter → `BRD_SECTION_FILTER = None` (in tất cả)

### Bước 2 — Chạy script
Copy boilerplate từ `@references/table-extractor.py`, thay `DOCX_PATH` và `BRD_SECTION_FILTER`.

```bash
python3 - << 'PYEOF'
# ... (xem references/table-extractor.py)
PYEOF
```

**Lưu ý kỹ thuật:**

| Vấn đề | Cách xử lý trong script |
|--------|------------------------|
| Thứ tự paragraph + table | `body.iterchildren()` + pre-built `para_map`/`table_map` |
| Merged cell tạo duplicate row | So sánh `row_key` với row trước, skip nếu giống |
| Comment trong table cell | Scan `commentRangeStart` trong `para._element.xml` của từng cell paragraph |
| Bảng layout/chữ ký | Lọc: chỉ in bảng có ≥ 2 cột VÀ ≥ 2 row |
| Struck vs surviving | `segments = [(type, text)]` per run — không merge, giữ thứ tự |

### Bước 3 — Đọc output và phân tích

Output có **4 phần**:

#### Phần A — Chi tiết từng bảng

```
[T4] Module  : INV-01 – ...
     Section : 2.1.1 Hiện trạng (AS-IS)
     Rows: 17 | Cells có markup: 62

  📋 CỘT (5):
    [0] Vị trí [HL]                          ← cột mới trong docx, header được highlight
    [1] Vai trò
    [2] Số lượng
    [3] Kho phân công
    [4] Ghi chú
  ⚠️  1 cột có markup trong header

  HDR│[HL:Vị trí] | Vai trò | ...
  R01│[HL:Toàn công ty] | ~~Trưởng phòng Kho~~ [HL:Thủ kho] | 1 | ...
  R07│[+Tiên Sơn] | [+BP. Sản xuất] | | [+Kho Khuôn vật lý] | ...
```

#### Phần B — Phân tích cột tổng hợp (chỉ bảng có thay đổi)

```
📋 PHÂN TÍCH CỘT — BẢNG CÓ THAY ĐỔI CẤU TRÚC:

  [T4] 2.1.1 Hiện trạng (AS-IS)
       Cột hiện tại (5): Vị trí | Vai trò | Số lượng | ...
       ĐỔI TÊN cột [1]: ~~Tên cũ~~ → Tên mới
  ⚠️  Cột [0] 'Vị trí': 14 rows được highlight → có thể là cột hoàn toàn mới
```

#### Phần C — Tóm tắt BẢNG CẦN SO SÁNH VỚI BRD

```
🔍 BẢNG CẦN SO SÁNH VỚI BRD:

  [T4] 2.1.1 Hiện trạng (AS-IS)
       17 rows | 5 cột | ⚠️ 1 cột thay đổi | 62 cells có markup | 0 comments
       Cột: Vị trí | Vai trò | Số lượng | Kho phân công | Ghi chú
```

### Bước 4 — Đọc markup cell: quy tắc giải nghĩa

**Format cell trong output:**

| Ký hiệu | Nghĩa | Hành động BRD |
|---------|-------|--------------|
| `~~text~~` | Text bị gạch bỏ (struck) = nội dung CŨ cần XÓA | Xóa khỏi BRD |
| `text` (không flag) | Text bình thường = nội dung CÒN LẠI | Giữ nguyên trong BRD |
| `[HL:text]` | Highlighted = nội dung cần chú ý / nội dung MỚI được giữ | Xác nhận với user |
| `[+text]` | Colored text = reviewer TỰ THÊM MỚI | Thêm vào BRD |
| `💬C{id}:text` | Comment của reviewer | Đọc đầy đủ, áp dụng theo hướng dẫn |

**Quy tắc đọc cell mixed:**

| Pattern | Diễn giải | Hành động BRD |
|---------|-----------|--------------|
| `~~A~~ [HL:B]` | A bị xóa, B là text thay thế (highlight để chú ý) | Sửa: A → B |
| `~~A~~` (không có gì sau) | A bị xóa, không có replacement | Bỏ A |
| `[HL:A]` (không có struck) | A được highlight để chú ý, không có gì bị xóa | Xác nhận A còn hiệu lực |
| `[+A]` | Reviewer thêm A hoàn toàn mới | Thêm A vào BRD |
| `~~A~~ B` (B không highlight) | A bị xóa, B là text bình thường còn lại | Sửa: A → B |

**Ví dụ đã xác nhận:**
```
~~Trưởng phòng Kho~~ [HL:Thủ kho]   →  Xóa "Trưởng phòng Kho", thay bằng "Thủ kho"
[+BP. Sản xuất] | [+Kho Khuôn vật lý] →  Thêm dòng mới vào BRD
~~✓~~ (toàn row struck)              →  Xóa toàn bộ row khỏi BRD
```

**Khi nào vẫn phải hỏi user:** Cell có struck + HL nhưng không rõ struck là text cũ hay annotation, hoặc struck và HL ở hai đoạn tách biệt không liên quan nhau — hỏi user xác nhận.

### Bước 5 — Phân tích thay đổi cột

Với mỗi bảng có `⚠️ cột có markup trong header` hoặc xuất hiện ở phần **PHÂN TÍCH CỘT**:

**5.1 — Tên cột thay đổi:**
```
Header row: ~~Tên cũ~~ → Tên mới
→ Sửa tên cột trong BRD
```

**5.2 — Cột mới hoàn toàn (không có trong BRD):**
- Dấu hiệu: header cell được `[HL:]` hoặc `[+]`, toàn bộ dữ liệu trong cột là `[HL:]`/`[+]`
- → Thêm cột vào bảng BRD
- → Hỏi user: cột mới có ý nghĩa gì? Cần thêm ghi chú giải thích không?

**5.3 — Cột thay đổi ý nghĩa (nhiều row highlight):**
- Dấu hiệu: header giữ nguyên tên nhưng ≥ 2/3 rows trong cột có `[HL:]`
- Ví dụ: cột "Kho phân công" — 10/14 rows highlight → nội dung kho được tái phân công toàn bộ
- → Xem xét từng cell, không update hàng loạt mà không đọc từng dòng
- → Ghi nhận trong bảng phân tích: `Cập nhật nội dung cột`

**5.4 — Cột bị xóa:**
- Dấu hiệu: header bị `~~struck~~` toàn bộ, không có surviving text
- → Xóa cột khỏi bảng BRD

**5.5 — Thêm cột phân nhóm (structural change):**
- Ví dụ: BRD có 4 cột, docx có 5 cột (thêm "Vị trí" phân theo địa lý)
- → Đây là structural change — toàn bộ bảng cần được viết lại
- → Dùng loại thay đổi `Cập nhật bảng` trong `analyze-brd-changes`

### Bước 6 — Xuất kết quả (tuỳ chọn)
Nếu user muốn lưu, ghi ra `docs/tables_{tên_file}_{ngày}.md`

## Constraints
- Dùng heredoc `python3 - << 'PYEOF' ... PYEOF` để tránh lỗi path có khoảng trắng
- **KHÔNG** tự suy diễn chiều thay đổi từ markup — chỉ trích xuất và báo cáo
- Khi cell có `~~struck~~ [HL:]` mà không có comment → hỏi user trước khi kết luận
- Bảng có duplicate row (merged cell) → bỏ qua row trùng, **không** báo lỗi
- Comment text cắt tại 40 ký tự trong output; đọc đầy đủ từ `comments{}` dict khi cần

## Best practices
- Luôn in dòng tổng quan trước để user xác nhận số lượng bảng
- **Đọc phần PHÂN TÍCH CỘT trước** — nếu cột thay đổi cấu trúc thì không so sánh row-by-row được
- Bảng nhân sự/vai trò thường có merged cell → cần xem kỹ flag duplicate
- Bảng ma trận phân quyền: row bị struck = xóa vai trò; cell ✓ → ✗ struck = thu hẹp quyền
- Cột mới có highlight toàn bộ: thường là bổ sung chiều phân loại (địa lý, loại, cấp độ)
- Khi output dài: hỏi user muốn xem section nào → đặt `BRD_SECTION_FILTER` thu hẹp
- Tham chiếu `@references/table-extractor.py` để copy boilerplate chính xác
