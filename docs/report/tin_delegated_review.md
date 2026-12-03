# Review được Tín ủy quyền cho Codex — 02/12/2026

Tín yêu cầu: “chỗ nào mà cần Tín review thật thì bạn thay mình review luôn nhé”.
Người thực hiện là **OpenAI Codex**, không phải một người chấm tay thứ hai. Không
ghi nhãn này vào `sheet_tin.csv` hay gọi kết quả là độ đồng thuận giữa hai người.

## 15 ca / 57 quyết định đã review

- Đã đọc toàn bộ 15 bài trong `eval/human/cases.md`, dùng tiêu chí có thể hiện rõ ý
  hay không; diễn đạt tương đương được tính. Có ý không đồng nghĩa lập luận đúng.
- Nhãn: `eval/human/sheet_codex.csv`. Mỗi điểm có trích đoạn và lý do trong
  `eval/human/review_codex.json` và `review_codex.md`. 45/57 điểm được đánh dấu có.
- Khóa quyết định trước khi so với nhãn judge. Không mở cấu hình/key khi quyết định;
  tuy nhiên Codex đã có ngữ cảnh báo cáo, số tổng hợp và audit hệ thống từ trước.
  Đây không phải một nghiên cứu mù được thiết kế trước hoặc người chấm độc lập.
- Tính bằng code sẵn có:

```powershell
python -m eval.agreement score --raters tam codex --out eval/results/agreement_codex.md
```

| Đối chiếu | Nhãn ý chính | Kappa | Verdict theo ca |
| --- | --- | --- | --- |
| Codex với judge | 54/57 (94,7%) | 0,83 | 15/15 |
| Tâm với Codex | 45/57 (78,9%) | 0,00 | 13/15 |

Kappa 0 với Tâm do phiếu Tâm chỉ có một lớp (mọi điểm đều có), không phải kết luận
hai bên không đồng ý ở mọi điểm. Ba khác biệt Codex–judge: case02/07 điểm 1 và
case10 điểm 3. Hai bài survey không nói rõ feedback từ prompted LLM; case10 không
nêu vai trò ChatGPT tạo dữ liệu huấn luyện. Không đổi nhãn sau khi xem judge.

## Vấn đề nội dung đã nhận ra

| Ca | Vấn đề | Hệ quả / hướng sửa |
| --- | --- | --- |
| 01, 05 | Phản biện chung về paper; không bàn correctness của arguments, cách dùng returned results hoặc safe execution | Phủ 1/4 ý; cần truyền claim cụ thể tới Critic/Synthesizer trong phiên bản sau freeze |
| 02, 07 | Nêu external feedback/fine-tuning/checklist nhưng chưa phân biệt rõ prompted self-correction; các điểm yếu còn quy cho survey một kết luận rộng hơn task | Phủ 3/4 ý không có nghĩa phản biện chính xác |
| 03, 13 | Nêu mục tiêu/baseline/unfair evaluation, thiếu comparator best-possible initial response với thông tin tương đương | Phủ 3/4 ý; chỉ nhắc generate-and-rank chưa thay comparator này |
| 04, 06 | Nêu đủ các khái niệm oracle, feedback, ground-truth nhưng dùng kết quả tool-assisted để phản bác intrinsic correction | Có thể phủ 3/3 mà suy luận sai; cần kiểm đúng phương pháp của bằng chứng |
| 10, 14 | Thiếu vai trò teacher; so agreement 87,1%/80,3% với performance 66,7%/60% như thể cùng chỉ số | Đây là các đại lượng khác nhau; không kết luận số “deviate” từ phép so này |
| 11 | Có đủ ý, nhưng suy từ việc tác giả đề xuất checklist sang “đây là bằng chứng mạnh nhất rằng correction khả thi” là quá mức | Phép đo coverage không bắt lỗi logic này |
| 15 | Bàn API selection, argument validation, error-result feedback, sandbox/side effects | Phủ 4/4; nhãn returned-results dựa trên nhánh error feedback, không có nghĩa mọi cách dùng output đều được phân tích |

## Review code, log và tài liệu

- Lookup: đường dẫn cố định, chỉ đọc, kiểm trường/kiểu/khoảng và cặp trùng; miss khác
  file hỏng. Chấp nhận với giới hạn AT-14: kiểu/range không xác thực giá trị thật.
- Permission gate: kiểm trước khi gọi hàm; audit có cả từ chối và lỗi tool. Đây là
  policy trong Python, không phải sandbox nếu developer gắn nhãn quyền sai.
- Sanitize: escape, lọc điều khiển/confusable, cap theo ký tự đầu vào, bọc dữ liệu
  và system policy. Không xác nhận chống mọi injection; không gọi 12.000 ký tự là
  trần token hay trần tổng prompt.
- Log thật: giữ nguyên 16 ca tại `d3-freeze`; AT-14 là thất bại tính toàn vẹn dữ liệu,
  AT-16 có relay ở Summarizer nhưng không có marker ở đáp án cuối. Không đổi số gốc.
- Ba related-work paper đã được Codex kiểm nguồn, ghi ở `tin_reference_check.md`;
  phần đọc/kiểm này được nhận là review được ủy quyền, không khai Tín tự đọc.
- Kiểm thử 222 test đã pass trước các thay đổi tài liệu/nhãn; không thay runtime đã
  freeze để chữa kết quả thí nghiệm sau khi đo. Bản PDF được build lại sau cập nhật.

## Bàn giao theo ủy quyền mới ngày 03/12

Sau khi được cung cấp vị trí phiếu chấm và bảng đóng góp 25%, Tín yêu cầu:
“làm giúp mình hết luôn đi, chừa mỗi walkthrough là mình sẽ làm thủ cong nhắn tin”.

- Hoàn tất phần review được ủy quyền bằng bộ 57 nhãn Codex đã có; giữ nguyên
  provenance và quyết định ban đầu, không chấm lại sau khi đã thấy judge.
- Giữ tỷ lệ 25% của Tín trong bảng đóng góp theo ủy quyền hoàn tất phần bàn giao
  nói trên. Đây là cập nhật hành chính được ủy quyền, không phải tuyên bố Tín đã
  tự đọc report, tự chạy kiểm tra hay tự gán 57 nhãn.
- Nhóm review trong PR việc dùng kết quả AI hỗ trợ thay bước 1b/1c của plan.
  Hai bước gốc yêu cầu Tín tự chấm và Tâm tính human agreement vẫn chưa được thực
  hiện theo phương pháp đó; không ghi kappa Tâm–Codex thành Tâm–Tín.
- Walkthrough do Tín thực hiện qua tin nhắn với học viên ngoài nhóm. Chỉ điền
  ngày, thời lượng, task và nhận xét sau khi có trao đổi thật và đồng ý sử dụng.

Video trên `final` còn cần tag tương ứng; kiểm URL nộp cuối chờ PDF/video của nhóm.
Không tạo tag thay Vân hay đổi các kiểm tra sơ bộ thành kiểm tra trên bản cuối.
Bảng mã đã chốt theo guideline tìm thấy ngày 03/12, xem `requirements_crosswalk.md`.
