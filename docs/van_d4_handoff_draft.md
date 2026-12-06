# Bàn giao D4 — bản nháp, KHÔNG dùng để nộp

Trạng thái kiểm ngày 04/12/2026: chưa có tag `final`, PDF report/slides/contributions
bản cuối, video dự phòng hoặc URL công khai của các tệp này. Không gửi email dựa
trên bản nháp này.

| Hạng mục | Bằng chứng/đường dẫn hiện có | Việc phải hoàn thành |
| --- | --- | --- |
| Repo và phiên bản eval | `https://github.com/minhphamcscimp/Seminar-Critique-Agent`; `d3-freeze` = `30d795d` | Ghi hash X và Y/tag `final` sau kiểm tra bản chốt |
| Tái lập | `README.md`, `requirements.txt`, `.env.example`, `docs/repro_check.md` | Checkout sạch X mới; cài mới, test, demo offline và live; tái tạo summary, ghi kết quả thật trên `final` |
| Số đo | `eval/results/summary.md`, `results.csv`, `judge.csv`; `seminar_critique/security/results/d3-freeze/summary.md` | Đối chiếu PDF/slides cuối với số đo và diễn giải giới hạn |
| Demo | `docs/examples/demo_C_huang_intrinsic_d3freeze.jsonl`, `docs/report/tin_demo_script.md` | Quay hai đoạn demo trên tag `final`; ghép, tải lên, đặt quyền và kiểm link bằng cửa sổ ẩn danh |
| Báo cáo | `docs/report/final/` mới là nguồn v1 | Minh xuất PDF cuối; cập nhật hash/video; kiểm 6–8 trang nội dung, không còn marker chờ |
| AT1 walkthrough | `docs/walkthrough_chat_guide_vi.md`, `docs/walkthrough_participant_brief_vi.md` | Tín ghi cuộc trao đổi với người ngoài nhóm thật, sự đồng ý, 3 nhận xét và 1 thay đổi |
| Đóng góp/AI-use | `docs/report/final/appendix.tex` | Vân xác nhận Copilot + ChatGPT (nghiên cứu) và đồng ý 25% ngày 04/12. Ngày 06/12, Minh báo với Vân rằng đã xác nhận chia đều 25% cho cả 4 người như bảng Phụ lục C; ghi nhận đây là xác nhận do Minh báo lại. Copilot đã kiểm thử/đối chiếu theo ủy quyền, không ghi là Vân tự kiểm; vẫn cần xuất PDF đóng góp cuối |
| Phản hồi D2 | `docs/report/van_response_to_d2_draft.md` | Lấy góp ý nguyên văn, bỏ các dòng suy đoán; kiểm lại số trang sau khi Minh xuất PDF cuối |

## Cổng gửi email

Chỉ gửi khi đã có đủ **các PDF nộp và link video** theo biểu mẫu thực tế,
`git rev-parse final` trùng hash trong report/slides/email, walkthrough có
bằng chứng, số liệu đã đối chiếu, các tỉ lệ được cả nhóm đồng ý và mọi URL cuối
được mở thử không đăng nhập. Người gửi tự kiểm địa chỉ nhận và tiêu đề theo đề gốc;
không tự suy đoán từ checklist cũ. Sau khi gửi, không thay nội dung bài nộp.