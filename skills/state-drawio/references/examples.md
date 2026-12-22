# Ví dụ và ánh xạ

Các ví dụ dưới đây là tình huống minh họa độc lập, không phải minh chứng thực thi một dự án. Mở `assets/examples.drawio` trong thư mục skill.

## Trang 1 — lifecycle đơn hàng

Giả định: tạo đơn → xác nhận → gửi hàng → giao xong. Hủy được trước khi gửi; Delivered và Cancelled kết thúc vòng đời đã chọn. Đây là mô hình tối giản, chưa có hoàn hàng hoặc giao thất bại.

| State trước | Event | State sau |
|---|---|---|
| Created | confirm [valid] | Confirmed |
| Confirmed | dispatch | Shipped |
| Shipped | deliver | Delivered |
| Created/Confirmed | cancel [chưa gửi] | Cancelled |

## Trang 2 — projection tranh chấp

`No open disputes` và `One or more open disputes` mô tả kết quả tính từ lịch sử. Một lần mở hợp lệ làm S0 → S1; chỉ đóng tranh chấp mở cuối cùng mới làm S1 → S0. Mở thêm hoặc đóng một tranh chấp chưa phải cuối cùng giữ S1. Event không hợp lệ không làm projection thay đổi.

Ví dụ chuỗi: lịch sử rỗng → mở D1 → mở D2 → đóng D1 → đóng D2, cho S0 → S1 → S1 → S1 → S0. Chưa mô tả mọi kiểm tra API, quyền và thời gian. Không dùng ví dụ này làm bằng chứng một engine cụ thể đã chạy đúng.
