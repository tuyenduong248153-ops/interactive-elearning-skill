# Interactive E-learning Skill

A Claude skill for building interactive e-learning courses. It asks in-depth discovery questions first, then writes a storyboard from a Word template, draws wireframes, builds a mood board, and sends the storyboard for approval. It builds the course only after you approve.

Một skill Claude để tạo khóa e-learning có tương tác. Skill hỏi đào sâu nhiều lượt, soạn storyboard theo template Word, vẽ wireframe, dựng mood board và gửi storyboard để duyệt. Chỉ dựng khóa sau khi bạn duyệt.

---

## English

### Workflow

0. Discovery: 5 rounds of multiple-choice questions
1. Needs analysis (when required)
2. Course information
3. Learning objectives (Bloom)
4. Content map
5. Text storyboard per screen
6. Wireframes (library of 10 screen types, desktop and phone)
7. Mood board (10 sections: style, colors, fonts, materials, images and icons, UI components, layout, motion, sound, do and don't)
8. Review checklist
9. Send the storyboard (Word) for approval (mandatory stop)
10. Build the course

### What is in this repo

| Path | Description |
|---|---|
| `SKILL.md` | The skill instructions |
| `Storyboard_ELearning_Template.docx` | The storyboard template used in Step 9 |
| `wireframe-library.png` | Preview of the 10 wireframe screen types |
| `wireframe_lib.py` | Python (Pillow) script that draws the wireframes |

### How to use

1. In Claude, create a skill from `SKILL.md` (copy its contents into a new skill named `interactive-e-learning`).
2. Attach the storyboard template when you start a course, or let the skill use its default structure.
3. Answer the discovery questions, then review each deliverable the skill sends.

### Regenerate the wireframes

```bash
pip install pillow
mkdir output
python wireframe_lib.py
```

The script needs the Liberation Sans fonts (`/usr/share/fonts/truetype/liberation/`). Change the font path at the top of the script if yours differs.

### Contributing

Fork the repo, edit `SKILL.md` (or add screen types and templates), and open a pull request. Please:
- keep the step order and the approval stop before building;
- do not add real company data, learner data or copyrighted images;
- note the license of any new asset.

### License

Released under the [MIT License](LICENSE). You may use, copy, modify and share this project, including the skill text, template and scripts, as long as you keep the copyright notice.

---

## Tiếng Việt

### Quy trình

0. Hỏi đào sâu: 5 lượt câu hỏi nhiều lựa chọn
1. Phân tích nhu cầu (khi cần)
2. Thông tin khóa
3. Mục tiêu học tập (Bloom)
4. Bản đồ nội dung
5. Storyboard chữ từng màn
6. Wireframe (thư viện 10 loại màn, bản máy tính và điện thoại)
7. Mood board (10 mục: phong cách, màu, font, chất liệu, hình ảnh và icon, thành phần giao diện, bố cục, chuyển động, âm thanh, nên và không nên)
8. Checklist review
9. Gửi storyboard (Word) để duyệt (điểm dừng bắt buộc)
10. Dựng khóa

### Trong repo có gì

| Đường dẫn | Mô tả |
|---|---|
| `SKILL.md` | Nội dung hướng dẫn của skill (bản tiếng Anh) |
| `Storyboard_ELearning_Template.docx` | Template storyboard dùng ở Bước 9 |
| `wireframe-library.png` | Ảnh xem trước 10 loại màn wireframe |
| `wireframe_lib.py` | Script Python (Pillow) vẽ wireframe |

### Cách dùng

1. Trong Claude, tạo skill từ `SKILL.md` (sao chép nội dung vào skill mới tên `interactive-e-learning`).
2. Đính kèm template storyboard khi bắt đầu khóa mới, hoặc để skill dùng cấu trúc mặc định.
3. Trả lời các câu hỏi đào sâu, rồi duyệt từng sản phẩm skill gửi lại.

### Vẽ lại wireframe

```bash
pip install pillow
mkdir output
python wireframe_lib.py
```

Script cần font Liberation Sans (`/usr/share/fonts/truetype/liberation/`). Đổi đường dẫn font ở đầu script nếu máy bạn khác.

### Đóng góp

Fork repo, sửa `SKILL.md` (hoặc thêm loại màn và template), rồi gửi pull request. Xin lưu ý:
- giữ nguyên thứ tự các bước và điểm dừng duyệt trước khi dựng;
- không đưa dữ liệu thật của công ty, của học viên hay hình có bản quyền;
- ghi rõ giấy phép của tài nguyên mới thêm vào.

### Giấy phép

Phát hành theo [giấy phép MIT](LICENSE). Bạn được dùng, sao chép, chỉnh sửa và chia sẻ dự án này, gồm nội dung skill, template và script, miễn là giữ nguyên thông báo bản quyền.
