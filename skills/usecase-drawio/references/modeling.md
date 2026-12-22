# UML use case — quyết định mô hình và ký pháp

## Xác định mô hình trước khi vẽ

1. Chốt hệ thống đang xét và mục tiêu nghiệp vụ. Một thành phần nằm trong hệ thống không đồng thời là actor bên ngoài của chính phạm vi đó.
2. Actor là vai trò tương tác, không phải từng người dùng hoặc bảng dữ liệu. Dịch vụ bên ngoài có thể là actor nếu nó thực sự tham gia kịch bản.
3. Đặt tên use case bằng động từ và đối tượng, gắn với kết quả quan sát được. Đăng nhập có thể là tiền điều kiện; không bắt mọi use case include đăng nhập.
4. Dùng association để nối actor tham gia tới use case. Đường không hướng thường đủ; mũi tên association không mô tả thứ tự chạy.
5. `include`: base → use case được dùng lại, nét đứt, đầu mũi tên mở, nhãn `«include»`. Hành vi được bao gồm là phần bắt buộc trong ngữ cảnh đã nêu.
6. `extend`: phần mở rộng → base, nhãn `«extend»`, điều kiện và điểm mở rộng được mô tả trong đặc tả. Base phải có ý nghĩa khi không có phần mở rộng.
7. Generalization hướng từ phần chuyên biệt tới phần tổng quát bằng tam giác rỗng. Chỉ dùng khi có quan hệ kế thừa hành vi/vai trò; không thay cho quan hệ trình tự.
8. Actor đứng ngoài boundary, use case đứng trong; tránh vẽ đường đi xuyên một use case không liên quan.

## Rà soát theo nguồn

Lập bảng actor → mục tiêu → use case → tài liệu/đoạn yêu cầu. Kiểm từng include/extend theo câu hỏi bắt buộc hay tùy chọn, hướng dependency và điều kiện. Hình đẹp không chứng minh lựa chọn quan hệ đúng. Helper chỉ kiểm XML, ID và đầu nối, không chứng nhận UML semantics.
