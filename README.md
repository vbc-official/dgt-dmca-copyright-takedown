# Quy trình tiếp nhận thông báo và gỡ bỏ nội dung vi phạm bản quyền số

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-dmca-copyright-takedown` | **Giấy phép:** MIT

Xây dựng quy trình tiếp nhận yêu cầu gỡ bỏ (Notice & Takedown), phản thông báo (Counter-Notice) và cơ chế miễn trừ trách nhiệm pháp lý cho doanh nghiệp cung cấp dịch vụ trung gian (Hosting, Cloud, Sàn TMĐT, Mạng xã hội) theo Luật Sở hữu trí tuệ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy trình tiếp nhận thông báo và gỡ bỏ nội dung vi phạm bản quyền số** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Nền tảng số, sàn TMĐT, mạng xã hội hoặc đơn vị cung cấp dịch vụ lưu trữ (Hosting/Cloud) cần thiết lập quy trình xử lý khiếu nại bản quyền để hưởng quy chế miễn trừ trách nhiệm (Safe Harbor).
- Chủ sở hữu quyền tác giả/nhãn hiệu cần soạn Thông báo yêu cầu gỡ bỏ nội dung vi phạm trên nền tảng số trong nước và xuyên biên giới (Google, Meta, TikTok, DMCA).
- Cần xử lý trường hợp bị khiếu nại bản quyền sai sự thật (gửi Counter-Notice khôi phục nội dung).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-dmca-copyright-takedown` để thực hiện: Quy trình tiếp nhận thông báo và gỡ bỏ nội dung vi phạm bản quyền số."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy trình tiếp nhận thông báo và gỡ bỏ nội dung vi phạm bản quyền số."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy trình tiếp nhận thông báo và gỡ bỏ nội dung vi phạm bản quyền số."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Sở hữu trí tuệ (sửa đổi 2022) - Điều 198b quy định trách nhiệm của doanh nghiệp cung cấp dịch vụ trung gian đối với quyền tác giả, quyền liên quan.
- Nghị định 17/2023/NĐ-CP - quy định chi tiết quy trình gửi yêu cầu gỡ bỏ, thời hạn 24 giờ/72 giờ, phản đối gỡ bỏ và công cụ tiếp nhận thông báo vi phạm.
- Thông lệ quốc tế DMCA (17 U.S.C. 512) khi làm việc với nền tảng xuyên biên giới.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Vai trò của doanh nghiệp** | Doanh nghiệp là Nền tảng trung gian tiếp nhận khiếu nại hay Chủ sở hữu quyền đi khiếu nại gỡ bỏ. |
| **Đầu mối tiếp nhận bản quyền** | Email chuyên biệt, biểu mẫu trực tuyến tiếp nhận yêu cầu gỡ bỏ công khai trên website/app. |
| **Hồ sơ chứng minh quyền SHTT** | Giấy chứng nhận bản quyền/nhãn hiệu, hợp đồng chuyển nhượng/sử dụng quyền hoặc bằng chứng sáng tạo gốc. |
| **Thông tin nội dung vi phạm** | URL chính xác của bài đăng/sản phẩm/video vi phạm và mô tả điểm xâm phạm. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Vai trò của doanh nghiệp": "<Doanh nghiệp là Nền tảng trung gian tiếp nhận kh>",
  "Đầu mối tiếp nhận bản quyền": "<Email chuyên biệt, biểu mẫu trực tuyến tiếp nhận>",
  "Hồ sơ chứng minh quyền SHTT": "<Giấy chứng nhận bản quyền/nhãn hiệu, hợp đồng ch>",
  "Thông tin nội dung vi phạm": "<URL chính xác của bài đăng/sản phẩm/video vi phạ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Thiết lập đầu mối và biểu mẫu tiếp nhận công khai (cho Nền tảng)
  - Công bố rõ ràng kênh tiếp nhận thông báo vi phạm quyền SHTT (email chuyên trách + form trực tuyến) và thông báo thông tin đầu mối này với cơ quan quản lý nhà nước theo NĐ 17/2023/NĐ-CP.
  - Yêu cầu người khiếu nại cung cấp đủ: danh tính, tài liệu chứng minh chủ thể quyền, URL vi phạm cụ thể và cam kết chịu trách nhiệm về tính trung thực.

### Bước 2: Thẩm định hình thức yêu cầu và thực hiện gỡ/ẩn tạm thời
  - Kiểm tra tính đầy đủ, hợp lệ của hồ sơ yêu cầu gỡ bỏ trong vòng 24 giờ kể từ khi tiếp nhận.
  - Thực hiện ngăn chặn truy cập hoặc gỡ bỏ tạm thời nội dung bị khiếu nại trong thời hạn luật định (tối đa 72 giờ kể từ khi nhận đủ hồ sơ hợp lệ theo NĐ 17/2023) và thông báo cho bên đăng tải.

### Bước 3: Xử lý Phản thông báo (Counter-Notice) từ bên đăng tải
  - Nếu bên đăng tải chứng minh được quyền hợp pháp và gửi văn bản phản đối gỡ bỏ, chuyển văn bản phản đối đó cho bên khiếu nại.
  - Khôi phục nội dung nếu bên khiếu nại không khởi kiện ra Tòa án/Trọng tài trong thời hạn luật định (10 ngày làm việc theo quy trình NĐ 17/2023).

### Bước 4: Áp dụng chính sách xử lý người vi phạm tái diễn
  - Ban hành cơ chế chấm dứt hoặc tạm khóa tài khoản đối với người bán/người dùng vi phạm bản quyền nhiều lần (ví dụ: quy tắc 3 lần vi phạm - Three-Strike Policy).
  - Lưu trữ toàn bộ nhật ký tiếp nhận, gỡ bỏ và khôi phục để chứng minh điều kiện miễn trừ trách nhiệm trung gian.

### Bước 5: Soạn Thông báo Takedown chuẩn (nếu là Chủ thể quyền đi khiếu nại)
  - Lập vi bằng hoặc ảnh chụp màn hình URL vi phạm trước khi gửi yêu cầu.
  - Gửi văn bản yêu cầu gỡ bỏ kèm giấy chứng nhận bản quyền/nhãn hiệu tới đầu mối của nền tảng Việt Nam hoặc cổng DMCA của Google/Meta/Apple.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Điều kiện miễn trừ trách nhiệm (Safe Harbor - Điều 198b Luật SHTT): Không biết hành vi vi phạm + Không có nghĩa vụ giám sát chủ động + Gỡ bỏ kịp thời ngay khi nhận được yêu cầu hợp lệ hoặc văn bản cơ quan nhà nước.
- Mốc thời gian NĐ 17/2023/NĐ-CP: Kiểm tra hợp lệ trong 24 giờ -> Gỡ/ngăn chặn truy cập trong 72 giờ -> Chờ phản đối/khởi kiện trong 10 ngày làm việc.
- Nguyên tắc chính xác URL: Yêu cầu gỡ bỏ phải chỉ rõ từng URL cụ thể; không yêu cầu gỡ toàn bộ website nếu chỉ vi phạm một đường dẫn.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nền tảng bỏ qua email khiếu nại bản quyền của chủ sở hữu quyền dẫn đến mất quyền miễn trừ trách nhiệm và phải bồi thường liên đới.
- [!] Gỡ bỏ nội dung ngay lập tức theo cảm tính mà không yêu cầu bằng chứng sở hữu quyền, tạo kẽ hở cho đối thủ chơi xấu triệt hạ gian hàng.
- [!] Không thông báo cho người đăng tải khi gỡ nội dung nên không có quy trình tiếp nhận phản đối hợp pháp.

### Checklist đầu ra bắt buộc
- [ ] Quy trình Notice & Takedown và Counter-Notice chuẩn Điều 198b Luật SHTT và NĐ 17/2023/NĐ-CP.
- [ ] Biểu mẫu trực tuyến / Mẫu văn bản Yêu cầu gỡ bỏ nội dung vi phạm bản quyền và Mẫu Phản đối gỡ bỏ.
- [ ] Chính sách xử lý tài khoản vi phạm lặp lại (Repeat Infringer Policy) công khai trên nền tảng.
- [ ] Checklist hồ sơ chứng minh để được hưởng quy chế miễn trừ trách nhiệm dịch vụ trung gian.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-dmca-copyright-takedown.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-dmca-copyright-takedown` (Windows) hoặc `~/.gemini/config/plugins/dgt-dmca-copyright-takedown` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-dmca-copyright-takedown/` vào `.agents/skills/dgt-dmca-copyright-takedown` hoặc `.claude/skills/dgt-dmca-copyright-takedown`.

### Cấu trúc tệp trong Repository
```text
dgt-dmca-copyright-takedown/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-dmca-copyright-takedown/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
