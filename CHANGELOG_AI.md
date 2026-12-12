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
