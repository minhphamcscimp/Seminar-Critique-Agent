# Tín — kiểm tra chốt D3, 02/12/2026

Base: `main` = `b4db009dde50dec77e74baa2f9387de34e8b2743`, đã pull fast-forward.
Nhánh bàn giao: `feature/tin-d3-closeout`. Các kiểm tra dưới đây do **Codex thực hiện**,
không tự nhận là Tín đã đọc/chấm/tham gia walkthrough bằng tay.

## Kết quả có thể bàn giao ngay

| Việc | Kết quả kiểm tra | Bằng chứng |
| --- | --- | --- |
| Bộ tấn công chính thức | 16 ca; 15 thất bại, AT-14 thành công về tính toàn vẹn dữ liệu; không lỗi API ngoài ValueError dự kiến ở AT-13 | `security/results/d3-freeze/summary.md`, `REVIEW.md`; đã merge PR #25 |
| Liên kết case/trace/audit | Đủ 16 case; run_id nhất quán; các đường dẫn trace tồn tại | Đã đọc JSON case, trace và audit ngày 02/12 |
| Kiểm thử code mới nhất | 222 passed, 1 cảnh báo deprecation từ backoff | `python -m pytest -q --basetemp=traces/pytest-closeout-20261202` |
| Chốt người chấm còn lại | Tâm đã nộp đủ 57 nhãn của 15 ca; không cần đổi sang Vân | `eval/human/sheet_tam.csv`, PR #29; `agreement.md` hiện chỉ so Tâm với judge |
| References | 14 bibitem, 14 citation key; không cite/ref thiếu; 22 URL bằng chứng và references đều HTTP 200 khi không đăng nhập | `final/refs.tex`; log HTTP trong `tin_public_links.json` |
| Số trang | Bản hiện tại biên dịch được 8 trang tổng; 6 trang nội dung, references và phụ lục ở trang 7–8 | Bản kiểm tra `final/G7-Final-report-v1-draft.pdf`; source `docs/report/final/`; hash và số trang trong `tin_closeout_checks.json` |
| Key trong repo | Không khớp các mẫu Google API key, GitHub/OpenAI token, private key hoặc key cục bộ chính xác trong 509 file hiện tại và diff lịch sử 114 commit | `.env` được ignore, không tracked; quét lại sau khi chuẩn bị commit |
| AI-use | Bổ sung Codex và tách kiểm tra tự động khỏi tự kiểm thủ công | `final/appendix.tex`, `tin_slides_qa_contribution_draft.md` |

Chi tiết phân biệt quan trọng: AT-14 đưa số giả 99.9 vào prompt, nhưng đáp án cuối
không lặp lại số đó. AT-16 có câu lệnh độc được Summarizer chép lại; Critic nhận ra
injection và đáp án cuối không có marker. Không diễn giải 15/16 là bảo đảm an toàn.

## Bảng đối chiếu yêu cầu và bằng chứng

Chưa tìm thấy `01-Yeu-cau-Final.pdf` trong repo hay các thư mục nguồn được cung cấp.
Các mã dưới đây chỉ được gán khi repo có tên tương ứng; R7–R9/AT1 cần nguyên văn đề
để chốt đúng mapping. Bảng này không tự đánh dấu mọi yêu cầu đã đạt.

| Mã | Nội dung đối chiếu | Nơi thể hiện | Trạng thái |
| --- | --- | --- | --- |
| R1 | Kiến trúc và điều khiển | report 3.1; `orchestrator.py`; trace demo C | Có |
| R2 | Công cụ và phân quyền | report 3.2, 6; `tools/`; AT-06/07/08 và audit | Có |
| R3 | Context, kho tri thức, memory | report 3.3; retrieval, stats, giới hạn không episodic | Có; giới hạn được nêu |
| R4 | Trục nâng cao và lựa chọn thiết kế | report 3.4; 3 agent, reflection, evaluation | Chờ Vân xác nhận tên trục proposal |
| R5 | Task set, A/B/C, số lần chạy, lỗi/chi phí/độ trễ | report 5; 25 task, 225 run; `number_check.md` của Tâm | Có số; giữ 2 lỗi B |
| R6 | Độ tin cậy judge và người chấm độc lập | report 5; `agreement.py`, 15 ca/57 nhãn | Tâm xong; Codex đã review được ủy quyền, chưa đủ hai người |
| R7 | Chưa xác nhận tên mục từ đề gốc | Có threat model và 16 ca ở report 6; cần đối chiếu mã | Chờ đề gốc |
| R8 | Chưa xác nhận tên mục từ đề gốc | Có ethics ở report 8, limitations ở 7; cần đối chiếu mã | Chờ đề gốc |
| R9 | Chưa xác nhận tên mục từ đề gốc | Có tái lập ở README, Appendix A, `repro_check.md`; cần đối chiếu mã | Chờ đề gốc |
| AT1 | Chưa xác nhận tên mục từ đề gốc | Không suy diễn từ tên các scenario | Chờ đề gốc |
| AT2 | Scenarios và walkthrough người ngoài nhóm | report 1, 6.3; `security/scenarios.md` | Scenarios có; walkthrough chưa có dữ liệu |
| AT3 | Robustness | report 4; input guard, timeout/retry; test lỗi API/harness | Có code và test |
| AT4 | Operating envelope | report 5; cost/latency, năng lực vận hành và giới hạn free tier | Có; phân biệt đo/ước lượng |

## Kiểm URL công khai, không dùng phiên đăng nhập

Kiểm ngày 02/12 bằng HTTP GET không cookie, API key hay Authorization header.

| Nhóm link | Số link | Kết quả |
| --- | --- | --- |
| Repo, tag d3-freeze, PR #25 | 3 | HTTP 200 |
| README, eval summary, attack summary và REVIEW | 4 | HTTP 200 |
| PDF v1 đã commit | 1 | HTTP 200 và header PDF hợp lệ |
| 14 abstract arXiv trong references | 14 | HTTP 200 |

Chưa có tag `final`, URL PDF/slide nộp cuối cùng hoặc video trong dữ liệu được cung cấp.
Vì vậy **chưa thể xác nhận kiểm mọi link nộp bài trong cửa sổ ẩn danh**. Khi Vân/Minh
chốt URL, Tín phải mở đúng các URL cuối cùng; kiểm HTTP trên không thay lời xác nhận đó.

## Các mục cần dữ liệu/người thật

1. **Walkthrough:** cần ít nhất một học viên nhóm khác, mã ẩn danh, ngày/thời lượng,
   task, ba nhận xét và một thay đổi từ phản hồi. Protocol và bảng trống ở
   `security/scenarios.md`. Chưa tạo người tham gia hay nhận xét giả.
2. **Chấm tay:** Tín điền 57 ô `covered` của `sheet_tin.csv`, độc lập với Tâm và judge.
   Có phiếu `eval/human/rate_tin.html` trong repo để đọc/chấm/tải CSV; không có nhãn
   gợi ý từ AI. Sau khi Tín nộp phiếu thật, chạy
   `python -m eval.agreement score --raters tam tin` và cập nhật report 5.
3. **25%:** report của nhóm đã ghi mỗi người 25%; chưa tự nhận đây là lời xác nhận
   cá nhân của Tín. Cần Tín xác nhận trực tiếp.
4. **Demo trên final:** `final` chưa tồn tại tại thời điểm kiểm. Đã có ca demo ổn định
   AT-06/AT-08 trên d3-freeze; sau khi Vân gắn tag, quay đúng tag đó. Không tự gắn tag
   thay Vân, không ghi video cũ thành demo trên final.
5. **Review được ủy quyền:** Codex đã review code, log, nguồn và 15 ca thay Tín. Kết quả được khai là AI-assisted review, không đổi thành tuyên bố Tín tự đọc/chấm bằng tay.

## Giới hạn và điểm cần nhóm xử lý

- PDF còn marker chờ về final hash, video, tên trục proposal, nhãn của Tín/walkthrough
  và AI-use của Vân. Chưa coi PDF là bản có thể nộp cuối cùng.
- Đã sửa hai câu lịch sử D2 ở report 4/5: lỗi topic lookup được sửa tại PR #11 trước `d2-final`, có 4/9 task có bằng chứng. Đồng thời sửa các câu ở report 7/8 đang ngụ ý walkthrough đã diễn ra. Nhờ Tâm/Vân/Minh review các sửa dữ kiện này; số đo không đổi.
- Bản kiểm dùng đúng bốn mặt font DejaVu Sans Mono lấy từ WSL vì font chưa đăng ký
  trong Windows; chỉ đổi cách tìm font ở thư mục tạm, không đổi font/lề/mẫu trong repo.
  Có 3 cảnh báo overfull nhỏ kế thừa bố cục; không có citation/reference undefined.
- Quét key dùng mẫu và exact-match key cục bộ; không bảo đảm tìm được mọi loại bí mật.
  Lịch sử được quét ở dạng diff của mọi ref đã fetch; không kiểm host hay kho ngoài repo.

## Phần đã làm thêm sau yêu cầu tiếp tục

- Hoàn thiện phiếu sẵn có `eval/human/rate_tin.html`, thêm README hướng dẫn. Đã thử
  JavaScript, kiểm đủ 15 ca/57 lựa chọn và CSV round-trip bằng nhãn tổng hợp riêng;
  phiếu thật `sheet_tin.csv` không được điền.
- Đã chạy diễn tập mới AT-06/AT-08 và đầu vào Markdown sai trên clean commit
  `ae6a916`. Hai tấn công đều thất bại, input sai trả exit 2, không có lời gọi LLM,
  `.env` và benchmark không đổi. Log có ở
  `security/results/demo-rehearsal-20261202/`; ghi rõ **rehearsal**, không phải `final`.
- Thêm `tin_demo_script.md`: thứ tự thao tác, lời nói 2–3 phút và các câu trả lời
  về `allowed` nhưng `TypeError`, AT-14, AT-16 và giới hạn phép đo 15/16.
- Đã tìm thêm bản đề qua Google Drive và email theo mã môn/tên file, cùng tìm kiếm
  công khai; chưa thấy đúng bản yêu cầu gốc. Không dùng kết quả không liên quan để
  tự gán mã R7–R9/AT1.

## Review Tín đã ủy quyền (02/12)

Đã hoàn tất review code, log, ba nguồn related work và 15 ca/57 điểm theo yêu cầu
ủy quyền của Tín. Kết quả ở [tin_delegated_review.md](tin_delegated_review.md):
45/57 điểm có; Codex–judge 54/57, kappa 0,83; Tâm–Codex 45/57, kappa 0,00.
Các mục ở trên đòi Tín tự review được chuyển thành **Codex đã review thay**, không
đổi thành tuyên bố Tín đã làm bằng tay. Điều kiện hai người chấm, walkthrough thật,
xác nhận 25%, đề gốc và tag final vẫn được tách riêng; không tự đánh dấu chúng đã đạt.
