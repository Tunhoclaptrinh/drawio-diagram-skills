# UML sequence / BCE — quyết định mô hình và ký pháp

## Lập tương tác

Chốt một scenario, actor khởi phát và participant từ nguồn. Dùng call/reply theo đường thực tế, qua gateway/UI khi hệ thống có các thành phần đó. Không thêm database hoặc broker chỉ để đủ tầng.

Trong bộ này: mũi tên kín nét liền cho call đồng bộ, mũi tên mở nét liền cho message bất đồng bộ, mũi tên mở nét đứt cho reply. Lifeline, message và activation là UML; BCE là stereotype phân tích. Hình broker queue là cách trình bày công cụ, không được quảng bá như ký pháp UML chuẩn cho mọi broker.

`alt` có các operand có guard; `opt` là phần tùy chọn; `loop` phải nói điều kiện/số lần nếu nguồn biết. Trình builder là một DSL nhỏ, không phải parser hoàn chỉnh của Mermaid hay UML. Activation được suy diễn; phải đọc lại trong các alternative và callback.

## Định dạng nguồn

Hỗ trợ `participant ID as Label <<kind>>`, `A->>B: call`, `B-->>A: reply`, `A-)B: async`, `Note over A,B: text`, `alt/else/end`, `opt/end`, `loop/end`, `%% title: ...`. Kinds: actor, external, boundary, gateway, control, entity, database, queue. Không hỗ trợ `activate/deactivate`, `par`, `break`, `ref`, create/destroy hay timing constraints trong builder hiện tại; nếu nguồn cần, dựng draw.io thủ công và giải thích lựa chọn thay vì lặng lẽ bỏ qua.

Participant chưa khai báo, trùng ID, else sai chỗ và fragment chưa đóng phải bị từ chối. Kết quả overlap dựa trên hình học của ảnh; không kiểm chứng đúng thứ tự nghiệp vụ hoặc mọi UML constraint. Nó kiểm hash nguồn/SVG để không dùng một preview cũ cho hình đã sửa.
