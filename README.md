# SpecRefer Full Paper Repository

Repository soạn thảo bài báo khoa học cho đề tài **"SpecRefer: A Structured Specification Repository for Coding Agents in Spec-Driven Development"** (theo mẫu IEEEtran cho FPTU HCM Student Research Competition).

---

## 1. Cấu trúc thư mục

```text
specrefer-case-paper/
├── paper.tex                          # File LaTeX chính (khai báo preamble, khung bài, \input các phần)
├── related.tex                        # Mục II: Related Work (đã viết hoàn chỉnh với 24 trích dẫn)
├── discussion.tex                     # Mục V: Results and Discussion (khung các tiểu mục, đang TODO)
├── Bib_references.bib                 # Cơ sở dữ liệu tài liệu tham khảo (24 entries, chia nhóm A-D)
├── SpecRefer_CongNgheThongTin.pdf     # Đề cương nghiên cứu (11 trang) - tài liệu gốc để tham chiếu nội dung
├── 2025_FU_HCM_SRC_Full paper_APA.tex # Mẫu hướng dẫn trình bày của cuộc thi (chỉ tham khảo, không sửa làm bài chính)
├── Presentation.tex                   # Mẫu slide Beamer (chỉ tham khảo)
├── SpecRefer.zip                      # Bản snapshot dự án Overleaf ban đầu
├── Figures/                           # Hình ảnh và sơ đồ (Block_diagram.png, FPTU_logo.png, virtual_tc.pdf)
├── tools/
│   └── check_paper.py                 # Script kiểm tra quy chuẩn trước khi nộp (số từ abstract, keywords, citations, TODO...)
├── papers/                            # 24 bài báo tham khảo gốc dạng PDF
├── papers_md/                         # Bản Markdown của 24 bài báo (đã cắt References để tiết kiệm token)
│   ├── INDEX.md                       # Mục lục tổng hợp citekey, số trang/dòng và line range từng section
│   ├── convert_papers.py              # Script chuyển đổi papers/*.pdf -> papers_md/*.md
│   └── <citekey>.md                   # Nội dung Markdown của từng bài báo
└── compiled/                          # [gitignored] Thư mục chứa output khi biên dịch thử (paper.pdf, .aux, .log, ...)
```

---

## 2. Hướng dẫn đọc nội dung khi vào dự án (dành cho Agent)

Khi bắt đầu làm việc trong repo này, agent nên đọc theo thứ tự sau để nắm đúng ngữ cảnh và tiết kiệm context window:

### Bước 1: Nắm trạng thái hiện tại của bản thảo
1. Đọc `paper.tex` để xem cấu trúc tổng thể, package sử dụng, macro định dạng và các mục còn `TODO`.
2. Đọc `related.tex` và `discussion.tex` để biết tiến độ viết từng phần.
3. Chạy `python tools/check_paper.py` để xem danh sách các mục kiểm tra đạt/chưa đạt (abstract, keywords, citations, `TODO`, email placeholder).

### Bước 2: Đọc đề cương gốc để hiểu bài toán và phạm vi
- Đọc `SpecRefer_CongNgheThongTin.pdf` (11 trang) khi cần viết hoặc đối chiếu các phần:
  - **Section 1 (Introduction):** Bối cảnh Spec-Driven Development, tổng quan tài liệu, research gaps, câu hỏi nghiên cứu (RQ1–RQ3), thiết kế nghiên cứu (4 điều kiện thực nghiệm: Free exploration, Index only, Links only, Full SpecRefer).
  - **Section 2–4 (Objectives, Scope, Approach and Method):** 3 thành phần cốt lõi của SpecRefer (Metadata index, Typed traceability links, Purpose-specific retrieval rules) và cách đánh giá RQ1–RQ3, link-maintenance effort.
  - **Section 5–6 & References:** Kế hoạch thực hiện, kết quả kỳ vọng và cam kết liêm chính học thuật về sử dụng AI.
- Lưu ý: Có thể trích xuất văn bản bằng `pdftotext SpecRefer_CongNgheThongTin.pdf -` hoặc đọc theo trang (`pdftotext -f <start> -l <end> SpecRefer_CongNgheThongTin.pdf -`) thay vì đọc toàn bộ PDF cùng lúc.

### Bước 3: Tra cứu tài liệu tham khảo qua `papers_md/` (tiết kiệm token)
- **Không đọc trực tiếp file PDF trong `papers/`** nếu đã có bản Markdown tương ứng.
- Mở `papers_md/INDEX.md` trước để tra `citekey`, số dòng và phạm vi từng mục của bài báo cần kiểm chứng.
- Chỉ đọc đúng khoảng dòng (`StartLine`–`EndLine`) trong `papers_md/<citekey>.md`.
- Đối chiếu key trích dẫn với `Bib_references.bib` (hiện có 24 bài, chia thành 4 nhóm: A. Spec-Driven & Model-Driven Agentic SE, B. Repository-Level Context & Token Cost, C. Hierarchical/Graph/Agentic Retrieval, D. Traceability & Change Impact Analysis).

### Bước 4: Lưu ý quy chuẩn trình bày & biên dịch
- **Quy ước LaTeX của bài báo:**
  - Không dùng in đậm (`\textbf`), in nghiêng (`\textit`, `\emph`) hay gạch chân (`\underline`) trong đoạn văn và câu văn; chỉ giữ định dạng tiêu đề mục.
  - Không viết hoa không cần thiết với danh từ chung ở giữa câu (ví dụ: viết `large language model` thay vì `Large Language Model`, trừ tên riêng/tên hệ thống/viết tắt chuẩn).
  - Không dùng em-dash (`---`) và không dùng bullet (`•`); mọi `itemize` trong `paper.tex` đã được cấu hình dùng dấu gạch đầu dòng `-` qua `\renewcommand{\labelitemi}{-}` và `\renewcommand{\labelitemii}{-}`.
- **Không sửa nhầm file mẫu:** `2025_FU_HCM_SRC_Full paper_APA.tex` và `Presentation.tex` là template tham khảo của ban tổ chức.
- **Biên dịch thử vào `compiled/`:**
  ```powershell
  pdflatex -interaction=nonstopmode -output-directory=compiled paper.tex
  bibtex compiled/paper
  pdflatex -interaction=nonstopmode -output-directory=compiled paper.tex
  pdflatex -interaction=nonstopmode -output-directory=compiled paper.tex
  ```
  *(Lưu ý: `python tools/check_paper.py --build` gọi `latexmk`; nếu máy thiếu `perl`, hãy biên dịch trực tiếp bằng `pdflatex` + `bibtex` như trên rồi chạy `python tools/check_paper.py`.)*
