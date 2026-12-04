# Vân — bàn giao D3 (cập nhật 04/12/2026)

## Đã hoàn thành và có bằng chứng

- Nhánh `feature/van-d3`, commit `8cfe30e`, đã push; trace JSONL theo `run_id`, bounded retry, timeout tool và xử lý output hỏng được merge vào `main`.
- Code tấn công và eval có trên `main`; tại `5adc017`, đã chạy `python -m pytest -q`: **208 passed**. Tín ghi nhận 222 tests trên commit mới hơn trong `docs/report/tin_closeout_audit.md` (chưa phải kết quả clean-checkout/tag `final` của Vân).
- Chạy task live cấu hình C trên tag `d3-freeze` (`30d795d`): `huang-intrinsic-self-correction`, Gemini `gemini-3.1-flash-lite`, 5 LLM calls, 9,510 tokens, 18.5 s, estimated paid-tier cost $0.00144 (free tier actual charge $0). Trace: `docs/examples/demo_C_huang_intrinsic_d3freeze.jsonl`.
- Demo trace: reflection round 1 sửa câu data-reliability bằng benchmark evidence; round 2 trả `NO CHANGE`. Hạn chế được nhìn thấy: record CRITIC của Gou et al. là kết quả phương pháp khác, không thể dùng làm bằng chứng trực tiếp cho Huang et al.
- Nháp Abstract, Sections 1, 3 R1/R4, 4, 9 và Response to D2 đang ở `docs/report/van_sections_abs_1_3_4_9_draft.md` và `docs/report/van_response_to_d2_draft.md`.

## Kết quả eval chính thức (Tâm; branch `feature/tam-d3-official`, commit `158f11b`)

- 25 tasks × 3 repeats = 225 runs; 2 lỗi B do Gemini 503 sau retry. Judge chấm 223/225 runs.
- Pass: A 78.7%, B 45.3%, C 48.0%. Phrase recall: A 0.580, B 0.401, C 0.383. Judge mean: A 0.960, B 0.777, C 0.787.
- Reflection C: 1.85 ± 0.36 calls/run; đổi 64/75 answer (85%). Paired score C−B = −0.013 ± 0.075. Giữ phương án R3 (b): không sửa sau freeze, báo cáo kết quả âm; B là ablation.
- Mean cost/task A/B/C: $0.00034/$0.00095/$0.00164; mean latency 10.5/32.9/57.7 s (paid-tier estimate; free-tier charge was $0). `run_info.md` records that the run began on `d3-freeze` and resumed on `main` `5adc017`; code/data/tests were unchanged, only docs differed.

## Tích hợp và report v1

- Nhánh hiện tại đã tích hợp `origin/main` `28acc08` và chứa `docs/van-d3-official-results` (`aeee461`) lẫn `docs/tam-final-touches` (`f715a9a`, đã có trong main). Chưa tạo tag `final`.
- Checkout tạm trên X = `46f664e` với venv mới: **222 passed**, demo offline C thành công, `eval.summarize` không tạo diff, Git sạch. Chi tiết trong `docs/repro_check.md`; **chưa chạy live trên X hoặc kiểm tra trên tag cuối**.
- Report v1 ở `docs/report/final/`; `eval/results/number_check.md` đối chiếu các số phần eval. `docs/report/tin_closeout_audit.md` ghi bản PDF v1 có 6 trang nội dung/8 trang tổng; Response-to-D2 draft đã có bản đồ trang **tạm cho PDF v1**, cần kiểm lại khi xuất bản cuối và đối chiếu nguyên văn góp ý.
- Run Gemini chính thức: 16 ca, 1 tấn công thành công (AT-14: số giả vào prompt, không xuất hiện trong đáp án cuối), 15 thất bại; log ở `seminar_critique/security/results/d3-freeze/`. Tâm đã chấm đủ 57 nhãn, kappa với judge 0.00; phiếu Tín trống, kết quả Codex không phải chấm tay thứ hai.

## Còn phụ thuộc / chưa đủ bằng chứng

- Exact wording/source for instructor feedback is absent. The Response-to-D2 draft therefore has `QUOTE NEEDED`; do not export as final until D1/email/D2 comments are provided and irrelevant rows removed.
- Tên ba trục R4 trong report 3.4 hiện là multi-agent coordination, reflection with external feedback và guardrails (`docs/report/requirements_crosswalk.md`); nội dung đã được tích hợp trên main. Nếu cần khớp *nguyên văn* proposal D1, vẫn cần bản gốc.
- `sheet_tin.csv` vẫn trống; chỉ có Tâm–judge agreement, không có human–human kappa.
- Chưa có walkthrough học viên nhóm khác. Không thay bằng AI-assisted review.
- Vân xác nhận ngày 04/12: dùng GitHub Copilot và ChatGPT cho nghiên cứu, đồng ý tỉ lệ 25%. Theo yêu cầu "làm giúp tôi", Copilot chạy 222 tests (đạt), đối chiếu CSV: 225 runs, 223 judge rows, 2 errors; đọc demo trace: 5 agent calls, 9.510 tokens, 18,5 s, vòng 2 `NO CHANGE`; so attack summary: 1/16. Đã thay 2 marker AI-use bằng diễn giải **kiểm tra có trợ lý**, không tự nhận Vân đã đọc từng kết quả. Vân vẫn cần đọc duyệt PDF/demo cuối.
- Đã rà soát và sửa nháp report về walkthrough chưa diễn ra, ca gate không gọi Gemini, lệnh `eval.official` kiểm tag `d3-freeze` theo mặc định và đường dẫn log; PDF v1 cần Minh biên dịch và đọc duyệt lại sau các sửa đổi này.
- Cần Tâm và Minh xác nhận 25% mỗi người; Vân đã đồng ý ngày 04/12, Tín giữ 25% theo ủy quyền ngày 03/12 (xem `docs/report/tin_d3_handoff.md`). Chưa thấy video/link cuối. Khi report chốt, walkthrough thật và các xác nhận đã đủ: clean checkout trên X mới, ghi kết quả vào `docs/repro_check.md`, rồi mới cân nhắc tạo tag `final` và ghép video/email.

## Test / demo commands

From the repository root, run `python -m pytest -q`; for an offline smoke test run `python -m seminar_critique.run --task eval/tasks/example_task.json --config C`. For a live demo, use the `huang-intrinsic-self-correction` trace above and only run the Gemini command when credentials/quota are available.
