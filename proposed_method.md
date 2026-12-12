# Proposed Method Figure and Edits (Section III)

## 1. Hình cấu trúc repository của SpecRefer (Fig. 1 mới)

![Structure of a SpecRefer specification repository](Figures/fig_method_overview.png)

| File | Vai trò |
|---|---|
| [fig_method_overview.tex](Figures/fig_method_overview.tex) | Mã nguồn TikZ (standalone; font Times + Courier giống IEEEtran; đơn sắc giống các hình kết quả) |
| [fig_method_overview.pdf](Figures/fig_method_overview.pdf) | Bản vector dùng trong `paper.tex` |
| [fig_method_overview.png](Figures/fig_method_overview.png) | Bản xem trước 300 dpi |

Biên dịch lại sau khi sửa hình:

```powershell
pdflatex -output-directory=Figures Figures/fig_method_overview.tex
```

Các thành phần trong hình (thuần cấu trúc repository, không mô tả quy trình chạy của agent và không gắn miền bài toán):

| Vùng | Nội dung | Mục |
|---|---|---|
| Trên trái (`SPEC_INDEX.md`) | Header siêu dữ liệu và bảng phẳng `Path \| IDs \| Role` (một dòng cho mỗi file đặc tả) | III-B |
| Trên phải (`Specification file`) | Giải phẫu một file đặc tả tách rõ 2 lớp: YAML front matter (lớp cấu trúc, tô xám nhạt) và Markdown body (nội dung gốc, giữ nguyên) | III-C |
| Khung dưới (`Inter-file traceability graph`) | Đồ thị liên kết có kiểu giữa các file trừu tượng (`SPEC-A`..`SPEC-D`, `SPEC-R`): `depends_on`, bản phản chiếu `required_by`, và `related` đối xứng | III-C |
| Cột phải (`Legend`) | Chú giải thống nhất cho cả cấu trúc file lẫn loại liên kết, không lặp lại nhãn trên đồ thị | III-B, III-C |

## 2. Chỉnh sửa phần Method trong `paper.tex`

Chỉ cần sửa 2 chỗ ở mục III-A. Mọi mục khác trong Section III giữ nguyên (quy trình duyệt của consumer/maintainer đã có ở Table II).

### Sửa 1: III-A, câu nối tới hình (đoạn "The framework consists of ...")

Trước:

```latex
... supported by an AI-assisted, human-reviewed maintenance and automated validation workflow (Section~\ref{sec:method-maintenance}). The prototype packages these rules as reusable agent skills ...
```

Sau:

```latex
... supported by an AI-assisted, human-reviewed maintenance and automated validation workflow (Section~\ref{sec:method-maintenance}). Fig.~\ref{fig:method-overview} illustrates the resulting repository structure, showing how the flat metadata index, per-file YAML front matter, and typed inter-file traceability graph form a domain-agnostic structure layer separated from untouched Markdown specification bodies. The prototype packages these rules as reusable agent skills ...
```

### Sửa 2: III-A, chèn môi trường figure ngay sau đoạn trên (trước `\subsection{Metadata Index}`)

```latex
\begin{figure}[t]
\centering
\includegraphics[width=0.96\linewidth]{Figures/fig_method_overview.pdf}
\caption{Structure of a \textsc{SpecRefer} specification repository. A flat repository-level index (\texttt{SPEC\_INDEX.md}) maps paths, identifiers, and opening roles to individual specification files, while each file separates its YAML front matter (structure layer) from its untouched Markdown body. Typed front matter links (\texttt{depends\_on}, mirrored \texttt{required\_by}, and symmetric \texttt{related}) connect specification files into an explicit, domain-agnostic traceability graph.}
\label{fig:method-overview}
\end{figure}
```
