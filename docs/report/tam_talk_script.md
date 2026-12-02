# Kịch bản trình bày phần Tâm (6 phút, 12/12)

Phần của Tâm: đánh giá, ablation, chi phí và độ trễ, thay đổi so với D2, hạn chế, kết luận.
Số liệu lấy từ `eval/results/summary.md` (chạy chính thức 29-30/11). Kịch bản này do AI
soạn nháp; Tâm sửa theo cách nói của mình và tập 2 lần, bấm giờ.

## 0:00-1:00 Cách đánh giá (slide "How we evaluate")

- Bọn em đánh giá trên 25 task phản biện, thuộc 2 chủ đề, phủ đủ 10 bài báo trong corpus.
  Mỗi bài có ít nhất 2 task.
- Mỗi task nêu một khẳng định quá đà về bài báo. Đi kèm là 3-5 ý mà một bài phản biện tốt
  phải nêu ra, lấy từ đúng mục của bài báo đó.
- Có 3 cấu hình:
  - A gọi LLM 1 lần.
  - B là 3 agent (Summarizer, Critic, Synthesizer), có GraphRAG và tool tra benchmark.
  - C là B thêm vòng reflection, tối đa 2 vòng, chỉ được dùng bằng chứng bên ngoài.
- Cả 3 dùng cùng model `gemini-3.1-flash-lite`, temperature 0, mỗi task chạy lặp 3 lần.
  Tổng cộng 225 run.
- Có 2 thước đo:
  - So khớp cụm từ: tất định, nhưng bỏ sót diễn đạt khác.
  - LLM judge: chấm theo nghĩa. Judge được kiểm lại với 2 người chấm tay trên 15 ca.

## 1:00-2:30 Kết quả (slide bảng)

- Đọc bảng: tỉ lệ thành công của A là 0,79, của B là 0,45, của C là 0,48. Điểm judge lần lượt
  là 0,96, 0,78, 0,79.
- **Câu chính:** pipeline không hơn một lần gọi LLM.
  - Theo judge, B thua A ở 12/25 task và chỉ hơn ở 1 task.
  - B tốn gấp 2,8 lần chi phí và chậm gấp 3,1 lần.
- C so với B chênh +0,017 ± 0,099 điểm judge, nằm trong SD. Quy tắc của nhóm là chênh lệch
  nằm trong SD thì không kết luận cải thiện. Vì vậy bọn em báo cáo đây là kết quả âm.
- Câu nên nói: "Bọn em không chọn cách diễn giải có lợi. Số nào ra thì báo cáo số đó."

## 2:30-3:30 Vì sao (slide "Why")

- Bọn em đọc tay 11 trace, sau đó đếm lại mẫu hình đó trên toàn bộ các run.
- Pipeline phê bình bài báo theo 5 trục rubric nhưng làm mất khẳng định cụ thể mà đề bài yêu cầu:
  - Câu trả lời của A nhắc tới khẳng định đó ở 75/75 run. B chỉ có 30/73.
  - Ở 44/73 run, B phê bình *bản tóm tắt* của Summarizer chứ không phải bài báo.
- Reflection sửa câu trả lời ở 64/75 run. Nhưng 52 trong số đó chỉ thêm trích dẫn hoặc đổi vài
  chữ, nên điểm không đổi.
- Đây cũng là lý do C không hơn B (câu hỏi R3).
- Hướng sửa là đưa khẳng định cần phê bình vào prompt của Critic và Synthesizer. Đó là thay đổi
  prompt, nên sau thời điểm freeze bọn em để thành hướng phát triển.

## 3:30-4:30 Đo có đáng tin không (slide judge)

- 71% số ý mà thước đo so khớp cụm từ bỏ sót thực ra đã được nói bằng cách diễn đạt khác
  (judge xác nhận là có). Vì vậy chỉ dùng điểm so khớp là chưa đủ.
- Nhưng judge lại dễ dãi: cho đạt 95% số run. Vì vậy bọn em dùng điểm trung bình của judge,
  không dùng tỉ lệ đạt.
- Kappa với người chấm: [AGREEMENT]. Nếu kappa thấp thì nói thẳng: judge chỉ là tín hiệu phụ.

## 4:30-5:15 Chi phí, vận hành, thay đổi so với D2

- Một bài phản biện với C tốn khoảng 0,0016 USD theo giá gói trả phí (bọn em dùng gói free nên
  thực tế là 0 đồng) và mất khoảng 58 giây.
- Nếu 32 học viên mỗi tuần làm 1 bài thì tốn khoảng 0,05 USD và 31 phút chạy tuần tự. Đây là số
  ước lượng.
- Gói free giới hạn 500 lượt gọi/ngày, tương đương khoảng 100 bài/ngày với C. Chính đợt chạy
  của bọn em đã chạm giới hạn này 2 lần.
- So với D2:
  - Số task tăng từ 9 lên 25.
  - Tool tìm được bằng chứng ở 23/25 task, trong khi D2 không tìm được ở task nào.
  - Có thêm LLM judge, cột lỗi và retry, đo được reflection đã thay đổi gì, và có phân tích lỗi.

## 5:15-6:00 Hạn chế và kết luận

- Mẫu nhỏ: 25 task, 2 chủ đề, 1 model. Judge cùng model với hệ thống. Key point do nhóm tự viết.
- Kết luận: với tác vụ này, chia nhỏ thành nhiều agent không tự động làm bài phản biện tốt
  hơn. Agent phải nhận đúng mục tiêu của đề bài. Bằng chứng bên ngoài chỉ có ích khi nó đúng
  là bằng chứng cho khẳng định đang xét.

## Câu hỏi dễ gặp (trả lời ngắn, chi tiết ở `tam_slides_qa_contribution_draft.md`)

| Câu hỏi | Ý chính để trả lời |
|---|---|
| Vì sao C không tốt hơn B? | Reflection chủ yếu chỉ thêm trích dẫn; bằng chứng thường thuộc phương pháp liên quan chứ không phải khẳng định đang xét; chênh lệch nằm trong SD |
| Vì sao vẫn dùng pipeline nếu nó thua A? | Đây là kết quả đo được và bọn em báo cáo trung thực. Pipeline có rubric đầy đủ (0,99 so với 0,05) và có bằng chứng kèm nguồn, nhưng chưa bám đúng khẳng định của đề |
| SD lớn vậy thì kết luận được gì? | Chỉ kết luận khi chênh lệch lớn hơn SD. B - A = -0,19 ± 0,27 theo judge, tức chưa chắc chắn, nhưng đồng hướng với 12/25 task thua |
| Đợt chạy bị gián đoạn có ảnh hưởng gì không? | Chạy tiếp trên code giống hệt tag; các dòng bị ghi chồng do 2 runner chạy song song đã bị xoá và chạy lại; mọi bước ghi trong `run_info.md` |
| Temperature 0 thì lặp lại 3 lần để làm gì? | Để đo nhiễu của API: SD giữa các lần lặp ≤ 0,013, nghĩa là kết quả ổn định |
