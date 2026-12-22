# bpmn-drawio — BPMN process và collaboration

Phiên bản **1.0.0-rc.3**, pre-release. Bộ độc lập dành cho quy trình nghiệp vụ BPMN 2.0.2. Không cần cài bất kỳ skill nào khác để tạo, xuất ảnh và chạy bộ kiểm của nó.

## Học và dùng từ đâu

- [SKILL.md](SKILL.md): quy trình từ yêu cầu nghiệp vụ tới mô hình, ảnh và review.
- [Quy tắc BPMN](references/bpmn-rules.md): event theo vị trí, gateway, sequence/message flow.
- [Coverage](references/coverage.md): phần tự động kiểm, phần cần người đọc và giới hạn.
- [Business review](references/business-review.md): đối chiếu mô hình với quy trình.
- [Mẫu và pattern](references/patterns.md) · [Workflow draw.io](references/drawio-workflow.md) · [Bảng màu](references/themes.md).

Pool biểu diễn participant độc lập; lane chia trách nhiệm trong participant. Sequence flow ở trong process/pool; message flow giữa các participant. Gateway thể hiện điều kiện/phân nhánh/đồng bộ theo nguồn, không thêm XOR/AND chỉ để đường nối đẹp. Event cần đúng loại, vị trí và catch/throw. Đây là các nguyên tắc khởi đầu; đọc các bảng event và tình huống nâng cao trong references trước khi dùng ký pháp đó.

## Cài và chạy độc lập

Tải ZIP/SHA256, giải nén `bpmn-drawio/`, chép vào `~/.codex/skills/` hoặc thư mục skill của agent. Cần Python 3.10+, Chrome/Chromium và checkout draw.io bên ngoài. Không cần Node, Docker hay service của một project mẫu để chạy bộ kiểm diagram.

```bash
python3 scripts/doctor.py --drawio-root PATH_TO_DRAWIO --output-dir output
python3 scripts/render_drawio.py assets/example-equipment-reservation.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/normal --text-mode plain
python3 scripts/audit_drawio.py assets/example-equipment-reservation.drawio --render-dir output/normal --report output/normal/checks.json
python3 scripts/render_drawio.py assets/example-equipment-reservation-color.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/color --text-mode plain
python3 scripts/audit_drawio.py assets/example-equipment-reservation-color.drawio --render-dir output/color --compare assets/example-equipment-reservation.drawio --report output/color/checks.json
python3 -B scripts/run_checks.py
```

Viewer đã kiểm: commit `17b367b91dbab91804f852645788d7ffb46dcb79`. Nếu lấy source archive, thêm `--source-manifest` đúng commit/hash. PDF vector: dùng `--text-mode plain --pdf`. Không sửa XML chỉ để một lỗi kiểm màu biến mất; phải giữ nguyên event marker và semantics.

## Ví dụ đầy đủ

`assets/example-equipment-reservation.drawio` và bản `-color` là cùng mô hình: yêu cầu đặt thiết bị, kiểm khả dụng và xử lý giao tiếp theo participant của ví dụ. Xem [giải thích](references/reservation-example.md) trước khi dùng lại. Bộ `assets/bpmn-patterns.drawio` và `-color` còn các pattern nâng cao; [phạm vi](references/coverage.md) nói rõ gì được kiểm.

### 01-dat-truoc-thiet-bi-dung-chung

![01-dat-truoc-thiet-bi-dung-chung](assets/previews/color/01-dat-truoc-thiet-bi-dung-chung.png)

[SVG phóng lớn](assets/previews/color/01-dat-truoc-thiet-bi-dung-chung.svg)

### 01-dat-truoc-thiet-bi-dung-chung

![01-dat-truoc-thiet-bi-dung-chung](assets/previews/normal/01-dat-truoc-thiet-bi-dung-chung.png)

[SVG phóng lớn](assets/previews/normal/01-dat-truoc-thiet-bi-dung-chung.svg)


## Kiểm tra và bàn giao

Bộ test hiện có 75 ca nhanh, kiểm gói đã giải nén và integration render riêng. Kết quả đạt là không thấy lỗi trong phạm vi bộ kiểm, không phải chứng nhận toàn bộ OMG, process soundness hay thực thi đúng nghiệp vụ. Đọc cả ghi chú manual review/unsupported.

Bàn giao nguồn draw.io, bản thường/màu khi được yêu cầu, PNG/SVG, giải thích giả định và kết quả kiểm thực sự đã chạy. Mở từng trang để rà nhãn, marker, chữ tràn, chỗ đường chồng có thể bị hiểu là nối. Chỉ sửa màu không được làm thay đổi topology hay marker.

## Tự đóng gói bộ này

```bash
python3 scripts/package_skill.py --output-dir output/package
```

ZIP chứa đầy đủ nguồn, references, ví dụ, ảnh, test và script. Không đóng kèm vendor draw.io. [Apache-2.0](LICENSE); giữ [NOTICE](NOTICE). Không được OMG/JGraph/Bizagi bảo trợ.
