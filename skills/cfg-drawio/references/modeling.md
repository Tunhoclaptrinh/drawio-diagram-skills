# Control-flow graphs (CFG) — quyết định mô hình và ký pháp

## Chốt abstraction

Một basic block có thể chứa nhiều câu lệnh tuần tự. Ghi rõ đang đếm block hay từng câu lệnh. Mẫu dùng nút tròn đánh số và T/F trên nhánh nhị phân; đây là profile trình bày, không phải mọi CFG đều bắt buộc dùng kiểu này.

Ánh xạ điều kiện ngắn mạch theo cách thực thi đã chọn: `a and b` có thể tách hai nút để thể hiện b không chạy khi a sai. Không dùng một nút điều kiện tổng rồi tuyên bố đã chứng minh condition coverage hoặc MC/DC.

Vòng lặp cần cạnh quay lại và đường đi khi không lặp. Xét return/break/continue và exception nếu chúng thuộc phạm vi. Không bịa lối ra cho một vòng lặp vô hạn; helper sẽ không tính CC theo profile common-exit khi có vùng không thể về exit.

## Đếm và diễn giải

Với đồ thị liên thông theo abstraction đã nêu, một entry và một common exit, `CC = E - N + 2`. Các nút đều phải tới được từ entry và có đường tới exit theo profile kiểm này. Với chỉ rẽ nhánh nhị phân, số predicate + 1 là đối chiếu, không thay thế việc đếm cạnh khi có switch/multiway.

Nhiều return có thể nối vào một synthetic exit nếu giải thích. Exception và đường bất khả thi cần ghi rõ phạm vi; không chọn dữ liệu giả để ép một đường bất khả thi chạy được. Basis paths không phải mọi execution path. Số CC của hình chưa chứng minh hình khớp mã hoặc bộ test đạt một mức coverage cụ thể.

## Quy trình kiểm

Đọc mã → đánh số block → nối cạnh theo chuyển điều khiển → lập bảng ánh xạ → đếm N/E → chọn đường khả thi và đầu vào → render/đọc lại. Kết quả thực thi và coverage tự động, nếu có, phải được ghi tách khỏi phép đếm đồ thị.
