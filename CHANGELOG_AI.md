# Nhật ký chỉnh sửa có hỗ trợ AI

Mỗi mục ghi: vị trí, trước, sau, lý do, commit. Chỉ sửa cách diễn đạt, không thêm hay đổi số liệu.

## 1. Conclusion: câu về nguồn gốc các file bị sót

- **Vị trí:** `paper.tex`, mục Conclusion, đoạn thứ hai.
- **Trước:** "...most missed artifacts already lay within one or two links of retrieved files, pointing to early stopping rather than missing links as the main bottleneck."
- **Sau:** "...most missed artifacts already lay within one or two links of retrieved files, which suggests that missing links were not the main cause of the misses."
- **Lý do:**
  - Dữ liệu chỉ cho thấy nhiều file bị sót nằm gần một file agent đã lấy được (một hoặc hai bước link). Dữ liệu không chứng minh agent dừng sớm.
  - Đồ thị khoảng cách trong phân tích này không tính hướng, nên có cả `required_by`, mà luật của consumer không cho đi theo chiều đó.
  - Phần Discussion đã viết thận trọng hơn ("consistent with"). Câu cũ trong Conclusion mạnh hơn Discussion nên mâu thuẫn với chính bài.
- **Commit:** `d7ab1b8`

## 2. Abstract: câu về mức giảm token

- **Vị trí:** `paper.tex`, Abstract, câu kết quả chính.
- **Trước:** "Full SpecRefer reduced macro-averaged retrieval input tokens by 19.1% and 41.6% respectively across all 10 model-task pairs while preserving or improving..."
- **Sau:** "Full SpecRefer reduced macro-averaged retrieval input tokens by 19.1% and 41.6% for the two models respectively, with reductions in all 10 model-task pairs, while preserving or improving..."
- **Lý do:**
  - 19.1% (claude-sonnet-5.5-medium) và 41.6% (gemini-4-hydrogen-high) là trung bình macro của từng model.
  - "Cả 10 cặp model-task" là một ý khác: token giảm ở mọi cặp. Câu cũ gộp hai ý nên dễ bị đọc là hai con số áp dụng cho 10 cặp.
  - Hai con số vẫn đúng với bảng `tab:overall-results`, chỉ tách ý cho rõ.
- **Giới hạn:** Abstract sau khi sửa là 247/250 từ. Thêm chữ thì phải cắt chỗ khác.
- **Commit:** `33015a0`

## 3. Các chỉnh sửa sau lượt soát toàn bài (12/12)

| Vị trí | Sửa | Lý do |
|---|---|---|
| Hai chỗ ghi "replications" (Execution Completeness, mô tả Phase 2) | Đổi thành "repeated runs" | Thống nhất với quyết định của nhóm: 5 lần chạy là lặp lại, không phải mẫu độc lập. Commit `11027f2`. |
| Abstract | "19.1% / 41.6% / 49% to 58%" thành "19.1 and 41.6 percent", "49 to 58 percent" | Quy định Abstract không có ký hiệu đặc biệt. Abstract còn 249/250 từ. |
| Preamble | Thêm `\hypersetup{hidelinks}` | Bỏ khung đỏ quanh liên kết (Fig., Table, citation) trong PDF. |
| Method, Retrieval Rules | Bỏ câu nhắc "earlier design's 12-file limit" | Bài không mô tả thiết kế cũ nên người đọc không hiểu. Giữ lại lý do không đặt giới hạn số file. |
| Conclusion | "demonstrates" thành "indicates"; "confirmed" thành "suggested" | Nghiên cứu tự nhận là thăm dò, nên dùng từ ngữ thận trọng. |
| Cuối bài, trước References | Thêm mục Acknowledgment theo mẫu của nhóm, có đoạn "Use of generative AI" | Guideline và template của cuộc thi có mục Acknowledgments; nhóm cam kết nêu rõ việc dùng AI. Hai chỗ khác với mẫu: (1) bỏ câu "AI was not used to ... synthesize the literature" và ghi đúng rằng AI soạn nháp Related Work và Discussion, vì câu cũ không đúng thực tế; (2) bỏ chỗ ghi chú "[Add: tool names]" và ghi hai model được đánh giá là agent. |
| Acknowledgment | Thêm lời cảm ơn FPT University và câu lạc bộ F-Code theo ý nhóm | Nhóm yêu cầu; tên và cách diễn đạt do nhóm cung cấp, AI chỉ viết thành câu. |
| Acknowledgment (bản nhóm rút gọn) | Giữ bản gọn của nhóm; đổi "refine" thành "draft and refine" cho Related Work/Discussion | AI có soạn nháp hai mục này, cần khai báo đúng |
