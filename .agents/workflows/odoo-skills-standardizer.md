---
description: Workflow tự động phân tích sâu, chuẩn hóa và enrich skills theo đúng format Google Antigravity.   Hỗ trợ đưa path cụ thể (single file, folder, hoặc nhiều path cách nhau bằng space). Ưu tiên Odoo 19 best practices bằng cách đọc trực tiếp source code d
---

# Odoo 19 Skills Standardizer (Deep File Analysis)

## Description
Workflow tự động phân tích sâu, chuẩn hóa và enrich skills theo đúng format Google Antigravity.  
Hỗ trợ đưa path cụ thể (single file, folder, hoặc nhiều path cách nhau bằng space). Ưu tiên Odoo 19 best practices bằng cách đọc trực tiếp source code dự án.

## Steps
1. Act as **@meta-engineer** (chỉ dùng agent này để tuân thủ Rule bảo vệ).
2. Tạo backup an toàn:  
   `cp -r .agents/skills .agents/backup/skills-backup-$(date +%Y%m%d-%H%M)`
3. Extract paths từ command:  
   - Nếu user gõ `/odoo-skills-standardizer <path1> <path2> ...` → chỉ xử lý các path đó.  
   - Nếu không có path → scan toàn bộ `.agents/skills/`.
4. **Deep File Analysis** (phần được cải thiện mạnh):  
   - Với mỗi SKILL.md: parse frontmatter, kiểm tra 7 tiêu chí chất lượng (Goal, When to use, Instructions, Constraints, Best practices, progressive disclosure, Odoo keywords).  
   - Tính score 7/7 theo checklist chính thức.  
   - Nếu skill Odoo-related → tự động đọc source code liên quan trong dự án (models/, views/, xml/, security/, manifest.py) để enrich best practices Odoo 19.
5. Phân loại:  
   - Skill tốt (giữ nguyên)  
   - Skill cần cải tiến (đề xuất thay đổi cụ thể)  
   - Skill thừa / duplicate  
   - Skill mới gợi ý cho Odoo 19
6. Dry-run hoặc thực thi:  
   - Nếu user thêm `--dry-run` → chỉ tạo report, không sửa.  
   - Gọi `antigravity-skill-engineer --review` và `--improve` cho từng skill cần fix.
7. Tạo report chi tiết (Markdown table + diff trước/sau + score):
   - Danh sách skill đã phân tích  
   - Score trước/sau  
   - Gợi ý cụ thể  
   - Skill thừa đề xuất archive
8. Pause và hỏi user approve **từng skill** hoặc toàn bộ:  
   “Report sẵn sàng. Reply:  
   - approve-all  
   - approve <skill-name1> <skill-name2>  
   - dry-run-only  
   - skip <skill-name>”
9. Nếu approve → thực hiện thay đổi và thông báo “Skills đã được chuẩn hóa + enrich cho Odoo 19”.

**Note**: Luôn tuân thủ nghiêm ngặt Rule protect-base-meta-skills và protect-meta-engineer-agent. Không chạm vào 3 base skills.