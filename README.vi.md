# drawio-diagram-skills

[![CI](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/actions/workflows/ci.yml) · [Demo gallery](https://tunhoclaptrinh.github.io/drawio-diagram-skills/) · [Releases](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases) · [English](README.md) / [Tiếng Việt](README.vi.md)

Sáu bộ skill draw.io độc lập. Cài riêng một thư mục: hướng dẫn, nguồn ví dụ, ảnh PNG/SVG, renderer, bộ kiểm, test và công cụ đóng gói đều ở trong bộ đó. Không bộ nào import hoặc gọi script của skill khác.

## Chọn đúng bộ / Choose a package

| Skill | Phạm vi / Scope | Version |
|---|---|---|
| [bpmn-drawio](skills/bpmn-drawio/README.md) | BPMN process / collaboration | [`1.0.0-rc.3`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/bpmn-drawio-v1.0.0-rc.3) |
| [usecase-drawio](skills/usecase-drawio/README.md) | UML use case | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/usecase-drawio-v0.1.0) |
| [state-drawio](skills/state-drawio/README.md) | Trạng thái / projection | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/state-drawio-v0.1.0) |
| [cfg-drawio](skills/cfg-drawio/README.md) | Control-flow graph (CFG) | [`0.1.1`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/cfg-drawio-v0.1.1) |
| [architecture-drawio](skills/architecture-drawio/README.md) | Kiến trúc phần mềm | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/architecture-drawio-v0.1.0) |
| [sequence-drawio](skills/sequence-drawio/README.md) | UML sequence / BCE | [`0.1.0`](https://github.com/Tunhoclaptrinh/drawio-diagram-skills/releases/tag/sequence-drawio-v0.1.0) |

Xưởng này quản lý nguồn và phát hành chung; nó không phải dependency lúc dùng một skill. Mỗi thư mục có README riêng giải thích mô hình, cài đặt, CLI, ví dụ, giả định, lỗi thường gặp và giới hạn.

## Cài một bộ / Install one

1. Tải ZIP cùng SHA256 của đúng skill ở **Releases**, đối chiếu hash và giải nén.
2. Chép thư mục tên skill vào `~/.codex/skills/` (Codex) hoặc `~/.claude/skills/` (Claude Code).
3. Đọc README trong chính thư mục đó. Không cần cài năm skill còn lại hay clone cả repo.

Ví dụ: `$cfg-drawio` để lập CFG từ mã, `$usecase-drawio` để mô hình mục tiêu actor, `$sequence-drawio` để mô tả một tương tác. Tên và phạm vi có chủ đích; CFG không phải state machine, sequence không phải BPMN.

## Ví dụ và công cụ / Examples and tools

- Use case: mục tiêu khách hàng; include/extend có điều kiện và hướng dependency.
- State: lifecycle đơn hàng; projection tranh chấp tính từ lịch sử.
- CFG: if/else, vòng lặp và short-circuit, kèm ánh xạ mã và CC theo abstraction.
- Architecture: request đồng bộ; outbox, event và ownership dữ liệu.
- Sequence: request/reply, alt, loop và giao lại event có deduplication.
- BPMN: normal/color cho cùng một mô hình, các pattern nâng cao và phạm vi kiểm rõ ràng.

Tất cả là ví dụ minh họa, không phải minh chứng thực thi của một project. Hình dùng shape native của draw.io, nguồn chỉnh sửa được và ảnh đã render thật. [Chọn skill và CLI](docs/diagram-guide.md) · [Chuyển từ tên cũ](docs/migration.md) · [Hướng dẫn riêng BPMN](docs/user-guide.md).

## Yêu cầu hạ tầng / Requirements

Python 3.10+, thư viện chuẩn. Render cần Chrome/Chromium và checkout draw.io bên ngoài; viewer đã kiểm ở commit `17b367b91dbab91804f852645788d7ffb46dcb79`. Không đóng kèm vendor, không cần Docker/Node, không tự tải phần mềm. Mỗi bộ có `scripts/doctor.py` để kiểm đường dẫn và provenance.

## Kiểm và đóng gói / Checks and packages

Trong một thư mục skill bất kỳ:

```bash
python3 -B -m unittest discover -s tests
python3 scripts/package_skill.py --output-dir output/package
# Optional: actual rendering from the isolated ZIP extraction:
python3 scripts/package_skill.py --output-dir output/package --drawio-root PATH_TO_DRAWIO
```

Trong xưởng, `python3 tools/package_skills.py --output-dir dist` chỉ điều phối sáu công cụ đóng gói độc lập. Mỗi ZIP được giải nén vào thư mục tạm chứa đúng một skill; test chạy từ đó. CI thử Python 3.10/3.12/3.14 và có job render riêng. Gói reproducible có MANIFEST hash từng file và SHA256 của ZIP.

## Phạm vi và bảo trì / Limits and maintenance

Bộ kiểm tìm lỗi trong phạm vi đã mô tả; không chứng nhận toàn bộ UML/BPMN, nghiệp vụ, process soundness, coverage của chương trình hay hiệu năng. Đối chiếu nguồn và đọc ảnh vẫn bắt buộc khi bàn giao. Activation sequence được suy diễn, cần rà tay trong các nhánh.

Renderer trung tính có bản sao được đóng trong từng bộ để giữ tính độc lập; khi sửa renderer, phải cập nhật và kiểm cả năm bộ liên quan. Đây là quyết định đóng gói, không phải liên kết runtime giữa các skill.

[Contributing](CONTRIBUTING.md) · [Releasing](RELEASING.md) · [Changelog](CHANGELOG.md). [Apache-2.0](LICENSE); giữ LICENSE/NOTICE. Không được OMG/JGraph/Bizagi bảo trợ. BPMN rc.3 vẫn là pre-release; Linux đã được kiểm, Windows/macOS chưa được xác nhận đầy đủ.

## Website tài liệu

Trang chủ là catalog gọn; mỗi skill có trang riêng để cài đặt, đọc ví dụ và tải nguồn. Sổ tay BPMN được tách riêng. Ảnh/SVG/draw.io dùng tên theo hash, được phục vụ cùng site để tránh cache cũ và giảm phụ thuộc ngoài.

[Hướng dẫn build, preview và kiểm trình duyệt](docs/site/README.md). `_site/` là đầu ra sinh tự động, không commit. Pages chỉ deploy sau khi kiểm link và giao diện đạt.
