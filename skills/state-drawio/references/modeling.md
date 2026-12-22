# UML state / derived-state views — quyết định mô hình và ký pháp

## Hai trường hợp cần tách

- Lifecycle: trạng thái được lưu hoặc quản lý như một phần vòng đời của đối tượng.
- Projection: trạng thái được tính lại từ lịch sử sự kiện. Không vì vẽ S0/S1 mà kết luận engine giữ một state machine bên trong.

## Ký pháp và điều kiện

Nhãn chuyển tiếp có dạng `event [guard] / effect` khi đủ thông tin. State thường là tình trạng ổn định; action là việc xảy ra lúc chuyển. Initial marker chỉ dùng khi biết điểm bắt đầu; final state chỉ dùng khi vòng đời trong phạm vi thật sự kết thúc. Không thêm marker để trang trí một projection có thể nhận lịch sử đã tồn tại.

Self-transition có thể thực hiện exit/entry của state; internal transition không có cùng ý nghĩa. Nếu mô hình chỉ gom trạng thái nhị phân, nói rõ đây là abstraction, không suy diễn toàn bộ UML execution semantics từ một self-loop.

Với nghiệp vụ cần quyết định xác định, rà guard của cùng một event để tránh chồng lấn hoặc bỏ sót miền đầu vào. Chuyển không hợp lệ cần một kỳ vọng rõ: bị từ chối, bỏ qua hay ghi nhận lỗi. Không coi HTTP 200/403 là state của thực thể.

## Rà với dữ liệu và test

Gắn mỗi transition với trạng thái trước, event, guard, trạng thái sau và effect. Tách một ca predicate đơn lẻ khỏi một chuỗi sự kiện liên tiếp. Với event history, kiểm cả event sai tham chiếu, sai thứ tự, trùng lặp và quyền xử lý khi nguồn quy định chúng. Không tự thêm luật concurrency hay ngày giờ nếu chưa có yêu cầu.
