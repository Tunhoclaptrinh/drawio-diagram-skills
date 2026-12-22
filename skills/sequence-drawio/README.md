# sequence-drawio — UML sequence / BCE

Phiên bản **0.1.0**. Đây là một bộ độc lập: cài riêng thư mục này là đủ để dùng mọi công cụ được mô tả. Không cần cài BPMN hoặc skill sơ đồ khác.

## Mục đích

Sequence diagram mô tả các bên tham gia và thứ tự thông điệp của một tương tác. Thời gian đi từ trên xuống dưới; khoảng cách giữa các message không phải thời gian đo được nếu chưa có thang đo.

## Cấu trúc bộ

| Mục | Vai trò |
|---|---|
| [SKILL.md](SKILL.md) | Điểm vào cho AI agent, quy trình tạo và kiểm |
| [Quy tắc mô hình](references/modeling.md) | Lựa chọn ký pháp, abstraction và lỗi cần tránh |
| [Giải thích ví dụ](references/examples.md) | Giả định, quan hệ và ánh xạ từng ví dụ |
| [Nguồn mẫu](assets/examples.drawio) | Nhiều trang draw.io chỉnh sửa được |
| `assets/previews/` | PNG/SVG của từng trang, đọc offline |
| `scripts/` | Công cụ kiểm và xuất ảnh riêng của bộ |
| `tests/` | Kiểm tra tự động của chính bộ này |

## Cài riêng một bộ

Tải ZIP và SHA256 ở [Releases](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases), kiểm hash rồi giải nén giữ nguyên thư mục `sequence-drawio/`. Với Codex chép vào `~/.codex/skills/`; với Claude Code chép vào `~/.claude/skills/`. Không chép cả xưởng hoặc dự án môn học vào thư mục cài.

Cần Python 3.10+. Để render PNG/SVG/PDF: Chrome/Chromium và một checkout draw.io bên ngoài skill. Bản viewer đã dùng để kiểm là commit `17b367b91dbab91804f852645788d7ffb46dcb79`. Skill không tải vendor hay dependency khi chạy.

## Chạy ví dụ từ đầu tới cuối

Tại thư mục `sequence-drawio`:

```bash
mkdir -p output
python3 scripts/doctor.py --drawio-root PATH_TO_DRAWIO --output-dir output
python3 scripts/sequence_builder.py assets/example-borrow.seq assets/order-alternatives.seq assets/asynchronous-delivery.seq -o output/example.drawio
python3 scripts/render_drawio.py output/example.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode preserve
python3 scripts/check_overlap.py output/example.drawio output/preview
python3 -B -m unittest discover -s tests
```

Đổi `PATH_TO_DRAWIO` thành checkout thật. Với source archive không có Git metadata, dùng `--source-manifest` có commit và SHA256 viewer đúng. PDF vector cần `--text-mode plain --pdf`; chế độ plain làm phẳng HTML label trong bản render, không sửa nguồn draw.io. Mỗi trang xuất PNG, SVG, báo cáo `.render.json` và bản roundtrip; manifest ghi hash nguồn/công cụ/viewer.

## Hỏi agent

> Dùng $sequence-drawio với nguồn tôi cung cấp. Nêu phạm vi và giả định, vẽ bằng shape native, giao draw.io cùng ảnh, giải thích các lựa chọn và cho biết kiểm tra nào đã chạy.

## Rà trước khi bàn giao

- Participant và call/reply đã khớp code/scenario chưa?
- Alt/opt/loop có guard và nội dung đúng ý nghĩa không?
- Activation và reply trong mọi operand có hợp lý sau render không?
- Đã mở từng PNG ở cỡ đọc được và render lại sau sửa chưa?
- Đã tách giả định, phân tích và kết quả chạy thực tế chưa?

## Ví dụ có sẵn

Đọc [giải thích và ánh xạ](references/examples.md) cùng nguồn mẫu. Ảnh bên dưới sẽ có trong gói tải, không phụ thuộc link ngoài khi đọc offline.

### 01-01-lookup-and-result

![01-01-lookup-and-result](assets/previews/01-01-lookup-and-result.png)

[SVG phóng lớn](assets/previews/01-01-lookup-and-result.svg)

### 02-02-alternatives-and-a-shared-reply

![02-02-alternatives-and-a-shared-reply](assets/previews/02-02-alternatives-and-a-shared-reply.png)

[SVG phóng lớn](assets/previews/02-02-alternatives-and-a-shared-reply.svg)

### 03-03-asynchronous-delivery-and-deduplication

![03-03-asynchronous-delivery-and-deduplication](assets/previews/03-03-asynchronous-delivery-and-deduplication.png)

[SVG phóng lớn](assets/previews/03-03-asynchronous-delivery-and-deduplication.svg)


## Phạm vi kiểm tra và xử lý lỗi

Helper kiểm cấu trúc/điều kiện đã mô tả; không chứng nhận đầy đủ chuẩn, nghiệp vụ hoặc hiệu năng. Nếu báo thiếu Chrome/viewer thì chạy doctor và bổ sung đúng đường dẫn, không coi XML parse thành công là đã render. Nếu đã sửa source mà dùng ảnh cũ, render lại trước khi đọc báo cáo. Nếu thêm hành vi không có nguồn, ghi thành đề xuất thay vì trình bày như đã có.

## Đóng gói riêng

```bash
python3 scripts/package_skill.py --output-dir output/package
```

Gói có README, hình, test và mọi module nội bộ cần chạy. Script đóng gói kiểm hash và chạy test từ ZIP đã giải nén trong thư mục tạm. Giấy phép [Apache-2.0](LICENSE), giữ [NOTICE](NOTICE) khi phân phối.
