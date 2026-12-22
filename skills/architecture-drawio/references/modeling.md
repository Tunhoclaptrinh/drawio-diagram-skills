# Software architecture views — quyết định mô hình và ký pháp

## Chọn view và phạm vi

Nêu đối tượng đọc cần hiểu gì. Context tập trung hệ thống và bên ngoài; component mô tả thành phần logic; deployment mô tả process/node và nơi chạy. Không dùng boundary “máy chủ” khi nguồn chỉ cho biết module logic.

Mỗi node có vai trò và mỗi cạnh có nghĩa. Ghi HTTP/gRPC, event, data access hay dependency thay vì một mũi tên “gọi” dùng cho mọi thứ. Request/reply có thể gộp nếu chú thích; async event không được vẽ như một lời gọi trả về kết quả ngay.

Database nên gắn với chủ sở hữu. Nếu service cần dữ liệu của service khác, hình phải phản ánh cơ chế có trong nguồn: API, event hoặc read model; không tự vẽ service đọc mọi database. Dùng chung PostgreSQL server không đồng nghĩa dùng chung quyền sở hữu schema/data.

## Tương tác bất đồng bộ

Outbox là một lựa chọn thiết kế cần có bằng chứng hoặc được ghi là đề xuất. Ghi rõ local transaction lưu business data và outbox, relay publish và consumer xử lý. At-least-once có thể giao trùng; deduplication/idempotency không tự sinh ra chỉ vì có broker. Không ghi exactly-once nếu chưa xác định được phạm vi/điều kiện.

Không suy diễn microservices luôn nhanh hơn monolith. Quyết định kiến trúc cần mô tả lợi ích và chi phí theo yêu cầu: ranh giới triển khai, ownership, độ trễ mạng, consistency, vận hành và observability.

## Rà theo code

Chốt phiên bản và môi trường; đối chiếu gateway/routes, client calls, Compose/deployment config, schema và publisher/consumer. Ghi chỗ chỉ là giả định/đề xuất. Một view runtime phải có nguồn quan sát tương ứng, không dùng hình static làm kết quả health check.
