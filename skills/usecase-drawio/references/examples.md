# Ví dụ và ánh xạ

Các ví dụ dưới đây là tình huống minh họa độc lập, không phải minh chứng thực thi một dự án. Mở `assets/examples.drawio` trong thư mục skill.

## Trang 1 — mục tiêu khách hàng

Giả định: cửa hàng cung cấp tra cứu, đặt hàng và theo dõi đơn. Actor Customer tương tác với ba mục tiêu độc lập; người dùng đã đáp ứng điều kiện xác thực cần thiết của từng mục tiêu. Không giả định có cổng thanh toán hay thêm include đăng nhập.

| Nguồn giả định | Phần tử |
|---|---|
| Khách tra cứu sản phẩm | Browse catalog |
| Khách gửi yêu cầu mua | Place order |
| Khách tra cứu tiến độ | Track order |

## Trang 2 — include và extend

Giả định: đặt chỗ luôn kiểm tra chỗ trống; áp voucher là tùy chọn tại bước tính giá; khách có thể hủy theo quy định riêng. `Book seats → Check availability` là include. `Apply voucher → Book seats` là extend với điều kiện `[voucher supplied]`; điểm mở rộng là tính giá, được nêu ở đây thay vì nhét vào oval.

Nếu yêu cầu đổi thành voucher luôn bắt buộc, phải phân tích lại use case trước khi đổi mũi tên. Đây là giả định luyện mô hình, không phải hành vi của một project đang chạy.
