# Chấm độc lập 15 ca

**Cập nhật 03/12:** Tín yêu cầu Codex hoàn tất phần có thể ủy quyền, giữ walkthrough
để Tín thực hiện với người tham gia thật. Review 15 ca/57 điểm đã có đầy đủ ở
`sheet_codex.csv` và `review_codex.json`; kết quả được ghi rõ là AI hỗ trợ trong
report. Không đổi tên thành nhãn người của Tín. Nhóm cần review việc sử dụng kết
quả này thay bước 1b/1c của plan; chưa có độ đồng thuận giữa hai người chấm.
Quy trình tự chấm bên dưới vẫn dùng được nếu nhóm giữ yêu cầu đó.

Mẫu cố định trong `cases.md`: 15 bài phản biện, tổng 57 key point. Tâm đã nộp
`sheet_tam.csv` qua PR #29. Tín chấm phiếu riêng; không xem phiếu Tâm, nhãn judge
hoặc `key.csv` trước khi hoàn tất. Không dùng AI chấm thay người rồi ghi là nhãn người.

## Tín thực hiện

1. Mở `rate_tin.html` bằng trình duyệt (double-click hoặc kéo vào Chrome/Edge).
   Không cần server hay API key. Nếu đang chấm bản tạm ở `traces/`, cứ hoàn tất bản
   đó và tải CSV trước khi chuyển file để tránh mất tiến độ.
2. Mở phần task/bài phản biện của từng ca. Với từng ý, chọn rõ **1** nếu bài thể hiện
   ý đó, hoặc **0** nếu thiếu/chỉ nhắc từ khóa. Diễn đạt tương đương được tính.
   Cả hai đáp án đều cần chọn; phiếu không ngầm coi ô bỏ trống là 0.
3. Phiếu chạy trên máy, có thể lưu tiến độ bằng localStorage. Khi đủ 57 nhãn, bấm
   tải `sheet_tin.csv`. Kiểm lại file tải về rồi chép vào `eval/human/sheet_tin.csv`.
   Không thay các cột `case_id`, `point`, `key_point`.
4. Ghi ngày chấm và xác nhận đã chấm độc lập trong ghi chú PR. Không viết đã đọc
   hoặc đã chấm trước khi thực sự hoàn thành.

Sau khi Tín nộp đủ nhãn thật, chạy tại gốc repo:

```powershell
python -m eval.agreement score --raters tam tin
```

Lệnh ghi `eval/results/agreement.md`, gồm Tâm–Tín và từng người so với judge.
Cập nhật số thực vào report 5; kappa không tự chứng minh đúng/sai tuyệt đối.

Không chạy lại `eval.agreement sample`: lệnh đó tạo lại mẫu và **ghi đè phiếu**.
`key.csv` là khóa đối chiếu sau khi chấm, không phải đáp án để người chấm tham khảo.

## Nguồn và kiểm phiếu

`rate_tin.html` lấy cùng 15 ca và cùng thứ tự key point từ `cases.md`/`sheet_tin.csv`;
không có cấu hình A/B/C hay nhãn gợi ý từ Tâm, judge hoặc AI. Chỉ tải CSV khi đã
chọn đủ 57 nhãn. Trước khi bàn giao, đã kiểm JavaScript và thử export/đọc lại CSV
bằng dữ liệu tổng hợp riêng; file nhãn thật của Tín không được điền tự động.

## Review được ủy quyền cho Codex (02/12)

Theo yêu cầu của Tín, Codex đã đọc 15 ca và lưu 57 nhãn riêng trong `sheet_codex.csv`,
kèm lý do/trích đoạn ở `review_codex.json` và `review_codex.md`. Chạy
`python -m eval.agreement score --raters tam codex --out eval/results/agreement_codex.md`
để tính đối chiếu bổ sung. Đây là review có AI hỗ trợ, không phải nhãn người của
Tín hay kappa giữa hai người. `sheet_tin.csv` được giữ nguyên; quy trình chấm người
phía trên chỉ cần nếu nhóm phải đáp ứng đúng điều kiện hai người chấm độc lập.

## Mã yêu cầu chính thức

Theo guideline trang 3–4, R6 là security, không phải human agreement. Chấm/kappa
là phương pháp kiểm độ tin cậy dưới R5. Một số artifact/heading cũ của runner dùng
R6 theo nhãn nội bộ; xem `docs/report/requirements_crosswalk.md` để đối chiếu đúng.
Plan 02/12 bước 1b vẫn yêu cầu Tín tự chấm trước khi Tâm tính human agreement.
