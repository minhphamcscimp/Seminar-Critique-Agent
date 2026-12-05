# Tín — kiểm tra trước final, 04/12/2026

Đã fetch toàn bộ nhánh/tag và cập nhật main bằng fast-forward tới
`28acc087686729a83244bb19060e4e0a682e0494` (PR #34 đã merge).
Chưa có tag `final`; chỉ có `d2-final` và `d3-freeze` khi kiểm.

## Kết quả phần Tín

| Việc | Kết quả |
| --- | --- |
| Demo bảo mật | Chạy thật AT-06/AT-08 trên main sạch; cả hai tấn công thất bại, mọi check đạt, không gọi LLM. Audit khớp run ID. |
| Nhập sai | Markdown thay task JSON trả exit 2 với thông báo đúng; không chạy pipeline. |
| File được bảo vệ | `.env` và `data/benchmarks.json` không thay đổi sau demo; không công bố giá trị key hoặc hash file bí mật. |
| Kiểm thử liên quan | 74 test tools/security/attacks pass; 1 cảnh báo deprecation của backoff. Không chạy lại Gemini hoặc thay số liệu chính thức. |
| Lệnh kiểm tag | Sửa kịch bản dùng `refs/tags/final^{commit}`; đã thử với cả lightweight/annotated tag trong repo scratch riêng, không tạo tag final trong repo thật. |
| Quét key | Không khớp mẫu credential hay exact-match key cục bộ trong file hiện tại và diff lịch sử đã fetch; `.env` ignored, không tracked. Số file/commit và phạm vi ở JSON kèm theo. Đây vẫn là checkpoint, chưa phải scan bản chốt nội dung chưa có. |

Log thực thi: [rehearsal 04/12](../../seminar_critique/security/results/demo-rehearsal-20261204/README.md).
Lệnh quay và lời nói: [tin_demo_script.md](tin_demo_script.md).
Manifest: [tin_pre_final_20261204.json](tin_pre_final_20261204.json).

## Nhánh Tâm đã đưa vào review

Nhánh `docs/tam-demo-script`, commit `89a013c`, chỉ thêm
`docs/report/tam_demo_script.md` (26 dòng) so với main. Đã mở
[PR #35](https://github.com/minhphamcscimp/Seminar-Critique-Agent/pull/35) từ chính
nhánh đó, giữ nguyên tác giả và nội dung commit của Tâm; không push vào nhánh Tâm.
Số liệu chạy Gemini trong tài liệu là ghi nhận diễn tập của Tâm ngày 02/12, không
phải một lần chạy lại do phiên kiểm tra này thực hiện.

Vân review/merge trước khi gắn `final`. Khi quay, ghi nhận số bước/reflection thực
tế, không hứa lần chạy nào cũng giống rehearsal. Phần Tín dùng kiểm tra tool gate
không cần API nên không phụ thuộc lượt Gemini đó.

## Còn chờ đúng dependency

- Walkthrough: chưa có ghi chép thực tế; [kit nhắn tin](../walkthrough_chat_guide_vi.md)
  đã sẵn sàng. Chỉ cập nhật report từ trao đổi và đồng ý thật của người tham gia.
- Phương pháp đánh giá: bộ nhãn Codex đã bàn giao riêng; `sheet_tin.csv` chưa có
  nhãn người. Không công bố human–human kappa từ nhãn Codex; nhóm review phương án
  được ủy quyền như đã ghi trong PR #34.
- Vân: hai trường xác nhận AI-use trong Appendix C vẫn còn, không xác nhận thay.
- Sau bản chốt nội dung: mới quét bản chốt; sau tag `final`: mới quay video trên
  tag; sau PDF/video cuối: mới kiểm link nộp không đăng nhập. Không merge main sau tag.
