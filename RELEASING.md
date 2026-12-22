# Phát hành từng bộ độc lập

Mỗi skill có VERSION, README, test, ví dụ và package_skill.py riêng. Tag là `<skill>-v<version>`; không ghi đè tag/release đã phát hành.

1. Sửa đúng bộ, cập nhật VERSION và docs/ví dụ. Nếu sửa renderer trung tính, cập nhật năm bản đóng trong bộ và chạy kiểm cả năm.
2. Từ thư mục skill chạy `python3 scripts/package_skill.py --output-dir OUTPUT --drawio-root DRAWIO`. Đây là test/real-render từ ZIP giải nén một mình, không cần xưởng hoặc sibling skill.
3. Mở mọi PNG, đọc lại ký pháp và mapping. Ghi giới hạn chưa kiểm thay vì báo mọi chuẩn đều đúng.
4. Xưởng có thể điều phối `python3 tools/package_skills.py --output-dir dist --drawio-root DRAWIO`. Kiểm CI trên Python 3.10/3.12/3.14 và job render.
5. Commit (giữ attribution được người dùng cho phép), tạo tag, push. Đăng release theo từng skill kèm ZIP và SHA256. BPMN rc.3 đánh pre-release.
6. Tải lại asset để so hash; kiểm trang README/ảnh demo/Pages. Đồng bộ đúng thư mục cài skill sau kiểm. Dọn output tạm, không xóa vendor hoặc tài nguyên dự án khác.

Không nhét source project môn học, token, database, vendor hoặc thư mục cache vào package. Package script loại thư mục ẩn/cache/output và từ chối symlink.
