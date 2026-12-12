# Phân tích phương pháp trong `specrefer-case`

Tài liệu này phân tích **phương pháp tổ chức, triển khai và chỉnh sửa đặc tả (spec) cho coding agent** trong repo `F:\CodeEverything\specrefer-case`. Repo này là case study của đề tài SpecRefer. Phân tích không kiểm tra spec đúng hay sai, và bỏ qua các file rác hoặc file sinh ra khi chạy thử (`result*/`, `oracle*.txt`, `quiz/`, `.experiment/`, `eval/runs/`…).

Nguồn đọc: các nhánh `main`, `origin/source-full`, `refine-usecase`, `import-pool`, `fill-ids`, `links-br`, `create-index`, `origin/create-link` (bản mới nhất, `ca1d7b4`) và bốn nhánh `cond-1-free`, `cond-2-index`, `cond-3-links`, `cond-4-full`.

> [!NOTE]
> Nhánh `create-link` ở local cũ hơn `origin/create-link` 8 commit. Phần phân tích dùng `origin/create-link` vì đây là nơi có runner, skill thí nghiệm v2 và biên bản pilot.

---

## 1. Tóm tắt

SpecRefer coi bộ đặc tả là **một đồ thị file Markdown thường**, để agent chỉ cần các công cụ có sẵn (ls, grep, đọc file) là duyệt được. Phương pháp có ba thành phần cộng thêm vào bộ spec gốc, cùng một quy trình bảo trì:

| Thành phần | Hiện thực trong repo | Nằm ở đâu |
|---|---|---|
| 1. Metadata index | `SPEC_INDEX.md`: bảng phẳng `Path \| IDs \| Role`, một dòng cho mỗi file | gốc repo (nhánh cond), `specs/SPEC_INDEX.md` (nhánh `create-index`) |
| 2. Typed traceability links | front matter YAML `links:` gồm `depends_on` / `required_by` / `related`, mỗi link có `why` | đầu từng file spec |
| 3. Retrieval rules | luật duyệt theo vai trò: consumer theo `depends_on` tối đa 2 bước, maintainer theo `required_by` | `traversal-rules.md`, phần Navigation của skill thí nghiệm |
| 4. Bảo trì link | AI đề xuất, người duyệt, validator phải báo 0 lỗi, ghi changelog, commit có tiền tố | `AGENTS.md`, skill `spec-linker`, `LINK_CHANGELOG.md` |

Repo dùng **git branch làm đơn vị điều kiện thí nghiệm**. Có các nhánh *làm việc* do người và agent sửa tay, và bốn nhánh *điều kiện* `cond-*` do script sinh ra. Bốn nhánh này giống nhau từng byte, chỉ khác ở việc có hay không có index và link. Agent được đo chỉ nhìn thấy một bản xuất sạch của một nhánh cond, kèm đúng một skill retrieval.

---

## 2. Hai nhóm người dùng và hai lớp hướng dẫn

Người xây dựng tách rõ **hai đối tượng agent**, và mỗi đối tượng nhận một bộ hướng dẫn riêng, không trộn lẫn:

| Đối tượng | Vai trò | Hướng dẫn nhận được | Không được thấy |
|---|---|---|---|
| **Agent bảo trì** (maintainer) | soạn spec, đánh link, lập index, lập đề, chạy thí nghiệm | `.agents/AGENTS.md`, `tools/SKILL.md`, skill `spec-linker`, `specrefer-index`, `spec-question`, `spec-answer`, `EXPERIMENTER_NOTES.md` | – |
| **Agent được đo** (subject) | tìm tài liệu cho một task, trả lời câu hỏi kiểm tra | chỉ `spec-retrieval-protocol` (một trong 4 biến thể) và `README.md` tối giản | `AGENTS.md`, `spec-linker`, `eval/`, đáp án, `docs/`, `archive/`, `tools/` |

Mọi file hướng dẫn cho người bảo trì đều nói rõ chúng **không** dành cho agent được đo. `AGENTS.md` mở đầu bằng: *"File này không phải hướng dẫn cho agent đang được đo trong thí nghiệm, và không được đưa vào nhánh `cond-*`"*. `EXPERIMENTER_NOTES.md` dặn: *"Do not put this file inside any repo copy or skill folder the agent can see."*

---

## 3. Lịch sử và cấu trúc nhánh

### 3.1 Dòng phát triển

```mermaid
flowchart LR
    main["main<br/>skeleton + design-v0"] --> sf["source-full<br/>nguồn gốc, chưa ẩn danh"]
    main --> ru["refine-usecase<br/>import + anon + UC-07"]
    ru --> ip["import-pool<br/>thu về flow 1-4, đánh lại UC-01..72"]
    ip --> fi["fill-ids<br/>ID mọi node, tách node, chưa link"]
    fi --> lb["links-br<br/>link BR + skill spec-linker"]
    lb --> cl["create-link<br/>nhánh làm spec + link, nguồn sinh cond"]
    fi --> ci["create-index<br/>skill specrefer-index + SPEC_INDEX"]
    cl -. "make_conditions.py" .-> c1["cond-1-free"]
    cl -.-> c2["cond-2-index"]
    cl -.-> c3["cond-3-links"]
    cl -.-> c4["cond-4-full"]
    c4 -. "index-source mặc định" .-> c2
```

| Nhánh | Vai trò | Quy tắc chính |
|---|---|---|
| `main` | khung repo, `docs/design-v0.md`, templates, `eval/*.yaml` rỗng | không merge hay tag nếu chưa được yêu cầu |
| `source-full` | bản chép đủ 232 file nguồn, **chưa ẩn danh** | chỉ lưu trữ, không merge, repo giữ private |
| `refine-usecase` | import, ẩn danh (`anon:`), quyết định UC-07 | – |
| `import-pool` | nhóm cùng push: thu phạm vi về flow 1–4, đánh lại UC liên tục | luôn `git fetch` trước khi làm |
| `fill-ids` | gắn ID cho mọi node, tách file lớn thành mỗi node một file | **cố ý giữ không có link** để so sánh |
| `links-br` | link đầu tiên (giữa các BR), đưa skill `spec-linker` vào | – |
| `create-link` | nhánh làm việc chính: spec + link + tools + runner | sửa tay được |
| `create-index` | soạn index | sửa tay được |
| `cond-*` | 4 điều kiện thí nghiệm | **không sửa tay**, do script sinh, có thể force-push |

### 3.2 Thay đổi so với thiết kế ban đầu (`design-v0.md` → hiện tại)

Sau khi làm thật, phương pháp được chỉnh ở một số điểm. So sánh này cho thấy các quyết định nào là chủ ý:

| Khía cạnh | `design-v0` (nhánh `main`) | Hiện tại (`create-link`, `cond-*`) |
|---|---|---|
| Miền case | trung tâm thể thao (minh họa) | Pegaxus, vận chuyển ngựa đua (đồ án thật, đã ẩn danh) |
| Chiều ngược | `depended_by`, chỉ `id` | `required_by`, `ref` + `why` bắt buộc ở cả 3 loại |
| Trần `depends_on` | ngầm giới hạn, consumer dừng ở 12 file | **không giới hạn**; chỉ `related` có trần mềm 3 |
| Index | `specs/INDEX.md`, cột `id, path, type, role` | `SPEC_INDEX.md` ở gốc, cột `Path, IDs, Role`, có header `indexed_commit` |
| Định dạng ID | 3 chữ số cố định (`UC-001`) | giữ ID tự nhiên của nguồn (`UC-47`, `BR-033`, `API-F3-ROUTE-PLAN`, `ENT-Transport`) |
| Cách tạo cond | 4 nhánh từ tag `v0-baseline` | 4 commit mồ côi (orphan) sinh bằng `git commit-tree` |
| Trần consumer | 12 file | 2 hop với link; trần an toàn 50 tool call cho cả lượt |

---

## 4. Tổ chức bộ đặc tả (`specs/`)

### 4.1 Nguyên tắc "mỗi file là một node"

Toàn bộ quy ước xoay quanh một ý: **mỗi file `.md` trong `specs/` là một node, và ID nằm ở đầu dòng H1** (`# BR-033: Giới hạn thời gian lái…`). Muốn được như vậy, người xây dựng phải tái cấu trúc nguồn:

```
specs/
  00-overview/        overall.md (OV-01), personas.md (OV-02), entities.md (OV-03), memo.md (OV-04)
  use-cases/use-case-details/flow1..flow4/UC-xx-<slug>.md     72 UC
  business-rules/     BR-xxx.md (73) + incident_manual.md (MAN-01)
  api/flow<N>/API-F<N>-<NHÓM>.md                              34 nhóm API, 175 mã endpoint
  entities/ENT-<Bảng>.md (58) + file .dbml (không phải node)
  requirements/       (rỗng; nguồn không có requirement riêng)
```

| Loại | ID | Tên file | Ghi chú |
|---|---|---|---|
| UC | `UC-01`…`UC-72` | bắt đầu bằng ID | đánh lại liên tục theo flow (flow1 = 01–21, …, flow4 = 63–72) |
| OV | `OV-01`…`OV-04` | **giữ tên cũ** | vì file khác đang nhắc tới tên `overall.md` |
| MAN | `MAN-01` | giữ `incident_manual.md` | tương tự |
| BR | `BR-xxx`, `BR-BOOKING-02` | `BR-xxx.md` | tách từ `business-rules.md` |
| API | `API-F<N>-<NHÓM>` | một nhóm `##` một file | dòng `Mã endpoint: RP1, …` liệt kê mã con |
| ENT | `ENT-<Bảng>` | một bảng data dictionary một file | – |

Một quy tắc đáng chú ý: **mã endpoint (`RP1`, `IV2`) không được làm đích link**. Link phải trỏ tới nhóm API chứa mã đó, còn mã ghi vào `why`. Nhờ vậy độ mịn của đồ thị dừng ở mức file, nhưng index vẫn liệt kê mã ở cột IDs để agent tra ngược được.

### 4.2 Tách node nguyên văn, kiểm chứng từng byte

`tools/split_nodes.py` tách các file lớn (business-rules, api/flowN, data dictionary) thành từng node và **chép nguyên văn từng byte**, giữ cả CRLF/LF. Mỗi file mới có thêm 2–3 dòng đầu (`# ID: tiêu đề`, `Nguồn: archive/split-sources/<file>:<dòng>`, và với API là `Mã endpoint:`). Sau khi tách, script tự kiểm chứng: bỏ các dòng thêm, ghép lại, và so với file gốc từng byte, rồi in `OK`/`FAIL`.

- File gốc được chuyển nguyên trạng vào `archive/split-sources/`, làm bản chụp không được sửa.
- `docs/split-map.md` ghi ánh xạ ID → file mới → file gốc → dòng.
- Những phần không thuộc node nào (lời mở đầu, "Quy ước chung", "Mapping UC → API"…) **không đưa vào `specs/`**, chỉ còn ở archive và được ghi là "chờ nhóm bàn".

### 4.3 Truy vết nguồn gốc (provenance)

`docs/import-notes.md` ghi lại đầy đủ:
- commit nguồn, ngày import, việc chép từ working tree thay vì HEAD, các file chỉ khác ở ký tự xuống dòng;
- bảng ánh xạ thư mục nguồn → đích;
- từng quyết định của chủ tài liệu (UC-07 giữ bản 105 dòng, UC-50 chuyển ra archive, bỏ 11 file BR…), kèm commit tương ứng;
- bảng UC cũ → mới sau khi đánh lại ID.

`docs/inventory.md` được sinh lại bằng regex (`build_inventory.py`), cho mỗi node: ID, đường dẫn, tiêu đề, nguồn, mã endpoint, "nhắc tới" và "được nhắc bởi" (tính trên thân bài, không tính front matter).

### 4.4 Ẩn danh và phạm vi

- `tools/anonymize.py` thay dữ liệu cá nhân bằng placeholder (`<MEMBER_1>`). Mặc định chạy thử (dry-run), thêm `--apply` mới ghi.
- Phạm vi giới hạn ở flow 1–4. Mỗi người bảo trì chỉ sửa trong flow được giao ("Chỉ sửa trong phạm vi flow 3–4 … trừ khi được yêu cầu").

---

## 5. Thành phần 1: Metadata index (`specrefer-index`)

Skill `.agents/skills/specrefer-index/SKILL.md` (nhánh `create-index`) hướng dẫn agent dựng và bảo trì index.

**Định dạng:**
```markdown
# Spec Index
<!-- specrefer-index v1 | indexed_commit: <sha> | files: <N> -->
| Path | IDs | Role |
|---|---|---|
| specs/business-rules/BR-033.md | BR-033 | Business rule: 24-hour continuous driving limit …; open when planning or checking route legs. |
```

**Luật cứng:**
1. Mỗi file spec đúng một dòng, không nhóm, không lồng.
2. **Không bịa ID**: chép đúng như trong file; file không có ID thì ghi `-`.
3. **Role là vai trò, không phải tóm tắt**: theo mẫu `<Loại artifact>: <đặc tả gì>. Open when <tình huống>.`, khoảng 25 từ trở xuống.
4. Không sửa file spec khi làm index.
5. Role chưa chắc thì gắn `[review]`.

**Ba chế độ:** A – dựng mới (dò sơ đồ ID trên tối đa 35 file mỗi loại, xử lý theo lô); B – bảo trì tăng dần dựa trên `git diff <indexed_commit>..HEAD`, với bảng hành động cho thêm/xóa/đổi tên/sửa/tách/gộp file, và **không dựng lại từ đầu**, giữ nguyên role còn đúng để diff gọn; C – chỉ kiểm tra.

**Checker** `check_index.py`: so danh sách file trên đĩa với các dòng trong index (MISSING/STALE), kiểm mỗi ID có xuất hiện nguyên văn trong file và không bị hai file cùng nhận, kiểm header.

Nhánh `create-index` cố ý **xóa thuật ngữ link** ("Remove link terminology from index-only checks", "remove cross-spec references from index experiment") để index độc lập với thành phần link.

---

## 6. Thành phần 2: Typed links (`spec-linker`)

### 6.1 Định dạng

```yaml
---
id: UC-47
links:
  depends_on:
    - ref: API-F3-ROUTE-PLAN
      why: "API RP1: tạo lộ trình BACKUP"
    - ref: BR-048
      why: "BACKUP dùng chung hồ sơ MAIN"
  required_by:
    - ref: UC-59
      why: "Nguồn các lộ trình BACKUP đã lập sẵn"
  related:
    - ref: UC-43
      why: "Lộ trình dự phòng lập sau lộ trình chính"
---
# UC-47: Quản lý lộ trình dự phòng …
```

Link đặt trong front matter, **trước H1**, để đi cùng tài liệu: sửa tài liệu thì thấy link ngay. Thân bài không bị đụng tới.

### 6.2 Phép thử chọn loại link

| Loại | Phép thử |
|---|---|
| `depends_on` | "Nếu agent cài A mà không đọc B, có thể cài sai không?" Có → `depends_on` |
| `required_by` | **Nghịch đảo chính xác** của `depends_on`, sinh máy móc, không tự viết riêng |
| `related` | "B giúp người đọc nhưng không đổi việc A phải làm?" Có → `related`; đối xứng hai chiều |

### 6.3 Luật về độ chính xác

- Phân vân giữa `depends_on` và `related` thì **chọn `related`**, vì link quá mạnh kéo file không liên quan vào ngữ cảnh và vào danh sách review.
- `depends_on` **không giới hạn số lượng**; kiểm soát bằng chất lượng (phải qua phép thử, `why` phải cụ thể). `related` có trần mềm 3 mỗi file.
- `why` bắt buộc ở mọi link, tối đa 12 từ.
- **Link trực tiếp**: có A→B và B→C thì không thêm A→C, trừ khi A tự phụ thuộc C.
- Chỉ link khi có bằng chứng (nhắc rõ, dùng chung tên rule/entity/endpoint, hoặc ràng buộc hành vi rõ ràng); không link chỉ vì cùng chủ đề.
- Không tự trỏ, không trùng đích, không trỏ ra ngoài spec root.

### 6.4 Ba chế độ làm việc

| Chế độ | Khi nào | Bước chính |
|---|---|---|
| A – Bootstrap | chưa có link | đọc theo lớp từ trên xuống (UC → BR/ENT → API → test), đọc trọn từng file; đề xuất `depends_on`/`related`; sinh `required_by` máy móc; đối xứng `related`; chạy validator; viết review summary |
| B – Update | một spec vừa đổi | chỉ sửa link của file đó và các **mirror entry** ở đầu kia; đổi ID thì grep mọi front matter; báo danh sách hàng xóm cần review nội dung, **không sửa thân bài của chúng** |
| C – Audit | kiểm tra | chạy validator, kiểm ngẫu nhiên khoảng 10 link (ưu tiên `why` mơ hồ, file vượt trần, file mồ côi) |

### 6.5 Human-in-the-loop và đo công sức bảo trì

- AI **không bao giờ trình link như bản cuối**: luôn là đề xuất, kèm review summary (số lượng, tối đa khoảng 10 link "cần chú ý", file vượt trần, file mồ côi, vòng lặp, những gì chưa làm).
- `docs/LINK_CHANGELOG.md`: mỗi đợt một khối `## <ngày> — Mode X — <lý do>`, liệt kê `+`/`~`/`-` từng link, mục "Cần người duyệt", và mục **`Human revisions`** (giữ / sửa / bỏ theo từng link). Ví dụ thật: đợt 2 sửa `UC-68, UC-69→MAN-01` từ `depends_on` xuống `related`, bỏ `UC-57 depends_on BR-003` vì UC-57 đã DEPRECATED.
- Tiền tố commit dùng làm dữ liệu đo (RO6): `links:` = AI đề xuất, `links-fix:` = người sửa, `spec-fix:`, `spec-split:`, `tools:`, `docs:`.

### 6.6 Hai validator

| Script | Vai trò |
|---|---|
| `tools/check_links.py` | ràng buộc riêng của repo: ID ở H1, tên file bắt đầu bằng ID (có danh sách ngoại lệ), `id` trong front matter khớp H1, `ref` phải là ID file (không phải mã endpoint), `depends_on` ↔ `required_by` khớp hai chiều, `related` đối xứng, có `why` |
| `.agents/skills/spec-linker/scripts/validate_links.py` | validator chung của skill: ref không phân giải được, thiếu mirror, `related` lệch, self/duplicate, thiếu `why`, trần `related`, vòng `depends_on`, file mồ côi |

Luật: **phải 0 lỗi mới được báo là xong**; cảnh báo chuyển cho người duyệt.

### 6.7 Hình dạng đồ thị hiện tại (`cond-3-links`)

`check_links.py`: 242 tài liệu, 175 mã endpoint, 0 lỗi; `depends_on` 547, `required_by` 547, `related` 122; 214/242 file có link. `validate_links.py`: 0 lỗi, 28 cảnh báo (file mồ côi, chủ yếu là ENT).

| Nguồn → Đích (`depends_on`) | Số |
|---|---|
| UC → BR | 271 |
| UC → ENT | 139 |
| UC → API | 78 |
| BR → BR | 23 |
| API → BR | 20 |
| UC → UC | 14 |
| API → ENT | 2 |

Đồ thị có dạng phân lớp: **UC là nơi tỏa ra** (fan-out), còn BR/ENT/API là nơi **nhiều nút trỏ vào** (fan-in, qua `required_by`). OV không có link; ENT chỉ có `required_by`. `why` trung bình khoảng 7,8 từ, dài nhất 11.

---

## 7. Thành phần 3: Retrieval rules

### 7.1 Luật duyệt chuẩn (`traversal-rules.md`)

**Consumer agent** (cài đặt hoặc trả lời task):
1. Tìm spec đầu vào (entry) theo tên file, ID, heading.
2. Mở trọn từng entry.
3. Theo `depends_on`, dùng `why` để xác nhận, **tối đa 2 hop** tính từ entry.
4. `related`: chỉ mở khi `why` khớp với task; không mở rộng tiếp từ file tới qua `related`.
5. **Không theo `required_by`.**
6. Hết đích trong phạm vi 2 hop thì dừng; vẫn thiếu thì quay về grep và nói rõ link không đủ.

**Maintainer agent** (một spec vừa đổi):
1. Theo `required_by` tối đa 2 hop, nhóm theo hop, mỗi mục kèm `why` và việc cần kiểm.
2. `related`: 1 hop, chỉ lấy khi thay đổi chạm tới điều `why` mô tả.
3. Đích `depends_on` thường không bị ảnh hưởng, trừ khi thay đổi mâu thuẫn với nó.
4. Đây là **xác định ứng viên**, không tự động sửa.

Cùng một đồ thị được dùng theo **hai chiều ngược nhau** cho hai vai trò. Đây là ý cốt lõi của SpecRefer.

### 7.2 Skill thí nghiệm `spec-retrieval-protocol`, sinh từ một template

Để bốn điều kiện chỉ khác nhau ở phần cần đo, người xây dựng **sinh 4 biến thể skill từ một template**:

```
tools/retrieval-skill/
  source/SKILL.template.md      # phần chung, có chỗ trống {{NAV}} và {{FOUND_VIA}}
  build_variants.py             # chứa 4 đoạn Navigation, sinh 4 bản
  conditions/{free,index,links,full}/spec-retrieval-protocol/SKILL.md   # không sửa tay
  EXPERIMENTER_NOTES.md         # không đưa cho agent
```

Phần **giống nhau** ở cả 4 bản:
- *Hard rules*: chỉ đọc; không cài đặt (kể cả khi task nói "implement"); chỉ dùng repo; bỏ qua tài liệu đánh giá nếu thấy; không nói chuyện với người dùng.
- *Phase 1 – Retrieval*: một thuật toán **danh sách chưa giải quyết** (unresolved list). Đọc file được nêu tên; thêm vào danh sách mọi tham chiếu và mọi rule/entity/state/endpoint được dùng mà chưa định nghĩa; với mỗi mục thì mở hoặc bỏ qua (ghi lý do); **dừng ngay khi danh sách rỗng**; tối đa 3 lần tìm cho mỗi mục; trần 50 tool call.
- "Required" chỉ tính file **đã đọc trọn**; điền thừa bị phạt như điền thiếu.
- Báo cáo JSON cố định: `required_artifacts` (kèm `found_via`), `opened_files`, `opened_not_required`, `considered_not_opened`, `gaps`, `stop_reason`, `notes`.
- *Phase 2 – Answer*: chỉ trả lời từ file đã liệt kê; thiếu thì `NOT_FOUND`; không đoán.

Phần **khác nhau** (đây chính là biến can thiệp):

| Điều kiện | Navigation | `found_via` |
|---|---|---|
| `free` | "Không có hướng dẫn về cách tổ chức repo, tự khám phá…" | `named_in_task \| reference_in \| search` |
| `index` | đọc trọn `SPEC_INDEX.md` trước; chọn ứng viên theo IDs/Role; tra ID ra path; Role chỉ là gợi ý; index có thể thiếu thì dùng search | + `index` |
| `links` | không có index; giải thích 3 loại link + 6 luật dùng link (2 hop, `related` theo `why`, không theo `required_by`, hop limit chỉ áp cho link, link chỉ là gợi ý); tìm `ref` bằng search `id:` | + `link:<from-path>` |
| `full` | gộp cả hai: index để tìm điểm xuất phát và phân giải `ref`, link để mở rộng | + `index`, `link:` |

`EXPERIMENTER_NOTES.md` thừa nhận các giới hạn của thiết kế: luật duyệt là **một phần của can thiệp** (nên "links vs free" đo cả link lẫn luật duyệt); độ dài skill chênh nhau (khoảng 1.130 đến 1.520 từ); hop limit không áp cho tham chiếu trong thân bài; số lần quay về search cần được đếm riêng theo từng điều kiện.

---

## 8. Bốn nhánh `cond-*`: cách sinh và bất biến

### 8.1 Bộ sinh `tools/make_conditions.py`

```mermaid
flowchart TD
    A["origin/create-link<br/>specs có links:"] --> S["lọc specs/, bỏ catalog UC"]
    I["origin/cond-4-full hoặc --index-source<br/>SPEC_INDEX.md"] --> P["prepare_index:<br/>bỏ dòng file bị loại, sửa files:,<br/>kiểm thiếu/thừa, đổi Path tính từ gốc"]
    S --> C["clean: bỏ dòng 'Nguồn: archive/...'<br/>và siêu liên kết '](../...)' trong thân bài"]
    C --> B{"điều kiện"}
    P --> B
    B -->|"không link"| X["strip_links: bỏ front matter id/links"]
    B -->|"có link"| Y["giữ front matter"]
    X --> T["git update-index với GIT_INDEX_FILE tạm<br/>→ write-tree → commit-tree (không cha)<br/>→ update-ref refs/heads/cond-*"]
    Y --> T
    T --> K["check(): kiểm bất biến"]
```

Các điểm kỹ thuật:
- Mỗi nhánh là **một commit mồ côi** với message trung tính `docs: specification snapshot`. Agent không đọc được lịch sử để đoán điều kiện.
- Chỉ gồm `README.md` (2 câu, giống nhau ở cả 4 nhánh), `specs/`, và `SPEC_INDEX.md` ở gốc nếu điều kiện có index.
- Cả 4 nhánh đều bị bỏ dòng `Nguồn: archive/...` và siêu liên kết tương đối `](../...)` trong thân bài, để không còn **link ngầm** làm lẫn với điều kiện có link, và không trỏ vào thư mục không tồn tại.
- `strip_links` dừng lại nếu front matter có khóa khác ngoài `id`/`links`, để tránh vô tình xóa metadata khác.
- Script không đụng working tree hay index git đang dùng (dùng `GIT_INDEX_FILE` tạm), không tự push, và từ chối chạy nếu đang đứng trên một nhánh cond.
- Cảnh báo nếu **thân bài ở nguồn link khác thân bài ở nguồn index**, vì index phải được lập trên cùng nội dung.

### 8.2 Bất biến do `check()` kiểm

1. Không có file nào ngoài `README.md`, `SPEC_INDEX.md`, `specs/`.
2. `SPEC_INDEX.md` có mặt đúng theo điều kiện; không còn index nằm trong `specs/`.
3. Danh sách file của 4 nhánh giống hệt `cond-1-free` (trừ index).
4. Mọi file khác `cond-1-free` thì **chỉ được khác ở phần link** (`strip_links(x) == base`).
5. `cond-1-free` không còn link; số file có link khớp với điều kiện.
6. Index của `cond-2` giống từng byte index của `cond-4`; `cond-3` giống từng byte `cond-4` ở mọi file chung.
7. Mỗi nhánh chỉ có 1 commit.
8. Index có ít nhất 200 dòng và mọi path đều tồn tại.

### 8.3 Trạng thái thực tế của 4 nhánh

| Nhánh | Commit | Nội dung | Skill trên nhánh |
|---|---|---|---|
| `cond-1-free` | snapshot + `skills: add free retrieval protocol` | 242 spec, không index, không link | biến thể `free` |
| `cond-2-index` | snapshot + skill index + `tools: use v2 …` | + `SPEC_INDEX.md` (242 dòng) | biến thể `index` v2 |
| `cond-3-links` | snapshot + skill links | spec có `links:` | biến thể `links` |
| `cond-4-full` | snapshot + skill full + `tools: use v2 …` | index + link | biến thể `full` v2 |

Skill trên mỗi nhánh giống từng byte với `tools/retrieval-skill/conditions/<cond>/…` trên `origin/create-link`. Hai nhánh index/full có thêm commit v2, vì bản v1 mô tả index theo định dạng cũ (`Path, ID, Type, Role`), còn bản v2 khớp với định dạng thật (`Path, IDs, Role`, path tính từ gốc, ID có thể là mã endpoint).

> [!WARNING]
> **Chỗ lệch giữa quy tắc và thực tế.** `make_conditions.py --check` yêu cầu mỗi nhánh chỉ có 1 commit và không có file ngoài `specs/`. Nhưng ngày 09/12, cả 4 nhánh được thêm commit `.agents/skills/spec-retrieval-protocol` (biên bản pilot có ghi), nên `--check` sẽ báo lỗi ở trạng thái hiện tại. Nhóm xử lý bằng cách cho runner **xóa `.agents/`** khỏi thư mục chạy rồi nạp skill từ `tools/retrieval-skill/` (commit `73fdf6c`). Kết quả là bản spec agent nhìn thấy vẫn đúng thiết kế, nhưng quy tắc "không sửa tay cond-*" trong `AGENTS.md` và bộ kiểm của script chưa được cập nhật theo.

> [!NOTE]
> Index của nhánh cond mặc định lấy từ `origin/cond-4-full`, tức là từ chính một nhánh được sinh ra. Muốn lấy từ nhánh soạn index (`create-index`, nơi index nằm ở `specs/SPEC_INDEX.md` và thân bài đã bỏ tham chiếu chéo) thì phải truyền `--index-source`. Script hỗ trợ cả hai vị trí, nhưng "nơi chính thức" của index đang nằm trên một nhánh generated.

### 8.4 Quy trình cập nhật

```bash
git switch create-link && git pull && git fetch
python3 tools/make_conditions.py --force          # chỉ push khi báo "0 lỗi"
git push --force-with-lease origin cond-1-free cond-2-index cond-3-links cond-4-full
```
Báo nhóm trước khi force-push. Thêm hoặc đổi tên file spec thì index phải có dòng tương ứng, nếu không script dừng. **Đang chạy thí nghiệm thì không sinh lại**; bản dùng để đo phải gắn tag.

---

## 9. Quy trình chỉnh sửa spec (agent bảo trì)

Gộp từ `AGENTS.md` và `tools/SKILL.md`:

1. `git fetch`, kiểm tra nhánh; lệch với remote thì hỏi trước khi gộp.
2. Chỉ sửa trong phạm vi flow được giao.
3. **Chỉ trích xuất nguyên văn, không suy diễn; chỗ mơ hồ thì dừng và hỏi.**
4. Đề xuất bảng thay thế chính xác `file:dòng | cũ | mới`, **chờ duyệt** rồi mới áp; giữ nguyên CRLF/BOM.
5. Sau khi sửa: chạy `check_links.py` (và `build_inventory.py` nếu đổi ID hoặc tiêu đề); ghi vào `docs/import-notes.md`. Ví dụ: BR-033 đổi 8h → 24h được ghi rõ file, dòng, và nói rằng archive nay khác bản hiện hành.
6. Nếu thay đổi chạm tới quan hệ giữa các file: dùng `spec-linker` Mode B để cập nhật link và mirror, rồi ghi `LINK_CHANGELOG.md`.
7. Commit theo tiền tố; **không thêm dòng ghi công hay trailer của công cụ AI**.
8. Không force-push nhánh nào ngoài `cond-*`; không merge `source-full`.

Kiểm chứng việc tách vẫn còn nguyên văn: tách lại vào thư mục tạm rồi `diff -rq` với `specs/`. Chỉ được khác ở các file đã ghi nhận là sửa sau khi tách, và ở front matter link.

Các commit `spec-fix:` gần đây cho thấy cách làm: *"remove phantom references across UC-01 to UC-72"* (bỏ tham chiếu tới thứ không tồn tại), *"align UC-47 error codes"*. Những chỗ còn mở được để nguyên và ghi lại (`BR-PL-01…05` được nhắc nhưng không có định nghĩa; `RP8` nằm ở 2 nhóm API).

---

## 10. Lớp đánh giá: đề, đáp án, runner

### 10.1 Khung `eval/*.yaml` (từ `main`)

- `tasks.yaml`: task viết **như người dùng thật**, *không nêu hết tài liệu cần thiết*; có trường `mentioned_in_task`.
- `reference_sets.yaml`: `required_artifacts` (cho RQ1/RQ2) và `affected_artifacts` (cho RQ3). Ghi rõ: *"LẬP TRƯỚC khi tạo link. Người lập KHÔNG phải người sinh/review link."*
- `questions.yaml`: câu hỏi chỉ trả lời đúng được khi đã đọc đủ tài liệu.
- `changes.yaml`: kịch bản thay đổi spec cho RQ3 (chiều maintainer).

### 10.2 `spec-question`: lập đề

- Đọc spec từ **bản `cond-1-free`** (không có link) để đề không nghiêng về điều kiện có link.
- Lập `required_artifacts` **trước khi nghĩ câu hỏi**, đi từ nhu cầu của task chứ không gộp từ nguồn của các câu hỏi; mỗi file có `reason`.
- 6 câu cố định: 2 dễ (mỗi câu một BR), 2 trung bình (UC/API), 2 khó (`state` hoặc `error_alt`, cần ghép từ 2 file trở lên).
- Câu trả lời chia thành **ô có kiểu** (`value`/`bool`/`set`, có `accept` cho cách viết khác) để hai người chấm ra cùng một điểm.
- Mỗi câu có `sources.quote` chép nguyên văn; script đối chiếu từng quote.
- Gặp mâu thuẫn trong spec thì **không hỏi**, ghi vào `conflicts`.
- Ví dụ trong skill dùng miền bịa ("mượn sách") để không lộ nội dung thật.

### 10.3 `spec-answer`: kiểm đáp án độc lập rồi chấm

- Pha 1 làm **trong phiên mới, chưa từng thấy đáp án**: chỉ đọc `cau-hoi.txt` và spec `cond-1-free`, trả lời kèm trích dẫn.
- Pha 2: `quiz.py compare` đối chiếu với đáp án dự kiến; mỗi chỗ lệch được phân loại (đáp án sai / cùng nghĩa khác chữ / câu mơ hồ / spec tự mâu thuẫn); người duyệt xong mới chốt `dap-an.json`.
- Thừa nhận: hai bên khớp nhau chưa chắc đã đúng, vì cùng một mô hình dễ mắc cùng một lỗi.
- Chấm: `value`/`bool` được 0 hoặc 1; `set` = số phần tử đúng / số phần tử của hợp hai tập. Sửa đáp án thì **chấm lại mọi bài**.

### 10.4 Runner: cô lập agent được đo

`run_retrieval.py` (một lượt, báo cáo JSON) và `run_test.py` (3 lượt):

| Biện pháp cô lập | Cách làm |
|---|---|
| Không chạy trong repo | `git archive cond-*` ra thư mục tạm |
| Chỉ một skill | xóa `.agents/` có sẵn, chép đúng biến thể vào `.claude/skills/` |
| Không bị cấu hình ngoài chi phối | `--setting-sources project`, `--strict-mcp-config`, bỏ biến môi trường `CLAUDE*`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` |
| Chỉ đọc | `--tools Read,Grep,Glob,Skill` |
| Giới hạn chi phí | `--max-budget-usd 1.5`, timeout 900 giây |
| Đo từ log, không tin lời agent | file đã đọc = các lần gọi `Read` trong `stream-json`; token lấy từ `result.usage` |
| Xác nhận skill đã nạp | dừng nếu `spec-retrieval-protocol` không có trong `init.skills` |

`run_test.py` sửa đầu ra của skill ngay lúc chạy (`adapt_skill`): lượt 1 chỉ trả lời `OK` (thu thập tài liệu, không báo cáo); lượt 2 tắt công cụ và hỏi đã lấy file nào; lượt 3 tắt công cụ và đưa 6 câu hỏi. Chế độ `--du-tai-lieu` đưa sẵn đúng các file bắt buộc để **thử chính bộ đề** trước khi đo. Kết quả: Haiku, Sonnet và Opus đều đạt 1,00, nghĩa là đề trả lời được khi có đủ tài liệu.

### 10.5 Ghi chép pilot (`docs/bien-ban-2026-12-08.md`)

Biên bản ghi rõ số liệu, **lý do chưa được dùng số liệu** (danh sách file bắt buộc chưa ai duyệt, và được lập *sau* khi đã có link bởi phiên đã xem link, trái với `reference_sets.yaml`; mới 2 task; Claude Code tự cập nhật giữa chừng), các câu hỏi cần giảng viên quyết, và việc tiếp theo (tắt auto-updater, gắn tag cho cond, chạy mỗi ô ít nhất 3 lần). Biên bản không chứa đáp án hay danh sách file bắt buộc. Tài liệu nhạy cảm (`eval/quiz/`, `eval/runs/*.session.jsonl` có email người chạy) được ghi rõ là không commit.

---

## 11. Các nguyên tắc thiết kế xuyên suốt

1. **Plain Markdown + git, không hạ tầng ngoài.** Agent dùng công cụ có sẵn; mọi cấu trúc (index, link) đều là văn bản, diff và review được.
2. **Tách lớp can thiệp khỏi nội dung.** Index là một file riêng; link nằm trong front matter, tách khỏi thân bài; script bỏ hoặc giữ chúng một cách máy móc. Thân bài spec giống nhau từng byte ở cả 4 điều kiện.
3. **Không gian lận trong đo lường.** Nhánh orphan với message trung tính; README giống nhau; bỏ link ngầm trong thân bài; prompt giống nhau; tên skill giống nhau; số liệu lấy từ log; đề lập từ bản không có link; người lập reference set không được xem link.
4. **Bounded by design.** `why` ≤ 12 từ, Role khoảng 25 từ trở xuống, `related` ≤ 3, 2 hop, dừng khi danh sách chưa giải quyết rỗng, trần 50 tool call. Lý do được nêu: mở rộng đồ thị làm tăng nhiễu, và thêm ngữ cảnh không tự động làm kết quả tốt hơn.
5. **AI đề xuất, người quyết.** Link, sửa spec, đáp án đều qua bước duyệt; changelog và tiền tố commit biến công sức duyệt thành dữ liệu đo được.
6. **Single source of truth + generator.** Skill thí nghiệm sinh từ template; nhánh cond sinh từ `create-link`; inventory và split-map sinh bằng script. Quy tắc chung: không sửa tay file sinh ra.
7. **Nguyên văn và truy vết được.** Tách node từng byte có kiểm chứng; archive là bản chụp; mọi quyết định đều ghi file, dòng và commit.
8. **Dừng và hỏi khi mơ hồ.** Câu này lặp lại trong `AGENTS.md`, `tools/SKILL.md`, `spec-linker` ("If unclear, ask one short question"), `spec-question` ("Không rõ task là gì thì hỏi").

---

## 12. Nhận xét về phương pháp

**Điểm mạnh**
- Thiết kế thí nghiệm kỹ: bốn điều kiện đúng kiểu 2×2 (index × link), bất biến được kiểm bằng code thay vì quy ước miệng.
- Hai vai trò dùng cùng một đồ thị theo hai chiều; `required_by` sinh máy móc nên không lệch với `depends_on`.
- Các giới hạn được ghi ngay trong `EXPERIMENTER_NOTES.md` và biên bản (luật duyệt là một phần của can thiệp, độ dài skill khác nhau, reference set lập muộn).

**Điểm cần lưu ý**
- Bộ kiểm `make_conditions --check` và quy tắc "không sửa tay cond-*" chưa khớp với việc skill đã được commit lên nhánh cond (xem §8.3).
- Index chính thức đang nằm trên nhánh generated (`cond-4-full`). Nhánh `create-index` có phiên bản riêng, thân bài khác, nên phải theo dõi cảnh báo "thân bài khác nhau".
- Phủ link chưa đều: 28 file mồ côi (chủ yếu ENT, toàn bộ OV); `LINK_CHANGELOG` ghi nhiều link được người duyệt "chấp nhận theo đề xuất của AI", nên dữ liệu `links-fix` hiện còn mỏng.
- Có hai runner với hai định dạng đầu ra (JSON một lượt và 3 lượt OK/hỏi/quiz). `adapt_skill` thay đổi skill lúc chạy, nên skill agent thực sự thấy trong `run_test.py` khác văn bản commit ở phần định dạng báo cáo.
- Trần 50 tool call, quy tắc 3 lần tìm, và việc chọn đầu vào cho pha trả lời vẫn đang là "quyết định mở" chờ pilot.
