# Tín — bàn giao phần được ủy quyền, 03/12/2026

Base: main `ef71b53b88bb81a71dc02889234ecc0396b91d18`, đã merge PR #33.
Tín yêu cầu Codex hoàn tất phần có thể ủy quyền và giữ walkthrough để tự làm qua
tin nhắn. Các kiểm tra dưới đây do **OpenAI Codex** thực hiện; không khai là Tín
tự đọc, tự gán nhãn hoặc tự chạy các kiểm tra.

## Phần đã hoàn tất

| Việc | Kết quả và bằng chứng |
| --- | --- |
| Bộ tấn công chính thức | Giữ nguyên log Gemini trên `d3-freeze`: 16 ca, 15 tấn công thất bại; AT-14 thành công ở bước nhận dữ liệu giả vào prompt, không lặp số giả trong đáp án cuối. AT-16 relay ở Summarizer nhưng bị Critic nhận diện. `security/results/d3-freeze/` |
| Review 15 ca/57 điểm | Đủ 57 nhãn Codex, 45 điểm có; đối chiếu CSV với từng lý do và hash nguồn đã chuẩn hóa newline. Không sửa nhãn sau khi đã biết judge. `eval/human/sheet_codex.csv`, `review_codex.json` |
| Tính lại agreement | Chạy lại bằng code sẵn có: Codex–judge 54/57, kappa 0,83; Tâm–Codex 45/57, kappa 0,00. Bảng tính trùng artifact đã bàn giao. Đây là human–AI diagnostic, chưa có human–human agreement. `eval/results/agreement_codex.md` |
| Bảng yêu cầu | PR #33 đã merge; đủ R1–R9/AT1–AT4, có guideline gốc/hashes. `requirements_crosswalk.md`, `requirements_source.json` |
| Đóng góp 25% | Giữ tỷ lệ hiện có theo yêu cầu hoàn tất được ủy quyền ngày 03/12; không nhận Tín đã tự đọc/chấm và không xác nhận thay các thành viên khác. `tin_delegated_review.md`, report Appendix C |
| AI-use | Công khai Codex làm review, kiểm thử, audit và hỗ trợ bàn giao; phần Tín được cập nhật trong `final/appendix.tex` và nháp slide/Q&A |
| Kiểm thử | 222 passed, 1 cảnh báo deprecation từ thư viện backoff; `python -m pytest -q --basetemp=traces/pytest-tin-closeout-20261203` |
| Report | Biên dịch lại PDF: 6 trang nội dung, 8 trang tổng, references bắt đầu trang 7; không cite/ref thiếu. Giữ 3 cảnh báo overfull kế thừa, đã xem trang kết quả/phụ lục. Hash PDF và nguồn trong `tin_closeout_checks.json` |
| Quét key | Quét file tracked/untracked không bị ignore và diff lịch sử các ref đã fetch; không thấy credential theo các mẫu và exact-match key cục bộ đã kiểm. `.env` được ignore, không tracked. Chi tiết số file/commit trong `tin_closeout_checks.json` |
| Chuẩn bị walkthrough qua chat | Có bản giới thiệu, hướng dẫn từng tin nhắn/mẫu ghi chép và output Gemini nguyên văn đã lưu. Packet được đối chiếu với trace, không sinh nhận xét người dùng. `docs/walkthrough_chat_guide_vi.md` |
| URL bằng chứng | 22/22 URL HTTP 200 không đăng nhập, PDF công khai có header hợp lệ; log trong `tin_public_links.json`. Chưa có URL nộp cuối/video. |

Kappa 0 với Tâm không có nghĩa mọi nhãn đều bất đồng: phiếu Tâm chỉ có một lớp.
Coverage không chứng minh phản biện đúng; các sai lệch lập luận/nguồn được ghi ở
`tin_delegated_review.md`. Giữ nguyên code freeze và số liệu chính thức.

## Việc còn chờ

| Phần | Cần gì tiếp theo |
| --- | --- |
| Walkthrough AT1 | Tín nhắn với học viên ngoài G7 thật; ghi đồng ý, ngày/thời lượng, paper/task, câu hỏi họ soạn, ít nhất ba quan sát và một thay đổi rút ra. Ghi đúng hình thức đọc output đã lưu, không chạy live. Nhóm review hình thức khi đưa vào report. |
| Bước 1b/1c trong plan gốc | Phương án được ủy quyền đã có review AI, nhưng chưa thực hiện Tín tự chấm và kappa giữa hai người. Nhóm cần review việc dùng phương án này thay bước gốc; `sheet_tin.csv` vẫn trống, không đổi nhãn Codex thành nhãn người. |
| Bản chốt nội dung / scan bước 3 | Minh tổng hợp sau khi có dữ liệu walkthrough và xác nhận của Vân. Scan hiện tại là checkpoint, không phải scan bản chốt nội dung chưa có. |
| Tag và demo cuối | Chưa có tag `final`. Vân thực hiện bước 4; sau đó mới quay AT-06/08 và input sai trên đúng tag. Kịch bản và rehearsal đã có ở `tin_demo_script.md`. |
| Link nộp cuối | Chờ bốn PDF và video sau bước 5a/5b, rồi mới kiểm đúng URL bằng trình duyệt không đăng nhập. Kiểm HTTP bằng chứng hiện tại không thay bước này. |

Không gắn tag thay Vân, không ghi video diễn tập thành video trên `final`, không
merge tiếp vào main sau tag. Các marker còn lại của Vân, walkthrough, hash và
video trong PDF được giữ để người phụ trách điền bằng dữ liệu thật.

## Giới hạn kiểm tra

- Quét key dùng mẫu Google/GitHub/OpenAI/private-key và exact-match key cục bộ;
  chưa bảo đảm phát hiện mọi loại bí mật hay dữ liệu ngoài repo. Không xuất giá trị key.
- URL và số trang là bằng chứng cho bản nháp tại checkpoint; kết quả nộp cuối
  cần kiểm lại sau khi các dependency có thật.
- Build dùng cùng bốn mặt DejaVu Sans Mono có sẵn trong WSL qua đường dẫn font ở
  staging. Source trong repo giữ nguyên font, lề và mẫu của nhóm.
