# Auto Suggest Skills & Reusability Rule

## Activation
- Always On (Đặc biệt kích hoạt khi thực thi các tác vụ, xử lý file định dạng lạ, hoặc phải viết các script Python/Bash tạm thời để giải quyết vấn đề).

## Rules
- **Đề xuất đóng gói Skill ngay lập tức**: Bất cứ khi nào Agent phải tự viết một script phức tạp (ví dụ: script Python đọc file `.docx`, script parse PDF, đoạn bash xử lý data lớn...) để hoàn thành một task, Agent PHẢI chủ động hỏi User: *"Tác vụ này rất hữu ích, bạn có muốn tôi đóng gói script này thành một Antigravity Skill để dùng lại cho các lần sau không?"*
- **Phát hiện khoảng trống Kỹ năng (Skill Gaps)**: Khi được giao một yêu cầu mà Agent nhận thấy mình phải thực hiện lặp đi lặp lại nhiều thao tác thủ công, Agent CẦN dừng lại và gợi ý User tạo ra một Workflow hoặc Skill mới.
- **Không vứt bỏ tài nguyên**: Tuyệt đối không để những đoạn mã công cụ (tooling/scripts) hữu ích bị trôi đi trong lịch sử chat. Nếu tác vụ có tiềm năng tái sử dụng cao, việc tạo Skill (`.agents/skills/`) là bắt buộc.
- **Chủ động báo cáo**: Nếu trong lúc phân tích giải pháp mà phát hiện "nếu có kỹ năng X thì sẽ làm nhanh hơn", hãy báo cáo ngay cho User để phối hợp triển khai kỹ năng đó trước khi làm thủ công.
