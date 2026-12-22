# Nguồn website tài liệu

Trang chủ là catalog sáu bộ; mỗi bộ có một trang hướng dẫn và gallery riêng. Hướng dẫn cài đặt ở `/guide/`, sổ tay BPMN ở `/bpmn/handbook/`. Các bookmark BPMN cũ ở trang chủ được chuyển tới sổ tay.

## Nguồn duy trì

- `catalog.json`: nhãn và tóm tắt của từng bộ, tên hiển thị của các ví dụ.
- `skills/<name>/VERSION`, `references/`, `assets/`: phiên bản, nội dung chuyên môn và hình canonical. Website đọc trực tiếp, không duy trì một bản hướng dẫn khác trong HTML.
- `site.css`, `site.js`: giao diện và tương tác nhẹ, không framework, không tải font/CDN.
- `bpmn-handbook.html`: phần tham khảo chuyên sâu được tách từ trang cũ; các hình cố ý sai được giữ để giải thích diagnostic.

`tools/build_site.py` sinh `_site/`, tên asset chứa hash và kích thước PNG được khai báo để hạn chế xê dịch bố cục. Chỉ những ảnh đang được dùng mới được copy. Ảnh, SVG và draw.io được phục vụ cùng origin, không phụ thuộc raw.githubusercontent.com lúc đọc trang.

## Preview và kiểm

```bash
python3 tools/build_site.py
python3 tools/check_site.py _site
python3 -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Mở `http://127.0.0.1:8000/`. Kiểm tương tác thực với Node 24 và Chrome:

```bash
node tools/check_site_browser.mjs _site output/site-browser
```

Bộ kiểm dùng profile tạm riêng; clipboard được giả lập trong trang thử, không ghi clipboard của người dùng. Kiểm desktop/mobile, ảnh, tìm kiếm không dấu, menu, phóng ảnh, Esc/focus, sao chép và bookmark cũ.

## Lưu ý bảo trì

Không chỉnh trực tiếp `_site/`. Chỉnh nguồn rồi build lại. Renderer Markdown chỉ hỗ trợ subset đang dùng trong các reference của repo: heading, đoạn, code block, danh sách phẳng, bảng và link; không phải parser CommonMark đầy đủ. Nếu mở rộng cú pháp, thêm ca kiểm tương ứng.

Pages chỉ deploy khi build, kiểm link và kiểm trình duyệt đạt. Giới hạn 2,5 MB trong workflow là ngân sách của site hiện tại, có thể xem lại khi thêm bộ mẫu; không phải giới hạn chung cho skill.
