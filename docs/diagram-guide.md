# Chọn skill và dùng bộ mẫu

| Cần vẽ | Skill | Điểm bắt đầu |
|---|---|---|
| Quy trình nghiệp vụ BPMN | `bpmn-drawio` | [Hướng dẫn BPMN](user-guide.md) |
| Use case, trạng thái, CFG, kiến trúc | `drawio-diagrams` | [Hướng dẫn và bốn ảnh mẫu](../skills/drawio-diagrams/README.md) |
| UML sequence | `uml-drawio` | [Hướng dẫn và ảnh sequence](../skills/uml-drawio/README.md) |

Tên `uml-drawio` được giữ cho tương thích; phạm vi hiện tại chỉ là sequence. Đây không phải một skill bao trùm mọi biểu đồ UML.

## Cài đặt

Tải ZIP cùng SHA256 tại [Releases](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases), đối chiếu hash rồi giải nén giữ thư mục tên skill. Với Codex, chép vào `~/.codex/skills/`; với Claude Code, chép vào `~/.claude/skills/`. Không chép cả repo, `examples/`, `docs/` hay một dự án môn học vào thư mục cài skill.

Công cụ kiểm cấu trúc/CFG và builder dùng Python 3.10+ cùng thư viện chuẩn. Xuất ảnh cần Chrome/Chromium và checkout draw.io ngoài repo. Hai skill mới dùng renderer của BPMN khi cần; bộ BPMN đã phát hành có báo cáo source/SVG hash để sequence kiểm ảnh cũ. Phần chữ và ảnh trong ZIP có thể đọc offline mà không cần renderer.

## Yêu cầu mẫu

- `$drawio-diagrams`: “Vẽ use case cho phạm vi được mô tả, chỉ thêm include/extend khi có căn cứ; giao draw.io và PNG.”
- `$drawio-diagrams`: “Vẽ CFG của hàm này bằng nút tròn đánh số, T/F và bảng ánh xạ mã; tính CC theo đúng đồ thị.”
- `$uml-drawio`: “Vẽ sequence của luồng này, giữ lời gọi và phản hồi theo mã; chỉ rõ các giả định và kiểm ảnh sau xuất.”
- `$bpmn-drawio`: “Vẽ BPMN từ quy trình này, phân rõ người chịu trách nhiệm, sự kiện và ngoại lệ; giao bản thường/màu cùng ảnh.”

Đọc ảnh chỉ để hiểu mẫu; luôn đối chiếu nguồn của bài hiện tại. Mẫu không phải bằng chứng hệ thống đã chạy hay nghiệp vụ đã được kiểm chứng.
