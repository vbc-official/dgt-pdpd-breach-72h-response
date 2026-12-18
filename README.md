# Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-pdpd-breach-72h-response` | **Giấy phép:** MIT

Xây dựng kịch bản ứng cứu sự cố an ninh mạng gây lộ lọt dữ liệu cá nhân, đánh giá mức độ ảnh hưởng, cô lập lỗ hổng và lập thông báo gửi Cục A05 (Bộ Công an) trong thời hạn vàng 72 giờ.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Phát hiện dấu hiệu rò rỉ cơ sở dữ liệu khách hàng/nhân sự, bị tấn công ransomware, lộ file trên cloud công khai hoặc nhân viên tuồn dữ liệu.
- Cần diễn tập và ban hành Quy trình ứng phó sự cố dữ liệu cá nhân (Data Breach Response Plan) phục vụ kiểm toán tuân thủ.
- Cần soạn thảo gấp mẫu thông báo sự cố gửi Cục A05 và thông báo tới chủ thể dữ liệu bị ảnh hưởng trong vòng 72 giờ.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-pdpd-breach-72h-response` để thực hiện: Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân và thông báo 72h cho A05."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Bảo vệ dữ liệu cá nhân 2025 - nghĩa vụ thông báo vi phạm quy định bảo vệ dữ liệu cá nhân trong thời hạn 72 giờ.
- Nghị định hướng dẫn về mẫu Thông báo vi phạm bảo vệ dữ liệu cá nhân gửi Cục A05 và nội dung thông báo cho chủ thể dữ liệu.
- Luật An toàn thông tin mạng và Luật An ninh mạng - phối hợp ứng cứu sự cố khẩn cấp.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin sự cố ban đầu** | Thời điểm phát hiện, hệ thống bị ảnh hưởng, vectơ tấn công hoặc nguyên nhân rò rỉ. |
| **Phạm vi dữ liệu bị lộ** | Số lượng bản ghi ước tính, loại dữ liệu (tên, SĐT, email, CCCD, thẻ thanh toán, mật khẩu, dữ liệu nhạy cảm). |
| **Đội phản ứng nhanh (IRT)** | Danh sách liên hệ khẩn cấp gồm DPO, CTO/IT Security, Pháp chế, Truyền thông và Lãnh đạo. |
| **Log kỹ thuật & bằng chứng** | Nhật ký truy cập, địa chỉ IP bất thường, ảnh chụp bằng chứng cần bảo toàn cho điều tra. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin sự cố ban đầu": "<Thời điểm phát hiện, hệ thống bị ảnh hưởng, vect>",
  "Phạm vi dữ liệu bị lộ": "<Số lượng bản ghi ước tính, loại dữ liệu (tên, SĐ>",
  "Đội phản ứng nhanh (IRT)": "<Danh sách liên hệ khẩn cấp gồm DPO, CTO/IT Secur>",
  "Log kỹ thuật & bằng chứng": "<Nhật ký truy cập, địa chỉ IP bất thường, ảnh chụ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phát hiện, kích hoạt đội ứng cứu và cô lập sự cố (0-4 giờ)
  - Cô lập máy chủ/tài khoản bị xâm nhập, thu hồi token/API key bị lộ và vá lỗ hổng ngay lập tức để ngăn rò rỉ tiếp diễn.
  - Bảo toàn bằng chứng số (snapshot đĩa, lưu log truy cập) trước khi khởi động lại hệ thống.

### Bước 2: Đánh giá phạm vi và phân loại mức độ nghiêm trọng (4-24 giờ)
  - Xác định chính xác tập dữ liệu bị lộ là dữ liệu đã mã hóa hay văn bản thuần (plaintext), có chứa dữ liệu nhạy cảm không.
  - Đánh giá nguy cơ gây hại cho chủ thể dữ liệu (lừa đảo tài chính, chiếm đoạt danh tính, lộ bí mật đời tư).

### Bước 3: Lập và gửi Thông báo sự cố cho Cục A05 (trong vòng 72 giờ)
  - Soạn Thông báo vi phạm theo mẫu quy định: mô tả tính chất sự cố, thời gian, loại và số lượng dữ liệu, biện pháp đã áp dụng và đầu mối DPO.
  - Gửi thông báo tới Cục A05 đúng hạn 72 giờ; nếu chưa điều tra xong toàn bộ, nộp thông báo sơ bộ trước và cập nhật bổ sung theo từng đợt.

### Bước 4: Thông báo cho chủ thể dữ liệu và bên liên quan
  - Gửi cảnh báo trực tiếp tới người dùng bị ảnh hưởng (nếu rủi ro cao), hướng dẫn đổi mật khẩu và cảnh giác chiêu trò lừa đảo giả mạo.
  - Phối hợp với bên xử lý dữ liệu hoặc đối tác liên quan để đồng bộ biện pháp khắc phục.

### Bước 5: Khắc phục triệt để và rút kinh nghiệm (Post-mortem)
  - Hoàn tất báo cáo nguyên nhân gốc rễ (RCA), nâng cấp kiểm soát bảo mật và cập nhật lại Hồ sơ DPIA.
  - Lưu trữ toàn bộ hồ sơ xử lý sự cố và bằng chứng đã thông báo đúng hạn 72 giờ.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Mốc thời gian 72 giờ: Tính từ thời điểm tổ chức phát hiện ra sự cố vi phạm dữ liệu cá nhân cho đến khi gửi thông báo tới Cục A05.
- Quy tắc thông báo từng phần: Không được chờ điều tra xong 100% mới báo cáo nếu việc chờ đợi làm quá hạn 72 giờ; phải gửi báo cáo sơ bộ kèm lý do và bổ sung sau.
- Nguyên tắc bảo toàn chứng cứ: Tuyệt đối không xóa log hệ thống trong quá trình xử lý sự cố.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cố tình giấu nhẹm sự cố hoặc trì hoãn báo cáo quá 72 giờ làm tăng nặng mức xử phạt hành chính và mất uy tín nghiêm trọng.
- [!] Xóa sạch máy chủ hoặc cài lại hệ thống ngay lập tức làm mất hết dấu vết điều tra nguyên nhân gốc rễ.
- [!] Thông báo cho khách hàng bằng ngôn ngữ mơ hồ, không hướng dẫn hành động tự bảo vệ cụ thể.

### Checklist đầu ra bắt buộc
- [ ] Quy trình ứng cứu sự cố lộ lọt dữ liệu cá nhân (Data Breach Playbook) kèm sơ đồ phân công 72 giờ.
- [ ] Mẫu Thông báo sự cố vi phạm dữ liệu cá nhân gửi Cục A05 (bản sơ bộ và bản đầy đủ).
- [ ] Mẫu thông báo cảnh báo và hướng dẫn an toàn gửi tới khách hàng/nhân sự bị ảnh hưởng.
- [ ] Biên bản đánh giá nguyên nhân gốc rễ (RCA) và nhật ký khắc phục hậu sự cố.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-pdpd-breach-72h-response.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-pdpd-breach-72h-response` (Windows) hoặc `~/.gemini/config/plugins/dgt-pdpd-breach-72h-response` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-pdpd-breach-72h-response/` vào `.agents/skills/dgt-pdpd-breach-72h-response` hoặc `.claude/skills/dgt-pdpd-breach-72h-response`.

### Cấu trúc tệp trong Repository
```text
dgt-pdpd-breach-72h-response/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-pdpd-breach-72h-response/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
