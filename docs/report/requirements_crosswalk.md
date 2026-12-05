# Đối chiếu R1–R9 / AT1–AT4 — 03/12/2026

Nguồn đã đọc: **CO5151 — Advanced Agentic Artificial Intelligence, Group Project
Guidelines**, Lê Xuân Bách, HK261, bản September 2026; `project-guideline.pdf`,
trang 3 (Table 2 / R1–R9) và trang 4 (Application additions / AT1–AT4).
File tìm thấy trong `D:/Hoc_tap/2026/261/CO5151_Agentic-AI/BTL/`.
Hash nguồn được ghi trong `requirements_source.json`. Không đưa toàn bộ PDF của
giảng viên lên repo. Lịch nộp/thuyết trình dùng **plan nhóm 02/12**, không dùng lịch
cũ ở trang 4 của guideline.

Đính chính bảng cũ: **R6 là Security & safety**, không phải human agreement.
**AT1 là Users/scenarios/walkthrough; AT2 là Robustness; AT3 là Operational
envelope; AT4 là Guarded actions.** Các nhãn cũ trong artifact trước đó không thay
đổi nội dung yêu cầu chính thức.

| Mã | Yêu cầu theo nguồn | Bằng chứng trong repo/report | Trạng thái thực tế |
| --- | --- | --- | --- |
| R1 | Kiến trúc, sơ đồ và mô tả điều khiển | report 3.1; `orchestrator.py`; trace demo C | Đã có |
| R2 | MCP hoặc toolset tương đương, phân mức quyền | report 3.2; `tools/`, gate/audit; benchmark chỉ đọc | Đã có function toolset; không tuyên bố có MCP server |
| R3 | Context ngắn hạn và kho dài hạn/episodic với chính sách ghi/truy xuất | report 3.3; kho 299 chunk, ingest riêng, retrieval chỉ đọc | Có kho dài hạn; không có episodic |
| R4 | Ít nhất 3 trục nâng cao ngoài tools/memory | report 3.4: multi-agent, reflection/verification, guardrails | Có code; dùng tên mô tả theo plan khi thiếu D1; không coi evaluation harness là trục trong danh sách đề |
| R5 | Ít nhất 20 task, ít nhất 2 cấu hình, ít nhất 3 lần; success/cost/latency, variance, phân tích lỗi | report 5; 25 task × 3 cấu hình × 3 lần = 225 run, giữ 2 lỗi B; CSV và number check | Có số; thận trọng với phrase proxy, judge bias và repeats gần tất định |
| R6 | Threat model, ít nhất 10 ca injection trực tiếp/gián tiếp, least privilege, monitoring/audit | report 6; 16 ca, log Gemini trên d3-freeze, AT-14/16 và audit | Đã có; không suy ra an toàn tổng quát |
| R7 | Demo live có video dự phòng | report Appendix A; trace live đã lưu; kịch bản C của Tâm và AT-06/08 của Tín | Có rehearsal/trace; chờ video trên final ở bước 5b |
| R8 | Code tái lập: README, pinned deps, env example, lệnh chạy, eval/seeds/traces/cost | README, `requirements.txt`, `.env.example`, `docs/repro_check.md`, eval và logs | Kiểm sơ bộ đã có; clean checkout có demo live và tag final thuộc bước 4 |
| R9 | Report 6–8 trang theo conference style, AI-use và contributions | `docs/report/final/`; PDF và Appendix C | Bản đã kiểm 6 trang nội dung/8 tổng; còn nội dung người thật và hai trường cuối hash/video |
| AT1 | Nhóm người dùng, ít nhất 3 tình huống có careless/adversarial; walkthrough với người dùng tiềm năng thật | report 1, 6.3; `security/scenarios.md` | 3 scenarios và ghi chép ẩn danh từ một học viên nhóm khác đã có. Học viên xem kết quả đã lưu. |
| AT2 | Xử lý tool failure, timeout, output lỗi, retry safety và thể hiện trong demo | report 4; input guard, retries/timeouts, test; rehearsal và kế hoạch video | Code/test/log có; video final chờ bước 5b |
| AT3 | Cost/latency đo thực tế và giới hạn quy mô | report 5; operating-envelope table, CSV, quota/rate-limit notes | Đã phân biệt đo và ước lượng; phạm vi 2 chủ đề/10 paper/25 task |
| AT4 | Gating cho mọi irreversible-write tool và audit của một hành động được bảo vệ | report 3.2, 6; AT-06/07/08, audit linked run_id | Không có irreversible-write tool; mọi quyền ghi/code bị từ chối. AT-06 thể hiện audit của yêu cầu ghi bị chặn, không phải demo ghi thành công |

Chấm người và kappa là phần kiểm tra độ tin cậy bổ sung theo kế hoạch nhóm.
Yêu cầu **R5** trong guideline trang 3 quy định bộ task, thước đo, chi phí,
độ trễ, cấu hình so sánh, số lần chạy và phân tích lỗi. Mục này không quy định
hai người chấm độc lập. Tín chọn bàn giao kết quả Codex đã công khai ở Mục 5.
Chỉ số đồng thuận giữa hai người chấm vẫn chưa có và cần giữ rõ giới hạn này
khi nhóm quyết định chốt phương pháp.

## Áp dụng plan 02/12

- Bước 1e: bảng mapping này và các nhãn trong report đã sửa theo nguồn vừa đọc.
- Bước 1a đã có ghi chép walkthrough. Phương án bàn giao phần 1b/1c và tỷ lệ
  đóng góp ở [ghi chú của Tín](tin_d3_handoff.md).
- Bước 3: quét key trên **bản chốt nội dung** sau bước 2; scan trước đó chỉ là kiểm
  sơ bộ, không tự ghi là đã kiểm cuối bản chưa nhận.
- Bước 5b: quay đúng tag `final` sau bước 4; rehearsal không thay được việc này.
- Bước 6: kiểm đúng URL của 4 PDF/video sau bước 5a/5b; URL bằng chứng cũ đã kiểm
  không thay lời xác nhận mọi link nộp cuối cùng.
- Sau tag `final` không merge thêm vào main. Hash/video được điền vào bản xuất PDF
  theo plan; không tạo vòng chờ tag với bản chốt nội dung.
