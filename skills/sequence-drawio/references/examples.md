# Ví dụ và ánh xạ

Các ví dụ dưới đây là tình huống minh họa độc lập, không phải minh chứng thực thi một dự án. Mở `assets/examples.drawio` trong thư mục skill.

## Ba ví dụ

1. `example-borrow.seq`: tra cứu đồng bộ Reader → Web → Catalog → DB và reply quay lại đúng đường. Không có khẳng định đã thực thi thư viện thật.
2. `order-alternatives.seq`: kiểm khả dụng trước khi lưu; alt available/unavailable có hành vi riêng, sau đó một reply chung trả kết quả. Đây là scenario minh họa, chưa quyết định cơ chế khóa/đặt trước chống race của hệ thống sản xuất.
3. `asynchronous-delivery.seq`: relay publish, broker giao lại trong loop, consumer kiểm processed ID, xử lý mới hoặc bỏ qua duplicate rồi ack. Không mặc định giả định gửi event bảo đảm exactly-once.

Các participant và message là yêu cầu giả định đã nêu trong ví dụ. Nếu dùng với mã thật, thay bằng tên/luồng có thể đối chiếu. Activation trong kết quả vẫn cần rà tay; không suy ra thời gian xử lý từ khoảng cách pixel.
