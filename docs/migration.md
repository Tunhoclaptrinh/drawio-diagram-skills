# Chuyển sang sáu skill

| Trước | Bây giờ |
|---|---|
| drawio-diagrams cho use case | usecase-drawio |
| drawio-diagrams cho trạng thái | state-drawio |
| drawio-diagrams cho CFG | cfg-drawio |
| drawio-diagrams cho kiến trúc | architecture-drawio |
| uml-drawio cho sequence | sequence-drawio |
| bpmn-drawio | bpmn-drawio, bản rc.3 độc lập như trước |

Hai tên cũ được ngừng duy trì ở HEAD để không có nhiều skill tự nhận cùng một tác vụ. Các release cũ và lịch sử vẫn còn. Cập nhật prompt cấu hình sang tên trong bảng; gỡ thư mục skill cũ sau khi cài và thử bộ mới. Giữ bản sao cấu hình cục bộ trước khi thay nếu đã tự chỉnh.

Mỗi ZIP mới chứa toàn bộ công cụ cần thiết của bộ đó. Không còn lệnh `../bpmn-drawio/scripts/render_drawio.py`. Chỉ hạ tầng Python, Chrome và viewer draw.io là ở bên ngoài gói.
