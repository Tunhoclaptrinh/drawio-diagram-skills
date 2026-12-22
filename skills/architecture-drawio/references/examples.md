# Ví dụ và ánh xạ

Các ví dụ dưới đây là tình huống minh họa độc lập, không phải minh chứng thực thi một dự án. Mở `assets/examples.drawio` trong thư mục skill.

## Trang 1 — request đồng bộ

Giả định: Web → gateway qua HTTPS, gateway → Orders service qua HTTP, Orders service đọc/ghi database của nó qua SQL. Phản hồi bị lược để hình gọn. Đây là view dependency logic, không xác nhận số máy hoặc đường đi traffic thật.

## Trang 2 — outbox và consumer

Giả định minh họa: Orders lưu order và outbox trong một local transaction; relay đọc event pending, publish OrderCreated; broker giao event tới Notifications. Notifications lưu trạng thái xử lý/event ID ở database mình sở hữu để xử lý giao trùng theo thiết kế đã nêu.

| Cạnh | Ý nghĩa |
|---|---|
| Orders service → Orders DB + outbox | Lưu business data và event cùng transaction cục bộ |
| DB + outbox → relay | Data flow của các event pending; không phải DB tự gọi relay |
| relay → broker → consumer | Event bất đồng bộ, có thể giao lại |
| consumer → Notifications DB | Ghi kết quả và dữ liệu dùng cho deduplication |

Hình không mô tả transaction phân tán, lịch retry cụ thể hay bằng chứng email đã gửi. Những nội dung đó cần mô hình/kiểm tra bổ sung khi được yêu cầu.
