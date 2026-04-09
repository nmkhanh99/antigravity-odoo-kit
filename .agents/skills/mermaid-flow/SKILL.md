---
name: mermaid-flow
description: Hiểu, vẽ mới và sửa Mermaid flowchart trong BRD/FRD Odoo — tuân thủ style guide màu sắc và pattern của dự án SPS (flowchart TD, 8 loại node màu, annotation transparent, multi-source diamond). Kích hoạt khi user nói "giải thích luồng", "vẽ mermaid", "sửa luồng", "thêm bước", "cập nhật flowchart", "mermaid bị lỗi", "so sánh luồng".
---

# Mermaid Flow Skill

## Goal
Xử lý Mermaid diagram trong BRD theo **3 chế độ**:
- **HIỂU** — Đọc và giải thích diagram bằng tiếng Việt
- **VẼ** — Tạo diagram mới từ mô tả nghiệp vụ, đúng style guide
- **SỬA** — Cập nhật diagram theo phản hồi/thay đổi BRD

Luôn tham chiếu `@references/style-guide.md` và `@references/patterns.md`.

## When to use
- "giải thích luồng mermaid", "đọc diagram", "luồng này có nghĩa gì"
- "vẽ luồng", "tạo mermaid", "diagram cho nghiệp vụ X"
- "sửa luồng", "thêm bước", "đổi actor", "cập nhật flowchart"
- "mermaid lỗi không render", "fix diagram"
- "so sánh luồng BRD với ảnh docx"

---

## Chế độ 1: HIỂU — Giải thích diagram

### Khi nào dùng
User hỏi "luồng này có nghĩa gì", paste diagram hoặc chỉ vào section BRD.

### Cách thực hiện

1. **Đọc diagram** (từ file BRD hoặc user paste)
2. **Xác định loại pattern**: linear / decision / multi-source / approval
3. **Mô tả theo cấu trúc**:

```
**Loại luồng**: [Linear / Multi-source / Approval / Decision]
**Actor tham gia**: [danh sách từ annotation nodes]

**Các bước chính**:
1. [Bước 1: mô tả + actor]
2. [Bước 2: ...]

**Điều kiện rẽ nhánh**:
- Diamond "{text}" → Nếu [A]: ... / Nếu [B]: ...

**Subprocess tham chiếu**: [link [["..."]] nào → module nào]

**Ngoài ERP** (dash border): [các bước xử lý thủ công]
```

4. Nếu cần so sánh với **ảnh docx** → gọi skill `analyze-docx-flows` để extract ảnh trước

---

## Chế độ 2: VẼ — Tạo diagram mới

### Khi nào dùng
User mô tả nghiệp vụ bằng lời → cần tạo Mermaid diagram.

### Quy trình

**Bước 1 — Thu thập thông tin** (hỏi nếu thiếu):
- Các bước theo thứ tự
- Actor của mỗi bước
- Điều kiện rẽ nhánh (Pass/Fail, Yes/No, loại A/B/C)
- Bước nào ngoài ERP (không tạo phiếu)
- Bước nào tham chiếu module khác

**Bước 2 — Chọn pattern** (từ `@references/patterns.md`):

| Pattern | Khi nào chọn |
|---------|-------------|
| Linear | Không có điều kiện, 1 luồng thẳng |
| Decision (QC pass/fail) | Có bước kiểm tra với 2 nhánh |
| Multi-source | Nhiều nguồn/loại đầu vào khác nhau |
| Approval | Phê duyệt nhiều cấp |
| Subprocess | Có bước link sang module khác |

**Bước 3 — Viết diagram** theo quy tắc:

```
1. Header: flowchart TD + Start node
2. Main flow nodes (đặt tên ID ngắn gọn, không dấu tiếng Việt)
3. Decision diamonds + labels
4. End node(s)
5. Annotation block (note nodes + transparent links)
6. Style block (áp dụng màu đúng theo loại node)
```

**Bước 4 — Kiểm tra trước khi xuất**:
- [ ] Mọi node ID duy nhất
- [ ] Label có ký tự đặc biệt → bọc `"..."`
- [ ] `linkStyle` index đúng (đếm từ 0)
- [ ] Số `note` node = số `step` node trong annotation
- [ ] Mọi `End` node có màu pink

**Bước 5 — Xuất vào BRD**
Thay thế hoặc thêm vào section `#### 2.2.1 Luồng tổng quát (Mermaid)` trong file BRD tương ứng.

---

## Chế độ 3: SỬA — Cập nhật diagram

### Khi nào dùng
Có thay đổi từ docx phản hồi → cần sửa diagram BRD hiện tại.

### Quy trình

**Bước 1 — Đọc diagram hiện tại** (từ BRD file)

**Bước 2 — Xác định loại thay đổi**:

| Loại thay đổi | Thao tác Mermaid |
|--------------|-----------------|
| Đổi tên actor | Sửa `note` node label + style giữ nguyên |
| Thêm bước | Thêm node + `-->` + style + note annotation |
| Bỏ bước | Xóa node + arrow + style + note tương ứng; cập nhật `linkStyle` index |
| Thêm nhánh rẽ | Thêm diamond + `-->|label|` cho từng nhánh |
| Thêm nguồn (multi-source) | Thêm `Source -->|"N. Nguồn mới"| NewPath` |
| Đổi từ in-ERP → ngoài ERP | Đổi style sang `#F5F5F5` + `stroke-dasharray:4` |
| Đổi từ step → subprocess | Đổi `["..."]` thành `[["..."]]` |

**Bước 3 — Cập nhật `linkStyle` sau khi thêm/xóa node**:
- Đếm lại tất cả `-->` theo thứ tự khai báo từ đầu diagram
- `linkStyle` của transparent links phải khớp index mới

**Bước 4 — Diff rõ ràng**: Trình bày thay đổi trước khi áp dụng:
```
Thay đổi: note2 "Đối tượng: Thủ kho" → "Đối tượng: Trưởng phòng Kho"
Lý do: C0 – PGĐ Nguyễn Thị Lựa – 2026-03-20
```

**Bước 5 — Apply vào BRD** bằng Edit tool (chỉ sửa block mermaid, không đụng phần khác)

---

## So sánh Mermaid BRD vs Ảnh docx

Khi cần so sánh 2 phiên bản luồng:

1. Đọc Mermaid từ BRD → liệt kê nodes + edges
2. Dùng `analyze-docx-flows` → đọc ảnh tương ứng → liệt kê bước từ ảnh
3. So sánh:

| Chiều | Mermaid BRD | Ảnh docx | Delta |
|-------|------------|----------|-------|
| Actor bước N | Thủ kho | Trưởng phòng Kho | `Sửa vai trò` |
| Bước mới | — | Bước X mới | `Thêm mới` |
| Bước bị bỏ | Bước Y | — | `Bỏ` |
| Thứ tự | A → B → C | A → C → B | `Restructure` |

## Constraints
- Luôn dùng `flowchart TD` (top-down) — không dùng `LR`, `BT`
- **KHÔNG** tự bịa actor hay tên bước — hỏi user nếu thiếu
- Annotation transparent link **bắt buộc** khi có note nodes
- Theo `doc-no-inference`: nếu diagram docx và BRD mâu thuẫn → báo cáo, không tự chọn
- Khi sửa file BRD: chỉ sửa block ` ```mermaid ... ``` `, không đụng bảng và text xung quanh

## Best practices
- Với diagram > 15 nodes: hỏi user có muốn tách thành 2 sub-diagram không
- Luôn comment phân vùng `%% ── Nhánh X: tên ──` cho multi-source
- `note00` anchor node luôn cần, dù chỉ có 1 note
- Sau khi viết xong, đọc lại 1 lần để check linkStyle index trước khi xuất
- Tham chiếu `@references/style-guide.md` cho màu sắc chính xác
- Tham chiếu `@references/patterns.md` cho boilerplate từng loại luồng
