# Sáu bộ skill độc lập

- [bpmn-drawio](../skills/bpmn-drawio/README.md): BPMN process / collaboration.
- [usecase-drawio](../skills/usecase-drawio/README.md): UML use case.
- [state-drawio](../skills/state-drawio/README.md): Trạng thái / projection.
- [cfg-drawio](../skills/cfg-drawio/README.md): Control-flow graph (CFG).
- [architecture-drawio](../skills/architecture-drawio/README.md): Kiến trúc phần mềm.
- [sequence-drawio](../skills/sequence-drawio/README.md): UML sequence / BCE.

Mỗi README chứa ví dụ và câu lệnh của đúng bộ. Khi chọn một skill, cài duy nhất thư mục của nó; mọi renderer/helper nội bộ đã được đóng trong gói. Chrome và viewer draw.io là hạ tầng ngoài, không phải một skill khác.

Không dùng state diagram cho CFG; không dùng sequence để thay BPMN. Nếu yêu cầu nhiều loại, mỗi loại có thể được thực hiện bằng bộ phù hợp, nhưng không bộ nào bắt buộc phải cài bộ kia để chạy.

CLI chung từ thư mục skill:

```bash
python3 scripts/doctor.py --drawio-root PATH_TO_DRAWIO --output-dir output
python3 scripts/render_drawio.py assets/examples.drawio --drawio-root PATH_TO_DRAWIO --output-dir output/preview --text-mode plain
python3 -B -m unittest discover -s tests
python3 scripts/package_skill.py --output-dir output/package
```

BPMN dùng `assets/example-equipment-reservation.drawio`; sequence có bước `sequence_builder.py` khi muốn dựng lại nguồn từ `.seq` và dùng chế độ preserve trước overlap check. Xem lệnh chính xác trong README của từng bộ.
