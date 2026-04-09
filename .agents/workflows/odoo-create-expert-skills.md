---
description: Tạo các skill Odoo 19 chuyên sâu (expert) theo đúng format Google Antigravity và Odoo 19 best practices (models, views, XML, security, wizards, inheritance, computed fields, constraints, etc.).   Skill mới sẽ được enrich bằng cách đọc source code thự
---

# Odoo 19 Expert Skills Creator

## Description
Tạo các skill Odoo 19 chuyên sâu (expert) theo đúng format Google Antigravity và Odoo 19 best practices (models, views, XML, security, wizards, inheritance, computed fields, constraints, etc.).  
Skill mới sẽ được enrich bằng cách đọc source code thực tế của dự án.

## Steps
1. Act as **@meta-engineer** (chỉ dùng agent này để tuân thủ Rule bảo vệ).
2. Thu thập thông tin từ user:
   - Tên skill (snake-case, ví dụ: odoo-model-expert, odoo-xml-view-generator, odoo-wizard-expert)
   - Loại skill: Model, View/XML, Wizard, Security, Report, Inheritance, Controller, JS/Owl, hoặc General Odoo Dev
   - Mô tả ngắn gọn (nếu có)
   - Module/path liên quan trong dự án (nếu muốn enrich từ source code thực tế)
3. **Deep Analysis**:
   - Đọc source code Odoo 19 trong dự án (addons/, models/, views/, wizard/, security/, manifest.py, etc.) để lấy best practices hiện tại.
   - Tham khảo Odoo 19 Coding Guidelines: file naming, directory structure (models/, views/, wizard/, report/, tests/), inheritance, security (ir.model.access, record rules), ORM best practices.
4. Gọi skill `antigravity-skill-engineer --create <skill_name> --desc "<mô tả chi tiết>"` để tạo thư mục skill mới.
5. Enrich nội dung SKILL.md:
   - Thêm **Goal**: Hỗ trợ phát triển Odoo 19 theo chuẩn.
   - **When to use this skill**: Khi cần tạo model, view, wizard, security rule, etc.
   - **Instructions**: Step-by-step rõ ràng, bao gồm:
     - Tạo model kế thừa models.Model hoặc TransientModel
     - Định nghĩa fields, computed fields, onchanges, constraints
     - XML views (form, tree, kanban), actions, menus
     - Security: ir.model.access.csv, record rules
     - Wizard structure (wizard/ folder)
     - Best practices Odoo 19: naming, inheritance, performance, multi-company
   - Thêm **Constraints** và **Best practices** theo Odoo official guidelines.
6. (Tùy chọn) Tạo thêm resources/ (template model, XML mẫu) và examples/ (few-shot từ source dự án).
7. Tạo report:
   - Skill mới đã tạo
   - Cấu trúc thư mục
   - Các best practices Odoo 19 đã áp dụng
   - Gợi ý skill tiếp theo (ví dụ: odoo-security-expert, odoo-report-expert)
8. Pause và hỏi user approve:
   “Skill đã được tạo và enrich cho Odoo 19.  
   Reply: approve | approve-and-test | edit-suggestions | cancel”

**Note**: Luôn tuân thủ nghiêm ngặt Rule protect-base-meta-skills và protect-meta-engineer-agent. Không chạm vào 3 base skills.