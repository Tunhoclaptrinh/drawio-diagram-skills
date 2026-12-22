# architecture-drawio — Software architecture views

Phiên bản **0.1.0**. Đây là một bộ độc lập: cài riêng thư mục này là đủ để dùng mọi công cụ được mô tả. Không cần cài BPMN hoặc skill sơ đồ khác.

## Mục đích

Biểu đồ kiến trúc trình bày thành phần và quan hệ ở một mức nhìn đã chọn: context, component, dependency hoặc deployment. Một hình không tự chứng minh hệ thống đã triển khai, chịu tải hay có khả năng chịu lỗi.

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

Tải ZIP và SHA256 ở [Releases](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases), kiểm hash rồi giải nén giữ nguyên thư mục `architecture-drawio/`. Với Codex chép vào `~/.codex/skills/`; với Claude Code chép vào `~/.claude/skills/`. Không chép cả xưởng hoặc dự án môn học vào thư mục cài.

Cần Python 3.10+. Để render PNG/SVG/PDF: Chrome/Chromium và một checkout draw.io bên ngoài skill. Bản viewer đã dùng để kiểm là commit `17b367b91dbab91804f852645788d7ffb46dcb79`. Skill không tải vendor hay dependency khi chạy.

## Chạy ví dụ từ đầu tới cuối

Tại thư mục `architecture-drawio`:

```bash
mkdir -p output
python3 scripts/doctor.py --drawio-root PATH_TO_DRAWIO --output-dir output
python3 scripts/render_drawio.py assets/examples.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode plain
python3 scripts/inspect_drawio.py assets/examples.drawio --report output/checks.json
python3 -B -m unittest discover -s tests
```

Đổi `PATH_TO_DRAWIO` thành checkout thật. Với source archive không có Git metadata, dùng `--source-manifest` có commit và SHA256 viewer đúng. PDF vector cần `--text-mode plain --pdf`; chế độ plain làm phẳng HTML label trong bản render, không sửa nguồn draw.io. Mỗi trang xuất PNG, SVG, báo cáo `.render.json` và bản roundtrip; manifest ghi hash nguồn/công cụ/viewer.

## Hỏi agent

> Dùng $architecture-drawio với nguồn tôi cung cấp. Nêu phạm vi và giả định, vẽ bằng shape native, giao draw.io cùng ảnh, giải thích các lựa chọn và cho biết kiểm tra nào đã chạy.

## Rà trước khi bàn giao

- View đang mô tả logical component hay deployment?
- Mỗi cạnh có protocol/ý nghĩa rõ và khớp nguồn không?
- Ownership và consistency có bị diễn giải vượt bằng chứng không?
- Đã mở từng PNG ở cỡ đọc được và render lại sau sửa chưa?
- Đã tách giả định, phân tích và kết quả chạy thực tế chưa?

## Ví dụ có sẵn

Đọc [giải thích và ánh xạ](references/examples.md) cùng nguồn mẫu. Ảnh bên dưới sẽ có trong gói tải, không phụ thuộc link ngoài khi đọc offline.

### 01-01-synchronous-request

![01-01-synchronous-request](assets/previews/01-01-synchronous-request.png)

[SVG phóng lớn](assets/previews/01-01-synchronous-request.svg)

### 02-02-outbox-and-asynchronous-consumer

![02-02-outbox-and-asynchronous-consumer](assets/previews/02-02-outbox-and-asynchronous-consumer.png)

[SVG phóng lớn](assets/previews/02-02-outbox-and-asynchronous-consumer.svg)


## Phạm vi kiểm tra và xử lý lỗi

Helper kiểm cấu trúc/điều kiện đã mô tả; không chứng nhận đầy đủ chuẩn, nghiệp vụ hoặc hiệu năng. Nếu báo thiếu Chrome/viewer thì chạy doctor và bổ sung đúng đường dẫn, không coi XML parse thành công là đã render. Nếu đã sửa source mà dùng ảnh cũ, render lại trước khi đọc báo cáo. Nếu thêm hành vi không có nguồn, ghi thành đề xuất thay vì trình bày như đã có.

## Đóng gói riêng

```bash
python3 scripts/package_skill.py --output-dir output/package
```

Gói có README, hình, test và mọi module nội bộ cần chạy. Script đóng gói kiểm hash và chạy test từ ZIP đã giải nén trong thư mục tạm. Giấy phép [Apache-2.0](LICENSE), giữ [NOTICE](NOTICE) khi phân phối.
