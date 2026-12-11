# Dàn ý bài báo FedExec-SQL

Dàn ý của bài viết mới, theo khung 5 section của thầy
(`mentor-guideline-feedback/1-FedExec-SQL-Outline.pdf`; owner duyệt
ngày 2026-12-11). Bài được viết mới từ dàn ý này, không ghép từ bản
cũ: mỗi section viết một mạch từ mục tiêu và các bước của nó. Bản cũ
(khung 8 section, tag `v5`) chỉ là nguồn dữ kiện đã kiểm (số, citation,
định nghĩa, setting), không phải nguồn cấu trúc, thứ tự đoạn hay câu
chữ; chỗ tra ở mục 8. Claim id (A1 đến E3) là của `CLAIMS.md`. Dàn ý
nói mỗi section dẫn người đọc qua những bước nào và mỗi bước dùng gì;
nó không phải câu chữ của bài. Chỗ bài khác outline của thầy: mục 7.

## 0. Các phase

Bài đi qua bốn phase; mỗi phase làm nội dung rõ thêm một mức. Trạng
thái là một trong: xong, chờ duyệt, đang làm, chưa bắt đầu.

| # | Phase | Nội dung của phase | Trạng thái |
|---|---|---|---|
| 1 | Khung bài | Bài nói gì: research problem và bốn research question của thầy, bốn contribution, problem formulation, khung 5 section và số trang | xong |
| 2 | Mạch lập luận | Mỗi section: mục tiêu, các bước lập luận người đọc đi qua và thứ mỗi bước dùng (float, claim, citation), điểm phải giữ | xong |
| 3 | Viết từng đoạn | Văn của từng đoạn, viết mới theo bước lập luận của nó | chờ duyệt |
| 4 | Trình bày bài | Bài đã dàn trang: hình, bảng, phương trình, format của CMC; bốn statement và author block | chưa bắt đầu |

Viết mới nghĩa là gì ở phase 3.

Owner, 2026-12-11: bài được viết ngay theo dàn ý này; các hàng đang chờ
kết quả (mục 6) là `??`, và phần liên quan được sửa hoặc viết lại khi
có số.

- Người viết nhận dàn ý của cả section, các bảng và macro đã sinh, và
  các dòng claim; viết section đó một mạch từ đầu tới cuối.
- Văn của bản cũ được đưa kèm làm nguồn dữ kiện cho những gì dàn ý nhắc
  tới. Người viết không giữ thứ tự đoạn, câu mở, câu chuyển hay cách
  chia đoạn của bản cũ, và không chép câu.
- Thứ tự viết: Section 3, rồi Section 4, rồi Section 2, rồi Section 1,
  Section 5 và abstract (ba phần cuối tóm tắt các phần trước nên viết
  sau cùng).
- Mỗi đoạn trong `sections/*.tex` mang một dòng comment `%% P <id>` ngay
  trước nó, với id của bước lập luận mà đoạn làm (ví dụ `%% P 3.4.1`,
  `%% P A` cho abstract). Đoạn làm hai bước ghi cả hai id; bước được
  tách thành hai đoạn thì mỗi đoạn mang cùng id. Trang viết bài
  (`paper/notes/tools/writing_page.py`) dùng marker để ghép văn với
  bước.

## Câu chuyện

Trong federated Text-to-SQL, mỗi client giữ câu hỏi, gold SQL và
database của mình. Federated SFT học từ gold SQL; model không sinh
query khi train và không kết quả execution nào vào loss. Database ở
client kiểm được query do model sinh: chạy chúng tại chỗ cho sample
correct và incorrect mà client tự label. FedExec-SQL đưa nguồn
supervision đó vào federated training: sau warm-up, mỗi round client
sample từ global model, execute, ghép pair và train bằng preference
optimization; server average LoRA adapter. Bài trả lời bốn câu hỏi:
cách này có hơn federated SFT không, hiệu quả ra sao khi client
heterogeneous, framework thêm bao nhiêu communication và computation, và
mỗi thành phần đóng góp gì.

## 1. Cấu trúc và ngân sách trang

Khung của thầy, 5 section. Cột v1 ghi số trang của nội dung tương ứng
trong bản cũ (tag `v5`, 21 trang); cột v2 là ngân sách của bài mới.
Trạng thái của một section: dàn ý, đang viết, đã viết, đã check.

| # | Section | Subsections | Floats | v1 | v2 | Trạng thái |
|---|---|---|---|---|---|---|
|   | Title, abstract, keywords | | | trang 1 | trang 1 | đã viết |
| 1 | Introduction | không chia | Fig. 1 | 2 | 2 | đã viết |
| 2 | Related Work | 2.1 Natural Language to SQL Generation; 2.2 Execution-Guided Text-to-SQL Learning; 2.3 Federated Learning for Language Models; 2.4 Preference Optimization for Language Models; 2.5 Research Positioning | Table 1 | 2 | 2 | đã viết |
| 3 | Methodology | 3.1 Problem Formulation; 3.2 Overall Architecture; 3.3 Federated Model Initialization; 3.4 Client-Side SQL Generation; 3.5 Client-Side SQL Execution and Feedback Evaluation; 3.6 Execution-Based Preference Pair Construction; 3.7 Local Preference Optimization; 3.8 Federated Aggregation of Client Updates; 3.9 Training Algorithm | Fig. 2, Algorithm 1 | 6 | 5.5 | đã viết |
| 4 | Experimental Setup and Results | 4.1 Experimental Research Questions; 4.2 Datasets and Federated Data Partitioning; 4.3 Implementation Details; 4.4 Baseline Methods; 4.5 Evaluation Metrics; 4.6 Results; 4.7 Ablation Studies; 4.8 Analysis and Discussion | Table 2 đến 8, Fig. 3, Fig. 4 | 7 | 7.5 | đã viết |
| 5 | Conclusion | không chia | | trang 18 | 0.5 | đã viết |
|   | Statements, references | | | 4 | 3.5 | dàn ý |
|   | Tổng | | | 21 | 21 |  |

- Title giữ nguyên: "FedExec-SQL: A Federated Learning Framework for
  Text-to-SQL with Preference Optimization from Client-Side Execution".
- Section 4.6 chia theo RQ: 4.6.1 (RQ1), 4.6.2 (RQ2), 4.6.3 (RQ3); 4.7
  trả lời RQ4.
- 12 phương trình đánh số, Eq. 1 đến 12, đều ở Section 3.
- Bài mới giữ trong 21 trang. Nếu vượt: Fig. 4 gộp vào Fig. 3 thành
  hàng thứ hai, rồi Table 6 gộp vào Table 4.
- Không có Supplementary Materials và không pointer nào tới tài liệu
  khác cho kết quả; bài trỏ về repo code cho code và tái hiện (4.3 và
  Availability statement). Những gì bài không in nằm ở `extended.tex`
  (mục 5).
- Tag: `v4` là bản đã gửi thầy (tối 2026-12-09); `v5` là bản khung 8
  section ngay trước lần viết mới này.
- Mỗi section mở bằng một đoạn dẫn ngắn trước subsection đầu tiên.

Phí: CMC không giới hạn số trang; phí gồm 15 trang, mỗi trang thêm 100
USD. Trang viết bài vẽ mốc này với nhãn Trần 15 trang; đó là số trang
phí đã gồm, không phải giới hạn.

## 2. Problem formulation (3.1)

- K client; client k giữ D_k gồm n_k bộ ba (câu hỏi q, database d, gold
  SQL y*). Một client có thể giữ nhiều database; mọi training data ở lại
  client. Gold SQL là bắt buộc.
- Prompt x gồm câu hỏi, biểu diễn dạng text của database và evidence
  của benchmark nếu có (evidence của BIRD). Một prompt format dùng chung
  cho training, sampling và evaluation.
- Model `π_θ` là pretrained model đóng băng cộng LoRA adapter θ; chỉ θ
  được client train và gửi.
- exec(y, d) là kết quả của query y trên d; `ŷ_θ(x)` là output được
  decode. EX(y, y*; d) bằng 1 khi SQL trích từ y trả cùng kết quả với
  gold SQL theo quy tắc so của benchmark, bằng 0 trong các trường hợp
  còn lại. Mục tiêu: `θ⋆ = argmax_θ E[EX(ŷ_θ(x), y⋆; d)]`, kỳ vọng trên
  phân phối `D_new` của các database chưa dùng khi train (Eq. 1).
- Cùng phép so, áp tại client trên database của nó, cho label 1
  (correct) hoặc 0 (incorrect) của sample.
- Decoding và EX là rời rạc, nên training dùng loss khả vi. Objective
  của round t là `F^t(θ) = sum_k p_k^t L_k^t(θ)` với weight đã chuẩn
  hóa (Eq. 2). Ở warm-up round, `L_k^t` là NLL của gold SQL chuẩn hóa
  theo token length và `p_k^t = n_k / sum_j n_j`. Ở preference round,
  `L_k^t` là DPO term cộng NLL term trên các pair `P_k^t` dựng từ sample
  của global model đầu round, cũng là reference model, và
  `p_k^t = |P_k^t| / sum_j |P_j^t|`.

Bảng ký hiệu ở `TERMS.md`.

## 3. Research questions (4.1)

Research problem (lời của thầy, bỏ cụm "and execution environments"):
"How can multiple clients collaboratively improve a shared Text-to-SQL
model by exploiting locally generated SQL execution feedback and
preference optimization, while preserving database privacy and
addressing heterogeneous schemas and data distributions?" Bài nêu nó ở
cuối phần gap của Section 1.

Bốn RQ của thầy, đúng thứ tự; RQ1 và RQ4 nguyên văn. RQ2 bỏ chữ
"handling"; RQ3 hỏi overhead của framework thay vì mức giảm nhờ LoRA
(owner, 2026-12-11; mục 7). Bài trả lời từng câu như nó
được hỏi; khi bằng chứng chưa trả lời được thì bằng chứng thiếu được
gọi tên và chạy, câu hỏi không được viết lại. Bốn chủ đề này trùng với
các loại câu hỏi mà 30 bài federated cùng loại trả lời nhiều nhất: hơn
baseline federated cùng mốc centralized và local, heterogeneity, cost
của framework, đóng góp của từng thành phần (`LAB_LOG.md`, 2026-12-11;
`research_notes/Federated papers cơ chế tương tự/`).

| RQ | Câu hỏi | Trả lời ở | Claims | Còn chờ |
|---|---|---|---|---|
| RQ1 | Does execution-guided preference optimization improve Text-to-SQL generation performance compared with conventional federated SFT? | 4.6.1; Table 2, Fig. 3, Table 3 | A1 đến A6, C1, D1, D2, D4 | R12, R13, R17 |
| RQ2 | How effective is the proposed framework when clients hold heterogeneous, non-IID database distributions? | 4.6.2; Table 4, 5, 6 | D3, D6, A7, C6, D5 | R14, R16 |
| RQ3 | What communication and computational overhead does LoRA-based federated preference optimization incur? | 4.6.3; Table 7, Fig. 4 | E1, E2, E3 | không |
| RQ4 | What are the contributions of client-side execution feedback, preference construction, and federated aggregation to the overall performance? | 4.7; Table 8 | B9, B11, B4, B1, B3, B10, B5, B7, B6 | R6, R15 |

Claim mới của lần viết này (D6, E3, B11) và các claim đổi phạm vi
(D5, B6, E1 nay được nêu trong bài) vào `CLAIMS.md` trước khi viết
(mục 6).

## 4. Mạch lập luận

Mỗi section có ba phần.

- Mục tiêu: điều người đọc hiểu được sau section.
- Các bước người đọc đi qua, mỗi bước một dòng có id: người đọc hiểu gì
  sau bước đó, rồi thứ nó dùng (float, claim, citation key). Số ghi ở
  đây để biết bước nào mang số nào; trong bài số đi qua macro.
- Phải giữ: yêu cầu cấu trúc, claim và limit của nó (trỏ tới
  `CLAIMS.md` và các file trong `checks/`, không chép lại), số hoặc
  hình bắt buộc.

Quyền biên tập của người viết, chung cho mọi section:

- Gộp hoặc tách đoạn, đổi vị trí chi tiết phụ và tự viết câu chuyển.
  Một đoạn có thể làm hai bước; một bước có thể cần hai đoạn.
- Muốn đổi mục tiêu, đổi ý của một bước hoặc mở rộng claim thì đề xuất
  ở đây trước khi viết.

Mỗi ý nói ở đâu. Ý nào bài cần ở nhiều section thì có một chỗ nói đủ;
các chỗ khác chỉ dùng một vế.

| Ý | Nói đủ ở | Chỗ khác |
|---|---|---|
| Federated SFT không execute gold SQL, model không sinh query khi train | 1.3, Fig. 1 (a) | abstract (một vế) |
| Research problem | 1.5 | abstract (setting và gap); 5.1 |
| Upload một LoRA adapter và một số đếm, bằng FedAvg SFT | 3.8.2 (thiết kế), 4.6.3.1 (kích thước đo được) | abstract; 1.6; contribution 3; 5.1 |
| Global model của round là nguồn sample và reference chung | 3.4.1 (sample), 3.7.1 (reference) | abstract; 1.6; contribution 3; 2.5.1 và Table 1; 3.2.1 |
| Warm-up cho nhiều câu hỏi có sample correct hơn | 3.3.2, kèm số | 1.6; 4.8.3 |
| FedDPO là gì | 2.4.4 (như đã công bố), 4.4.2 (như chạy ở đây) | 1.5; 4.6.1.2 (pair cố định có execution label) |
| Execution error giảm khoảng một nửa | 4.6.1.4, cột execution error của Table 2 | abstract; contribution 4; 5.1; 4.8.1 diễn giải |
| Method cao hơn centralized SFT | 4.6.1.2, kèm số | abstract |
| Client heterogeneity của setting | 1.4 (challenge), 4.2.2 (partition) | 4.6.2 (kết quả); contribution 4 |
| Client update đồng hướng ở preference round đầu | 4.6.2.4, Table 6 | 4.8.2 diễn giải |
| Các nghiên cứu trước đo gì về non-IID khi train từ pretrained model | 2.3.4 | không chỗ nào khác (4.6.2 nêu số của bài, không cite) |
| Database không có row không cho pair | 3.5.3 | 3.6.1 (điều kiện qualify) |
| TS kiểm tra gì | 4.5.1 | 4.6.1.5; 4.7.2; 4.8.3 |
| Test của các so sánh chính | 4.5.2 (cách test) | 4.6.1.1, 4.6.1.2, 4.6.1.5 (kết quả, bằng lời) |
| Round thứ năm của FedAvg SFT | 4.4.1 | 4.6.1.3 và Fig. 3 (EX); 4.6.3.3 và Fig. 4 (cost) |
| Method so với preference round tại một site | 4.7.3, Table 8 | 4.8.2 (một vế) |
| Computation thêm của preference round | 3.8.2 (việc gì), 4.6.3.2 (đo được) | 5.2 (một vế trong limitations) |
| Limitations và extensions | 5.2, 5.3 | không chỗ nào khác |
| Ví dụ của Fig. 1 | 1.3 | 3.4.1, 3.5.1, 3.6.1 trỏ tới hình |

### Abstract (một đoạn, trang 1, không citation)

Mục tiêu: trong một đoạn, người đọc biết bài toán, cách làm và câu trả
lời của bài trên bốn trục: accuracy, client heterogeneity,
communication, computation.

1. Setting: các tổ chức không chia sẻ được database hay câu hỏi có
   annotation vẫn train chung một small Text-to-SQL model bằng federated
   fine-tuning.
2. Gap: federated SFT train trên gold SQL (định nghĩa ở lần nhắc đầu)
   mà không dùng kết quả execution; database của mỗi client là thêm một
   nguồn supervision, vì client kiểm được query của model có trả gold
   result hay không.
3. Method: FedExec-SQL. Sau warm-up round FedAvg SFT, ở mỗi preference
   round client sample query từ global model được broadcast, execute tại
   chỗ, ghép sample correct với sample incorrect của cùng câu hỏi và
   train bằng DPO với model được broadcast làm reference chung, cộng một
   term tăng likelihood của sample correct; server average LoRA adapter.
4. Kết quả về accuracy: sau 4 round với Qwen2.5-Coder-1.5B-Instruct,
   gain EX so với FedAvg SFT là 5.02 điểm trên BIRD dev (trung bình 3
   training seed) và 3.49 trên Spider test; execution error giảm khoảng
   một nửa trên cả hai benchmark; EX cao hơn centralized SFT trên data
   gộp. Dùng: A1, C1, A5.
5. Kết quả về federated setting: gain giữ qua các client partition và
   số client; mỗi client upload một LoRA adapter, một phần nhỏ của full
   model, bằng lượng upload của FedAvg SFT. Dùng: D3, E1.

Phải giữ:

- Một đoạn, không citation, 200 đến 400 từ (CMC); mỗi abbreviation viết
  đầy đủ ở lần dùng đầu.
- Hai số gain (5.02 trung bình ba seed, 3.49) và "khoảng một nửa" bằng
  chữ; không số kết quả nào khác.
- Không viết rằng method giảm computation so với FedAvg SFT.

### 1 Introduction (2 trang, có Fig. 1)

Mục tiêu: người đọc đi theo đúng thứ tự của thầy: background và
motivation, research challenges, research gaps kết bằng research
problem, objectives, contributions; và hiểu rằng database ở mỗi client
kiểm được SQL do model sinh, nguồn supervision mà federated SFT không
dùng.

- 1.1 Background: Text-to-SQL và small language model. Text-to-SQL cho
  người dùng hỏi database bằng ngôn ngữ tự nhiên; open model đã
  fine-tune có sẵn, và model 0.5 đến 1.5 billion tham số chạy được trên
  phần cứng của một tổ chức nhưng vẫn cần training cho task. Dùng:
  `li2024codes`, `li2025omnisql`, `sheng2025slmsql`.
- 1.2 Background: privacy và federated learning. Train centralized đòi
  gộp câu hỏi, gold SQL và database, thứ các tổ chức như bệnh viện hay
  ngân hàng không chia sẻ được; mỗi tổ chức lại có ít câu hỏi có
  annotation. Federated learning cho các tổ chức train một model chung
  bằng cách trao đổi model update, data ở lại tại chỗ; "federated
  Text-to-SQL" được định nghĩa một lần ở đây. Dùng: `mcmahan2017fedavg`.
- 1.3 Background: giới hạn của SFT, với Fig. 1. Federated SFT tối thiểu
  NLL của gold SQL; model không sinh query khi train và gold SQL không
  được execute, nên không kết quả execution nào vào loss. Hai dữ kiện:
  gộp gold SQL cho centralized SFT thêm dưới một điểm EX so với FedAvg
  SFT; sau 4 round FedAvg SFT, 268 trên 1,534 prediction của BIRD dev
  vẫn không chạy được. Ví dụ của Fig. 1 trên một câu hỏi BIRD train:
  một sample chạy không lỗi nhưng trả kết quả khác gold SQL, và client
  nhận ra điều đó bằng cách so hai kết quả trên database của mình.
  Dùng: Fig. 1, `li2023bird`, `yu2018spider`; A5, C1.
- 1.4 Research challenges, một đoạn, bốn ý theo thứ tự của thầy. Data
  privacy: schema, câu hỏi và kết quả execution có thể nhạy cảm, nên
  không rời client. Execution-based supervision: query sinh ra có thể
  đúng cú pháp mà sai nghĩa, chỉ execution trên database mới phân biệt
  được. Client heterogeneity: mỗi client có schema, workload SQL và
  phân phối câu hỏi riêng. Federated preference optimization: preference
  learning phải chạy qua nhiều client mà không gộp preference dataset
  hay bản ghi execution.
- 1.5 Research gaps, kết bằng research problem. Ba gap của thầy, mỗi
  gap một câu gắn với hướng nghiên cứu của nó: preference optimization
  centralized cần training data và pair ở một site; federated learning
  hiện có average update của SFT và không dùng execution feedback ở
  client; các cách execution-guided cho Text-to-SQL chưa xử lý
  preference learning giữ data tại chỗ qua các client heterogeneous.
  FedDPO được nêu là train trên preference dataset có sẵn với một
  reference model cố định. Đoạn kết bằng research problem (mục 3).
  Dùng: `ni2023lever`, `papicchio2025think2sql`, `yao2026arctic`,
  `zhai2025excot`, `tao2024codelutra`, `rafailov2023dpo`,
  `zhang2023fl4sp`, `ye2024openfedllm`.
- 1.6 Research objectives và FedExec-SQL. Năm objective của thầy viết
  thành văn, mỗi objective đi liền cách FedExec-SQL đạt nó: framework
  federated giữ database tại client; client sinh pair từ execution
  feedback của chính mình (sample từ global model được broadcast, label
  bằng gold result); small language model được tối ưu bằng preference
  learning local (DPO term trên pair và NLL term trên sample correct,
  ghi công bằng citation), sau warm-up FedAvg SFT vì một câu hỏi cần
  một sample correct mới có pair; global model tốt lên dưới phân phối
  non-IID của client; communication và số parameter phải train ở
  client giảm nhờ parameter-efficient fine-tuning (client chỉ train và
  gửi một LoRA adapter). Dùng: `tao2024codelutra`, `pang2024irpo`, `hu2022lora`.
- 1.7 Contributions. Bốn bullet có nhãn đậm, theo bốn contribution của
  thầy, không pointer tới section:
  1. Federated Text-to-SQL framework: các client cùng tối ưu một model
     mà không chia sẻ database hay bản ghi execution; "to our
     knowledge", method federated Text-to-SQL đầu tiên dùng execution
     tại client làm nguồn supervision.
  2. Execution-based preference construction: client tự sinh candidate
     preferred và rejected từ execution feedback local, không cần
     preference dataset có sẵn.
  3. Federated preference optimization: DPO local kết hợp với
     aggregation của server; lịch federated mở bằng warm-up rồi làm mới
     pair và reference ở mỗi communication round, model được broadcast
     là nguồn sample và reference chung của mọi client, upload bằng
     FedAvg SFT.
  4. Comprehensive evaluation trên bốn trục: accuracy (đúng hai số:
     5.02 trên BIRD dev, trung bình 3 training seed, và 3.49 trên
     Spider test; execution error còn khoảng một nửa, bằng chữ),
     robustness với client heterogeneity, communication efficiency,
     computational cost. Dùng: A1, C1, D3, E1, E2.
- 1.8 Roadmap. Các section còn lại theo thứ tự, một câu.

Phải giữ:

- Thứ tự của thầy: background, challenges, gaps, objectives,
  contributions; viết thành văn, không thành list (trừ contributions).
  Gap đứng trước objectives; research problem là câu cuối của 1.5.
- "First" chỉ ở contribution 1, kèm "to our knowledge", trong phạm vi
  federated Text-to-SQL (limit 5 của `CLAIMS.md`).
- Số của section: 268 trên 1,534 và "dưới một điểm" ở 1.3; đúng hai số
  ở contribution 4; "khoảng một nửa" bằng chữ. Không số cost hay
  ablation.
- Client heterogeneity là challenge của setting mà RQ2 đo; bài không
  claim một cơ chế riêng xử lý nó và không viết rằng method khắc phục
  non-IID.
- Objective thứ năm nói về parameter-efficient fine-tuning: mức giảm ở
  communication và ở số parameter được train; không câu nào viết rằng
  LoRA giảm thời gian train hay memory, hay rằng method giảm
  computation so với FedAvg SFT (mục 7).
- Không có gap về naive aggregation (mục 7).
- CodeLutra chỉ được cite (bằng số) ở 1.5 và ở vế DPO term cộng NLL
  term của 1.6; không câu nào gọi một bài trước là "closest", hay viết
  "as in", "follows", "builds on" về nó.
- Câu về federated SFT nói model không sinh query khi train và gold SQL
  không được execute; không viết rằng không query nào được execute
  (prompt Spider đọc ba row mẫu mỗi bảng, `checks/01_checks.md`, mục 1).
- Caption Fig. 1: N = 10 sample, 8 correct (7 trong đó là SQL 1, sample
  correct còn lại là một query khác, không vẽ trong hình), 1 incorrect
  result (SQL 2), 1 execution error (SQL 3); SQL 1 là sample correct
  trong cả M = 2 pair.

### 2 Related Work (2 trang, có Table 1)

Mục tiêu: người đọc thấy bốn hướng theo thứ tự của thầy (Text-to-SQL,
execution-guided learning, federated learning cho language model,
preference optimization), mỗi hướng làm gì và giả định gì, và chỗ của
FedExec-SQL trong Table 1.

- 2.0 Đoạn dẫn. Bốn hướng liên quan tới việc client train chung một
  model Text-to-SQL bằng execution feedback; preference optimization nối
  chúng bằng cách biến đánh giá output của model thành training pair.
- 2.1.1 Từ neural parser tới pretrained model. Spider và BIRD đánh giá
  parser trên database không có khi train; schema linking nối từ trong
  câu hỏi với table và column của schema chưa thấy; RAT-SQL
  (relation-aware self-attention encode câu hỏi và schema cùng nhau) và
  RESDSQL (pretrained model, tách schema linking khỏi việc sinh SQL
  skeleton). Dùng: `yu2018spider`, `li2023bird`, `wang2020ratsql`,
  `li2023resdsql`.
- 2.1.2 LLM và small language model. Một câu về các method prompt LLM
  lớn cho Text-to-SQL (ý của thầy); CodeS và OmniSQL fine-tune open
  language model; SLM-SQL adapt small language model bằng reinforcement
  learning với execution reward. Ý kết: các method này giả định câu hỏi,
  gold SQL và database ở cùng một site. Dùng: `pourreza2023dinsql`,
  `gao2024dailsql`, `li2024codes`, `li2025omnisql`, `sheng2025slmsql`.
- 2.2.1 Execution lúc inference. Execution-guided decoding và
  self-correction dùng kết quả execution để loại hoặc sửa candidate (ý
  của thầy); verifier hoặc outcome reward model train trên execution
  label rerank candidate; trong các cách này generator không đổi. Dùng:
  `wang2018egd`, `chen2024selfdebug`, `ni2023lever`,
  `tritto2026gradesql`.
- 2.2.2 Execution supervise generator. Method dựa trên GRPO kết hợp
  execution reward với term về format, syntax hoặc partial credit;
  ExeSQL kết hợp sinh lặp, lọc theo execution và preference training cho
  SQL dialect ngoài SQLite. Ý kết, cũng là giới hạn của training
  centralized: train ở một site có các database dùng để execute. Dùng:
  `papicchio2025think2sql`, `yao2026arctic`, `pourreza2025reasoningsql`,
  `zhang2025exesql`.
- 2.3.1 FedAvg và non-IID. FedAvg cân update theo số training example;
  data của client không IID; Dirichlet partition tạo label skew để
  nghiên cứu heterogeneity; FedProx (proximal penalty) và FedCO (label
  skew trong image classification dưới Dirichlet partition). Dùng:
  `mcmahan2017fedavg`, `li2022niidbench`, `li2020fedprox`, `wu2026fedco`.
- 2.3.2 Federated fine-tuning với PEFT và LoRA. Client cần cập nhật và
  trao đổi bao nhiêu tham số; OpenFedLLM dùng LoRA để client chỉ train
  và trao đổi adapter; LESFT dùng LoRA trong kiến trúc split federated
  cho model Qwen2.5 nhỏ; câu mở cite một survey về federated learning
  với LLM. Dùng: `hu2022lora`, `ye2024openfedllm`, `huang2026lesft`,
  `jiang2026fedllmsurvey`.
- 2.3.3 Federated Text-to-SQL. Zhang et al.: tám dataset single-domain
  cho tám client, fine-tune T5-base trên gold SQL local, FedAvg, FedOPT
  và FedProx với loss-reduction reweighting, đánh giá bằng exact string
  match. Dùng: `zhang2023fl4sp`.
- 2.3.4 Non-IID khi train từ pretrained model. Người đọc biết các
  nghiên cứu trước đã đo gì về ảnh hưởng của client data non-IID khi
  federated training bắt đầu từ một pretrained model. Nguyen et al.:
  pretrained initialization thu hẹp khoảng cách giữa client data IID và
  non-IID (image classification và next-word language modeling). Weller
  et al.: với pretrained multilingual model, partition mỗi client một
  ngôn ngữ đổi kết quả ít. Luo et al.: trong federated fine-tuning code
  LLM cho program repair, heterogeneity của code ở client có ảnh hưởng
  negligible so với IID. FedAgent: reinforcement learning cho LLM
  agent giữ mức khi client khác nhau về phân phối task, và giảm khi
  environment của các client phản hồi khác nhau. Mỗi finding nêu kèm
  task của nó; đoạn chỉ mô tả, không nói gì về setup hay kết quả của
  bài. Dùng: `nguyen2023where`, `weller2022pretrained`,
  `luo2026fedrepair`, `chen2026fedagent`; fact row AW, AX, AY, AH.
- 2.4.1 RLHF và DPO. Một câu về RLHF (ý của thầy); DPO học từ response
  preferred và dispreferred với reference model, không cần reward model.
  Dùng: `ouyang2022instructgpt`, `rafailov2023dpo`.
- 2.4.2 Dựng và làm mới pair. Tập pair có thể cập nhật khi model đổi:
  Lanchantin et al. (tạo lại pair định kỳ hoặc liên tục từ model hiện
  tại); iterative reasoning preference optimization (sample mới mỗi
  iteration, pair theo độ đúng của đáp án cuối, reference là model của
  iteration trước, NLL term chuẩn hóa theo độ dài trên response
  preferred). Dùng: `lanchantin2025bridging`, `pang2024irpo`.
- 2.4.3 Preference từ execution, ở một site. PLUM (sample code chạy
  trên test sinh ra); CodeLutra (sample lặp từ model hiện tại, label
  bằng execution, DPO term cộng likelihood term trên output correct);
  các round sau của ExCoT (output Text-to-SQL sample từ model, kiểm
  bằng execution); Liu et al. (pair dựng một lần từ SFT model, plain
  DPO). Ý kết: data và phương tiện execute output ở một site. Dùng:
  `zhang2024plum`, `tao2024codelutra`, `zhai2025excot`, `liu2025cotdpo`.
- 2.4.4 Federated preference optimization, hai đoạn. Đoạn một: FedDPO
  của OpenFedLLM (pair có sẵn ở client, reference cố định, chỉ DPO
  loss); các bản personalized (preference dataset cố định, head hoặc
  LoRA adapter riêng ở client); FedBiscuit (phần federated học chọn giữa
  response theo preference của người, server train DPO trên pair sinh
  một lần). Đoạn hai: method federated cho task kiểm chứng được: PubSwap
  và Fed-GRPO (correctness reward, GRPO), FedAgent (rollout policy hiện
  tại trong environment của client, GRPO hoặc PPO), Fed-SE (trajectory
  thành công làm target maximum likelihood, average LoRA adapter). Ý
  kết: các task này ngoài Text-to-SQL. Dùng: `ye2024openfedllm`,
  `zhu2026fedpdpo`, `jiang2026pfeddpo`, `wu2025fedbiscuit`,
  `nayak2026pubswap`, `guo2026fedgrpo`, `chen2026fedagent`,
  `chen2025fedse`.
- 2.5.1 Research positioning, với Table 1. Theo đoạn positioning của
  thầy: FedExec-SQL khác các method federated Text-to-SQL hiện có ở chỗ
  dùng execution của SQL tại client làm nguồn preference supervision,
  nên client cải thiện việc sinh SQL bằng preference optimization local
  trong khi vẫn tham gia federated training. Trong các method federated
  của Table 1, chỉ FedExec-SQL train model Text-to-SQL chung trên
  execution label tính ở client; mỗi preference round dùng global model
  server broadcast để dựng lại pair của mọi client và làm reference
  chung. Table 1 có sáu hàng (Zhang et al., FedDPO, PubSwap, Fed-GRPO,
  Fed-SE, FedExec-SQL) và năm cột: task, client supervision, preference
  pair, objective, reference model. Dùng: Table 1;
  `checks/02_related_table1_rows.md`; limit 5.

Phải giữ:

- Tên năm subsection là của thầy. Các ý thầy liệt kê mà bản cũ chưa có
  (LLM-based method, execution-guided decoding, self-correction, RLHF)
  vào mỗi ý một câu, sau khi có fact row.
- CodeLutra mô tả một lần, ở 2.4.3, bằng một câu trung tính giữa PLUM,
  ExCoT và Liu et al. Table 1 chỉ có method federated.
- Mỗi câu về một bài có fact row (`checks/02_related_rows.md`,
  `checks/02_related_table1_rows.md`); không từ xếp hạng một bài trước
  so với method.
- 2.5 không nhắc lại claim "first" (contribution 1 giữ nó).

### 3 Methodology (5.5 trang, có Fig. 2 và Algorithm 1, Eq. 1 đến 12)

Mục tiêu: người đọc có bài toán và notation, rồi theo được framework
theo đúng chín bước của thầy, từ khởi tạo tới thuật toán đầy đủ; mỗi
kiến thức nền (LoRA, FedAvg, DPO) được định nghĩa ở chính bước dùng nó,
đủ để tái hiện mà không mở tài liệu khác.

- 3.0 Đoạn dẫn. Client dùng database local biến query do model chung
  sinh ra thành supervision, train local và gửi server một adapter
  update.
- 3.1.1 Setting. K client, D_k gồm n_k bộ ba (q, d, y*) với gold SQL;
  client có thể giữ nhiều database; mọi training data ở lại; prompt x
  gồm câu hỏi, biểu diễn text của database và evidence của benchmark;
  một prompt format cho training, sampling và evaluation; `π_θ` là
  pretrained model đóng băng cộng LoRA adapter θ.
- 3.1.2 Correctness và mục tiêu. exec(y, d) và `ŷ_θ(x)`; EX(y, y*; d)
  theo quy tắc so của benchmark; `θ⋆` tối đa EX kỳ vọng trên database
  chưa dùng khi train (Eq. 1); cùng phép so cho mỗi client label 1 hoặc
  0 của sample trên database của nó.
- 3.1.3 Objective của round. Decoding và EX rời rạc nên training dùng
  loss khả vi; `F^t(θ)` là trung bình có trọng số `p_k^t` của loss
  client `L_k^t` (Eq. 2); hai loại round khác nhau ở `L_k^t` và `p_k^t`.
- 3.2.1 Overall architecture, với Fig. 2. Server giữ global adapter và
  broadcast nó đầu mỗi round; client giữ data và database. T_w round
  đầu là warm-up; các round sau là preference round với bốn bước ở
  client (sample, execute, pair, train) rồi aggregation ở server. Mặc
  định T = 4, T_w = 2, 1 local epoch mỗi round, N = 10, M = 2. Sampling
  và execution ở đầu round, nên client train trên một tập pair cố định
  mà không truy cập database nữa. Dùng: Fig. 2.
- 3.3.1 Khởi tạo với LoRA. LoRA thêm ma trận low-rank vào các linear
  layer chọn trước, pretrained weight đóng băng; mọi client bắt đầu từ
  cùng một adapter khởi tạo; adapter là phần duy nhất được train và
  trao đổi. Dùng: `hu2022lora`.
- 3.3.2 Warm-up round. Một câu hỏi cần ít nhất một sample correct mới
  có pair, nên T_w round đầu chạy FedAvg SFT: client tối thiểu NLL của
  gold SQL chuẩn hóa theo token length (Eq. 3), server average theo quy
  tắc của 3.8. Số: sample cho cả 9,428 câu hỏi BIRD train ở năm client;
  trong các câu hỏi có ít nhất một sample label được, 4,035 không có
  sample correct với pretrained model, còn 2,698 sau 2 warm-up round.
  Dùng: `mcmahan2017fedavg`; B5.
- 3.4.1 Client-side SQL generation. Sample từ global model của round lộ
  ra lỗi nó đang mắc đầu round đó (Fig. 1); mỗi câu hỏi client rút N
  output ở temperature 1, tối đa 256 new token, giữ output lặp trong
  multiset Y(x) (Eq. 4). Dùng: Fig. 1.
- 3.5.1 Execution và feedback. Gold result là đích để so; với sample
  không bị cắt, client trích SQL và execute trên d mở read-only; sample
  correct khi hai kết quả khớp theo quy tắc EX của benchmark; execution
  error khi trích SQL thất bại, query không chạy hoặc quá thời gian;
  execution error và incorrect result đều nhận label incorrect (Fig.
  1). Dùng: Fig. 1.
- 3.5.2 Sample không được label. Sample bị cắt không được label; gold
  SQL không chạy hoặc quá thời gian thì mọi sample của câu hỏi đó không
  được label; label c(y) chia sample thành hai multiset `Y+(x)` và
  `Y−(x)` (Eq. 5, 6).
- 3.5.3 Database không có row. Vài database của Spider train có schema
  mà không có row; query khác nhau có thể cùng trả kết quả rỗng, nên
  câu hỏi trên các database này không vào pairing.
- 3.6.1 Pair construction. Câu hỏi qualify khi database có row và
  sample có cả hai label; client rút đều M sample từ mỗi multiset, có
  hoàn lại chỉ khi multiset có ít hơn M sample, rồi ghép theo thứ tự
  rút (Fig. 1); M pair mỗi câu hỏi cho mọi câu hỏi trọng số bằng nhau
  trong một local epoch; câu hỏi không có pair không vào loss term nào
  ở round đó; ký hiệu `Q_k^t` và `P_k^t`, `|P_k^t| = M |Q_k^t|` (Eq. 7,
  8). Dùng: Fig. 1.
- 3.6.2 Dựng lại pair mỗi round. Ở mỗi preference round client sample
  lại mọi câu hỏi từ `π_{θ^{t−1}}`; khi global model đổi, câu hỏi chưa
  cho pair ở round trước có thể qualify, không thêm communication.
- 3.7.1 DPO với reference chung. DPO so likelihood tương đối của output
  preferred y+ và rejected y− dưới `π_θ` với dưới `π_ref`, với scale β
  và sigmoid σ (Eq. 9). Global model là điểm so chung của mọi client:
  client bắt đầu từ `θ^{t−1}` và đóng băng `π_ref = π_{θ^{t−1}}` cho
  round t. Dùng: `rafailov2023dpo`.
- 3.7.2 Local objective. Objective là DPO loss (preference term) cộng
  NLL term trên sample correct (ghi công bằng citation); loss mỗi pair
  dùng sequence log-probability cộng theo token và lấy trung bình qua
  các pair của round (Eq. 10, 11); term thứ hai là λ lần NLL của Eq. 3
  với y+ thay y*, chuẩn hóa theo |y+|; β = 0.1, λ = 1; preference term
  tính trên cả hai output đầy đủ, còn execution label lấy từ SQL được
  trích. Dùng: `tao2024codelutra`, `pang2024irpo`.
- 3.7.3 Hai term làm gì. Preference term dùng y− để model ưu tiên sample
  correct hơn sample có execution error hoặc incorrect result; vì phụ
  thuộc hiệu của hai log-ratio, loss có thể giảm cả khi likelihood của
  y+ giảm; NLL term trực tiếp đẩy likelihood của y+ lên.
- 3.8.1 Aggregation. Client gửi `θ_k^t` và một số đếm; server average
  các adapter với weight `p_k^t` (Eq. 12): số câu hỏi n_k ở warm-up, số
  pair `|P_k^t|` ở preference round; client không có pair không gửi
  update và có `p_k^t = 0`. Dùng: `mcmahan2017fedavg`.
- 3.8.2 Cái gì được trao đổi, cái gì ở lại. Mỗi client có update gửi
  một adapter và một số đếm, cùng kích thước update của FedAvg SFT; câu
  hỏi, database, gold SQL, sample, kết quả execution, label và pair ở
  lại client; preference round thêm việc local: sinh N n_k sample,
  execute SQL để label, rồi 1 epoch train trên `P_k^t`. Dùng: E1, E2.
- 3.9.1 Training algorithm, với Algorithm 1. Toàn bộ procedure trong
  một thuật toán: khởi tạo, T_w warm-up round, rồi preference round với
  các bước của 3.4 đến 3.8; văn đi qua thuật toán trong một đoạn ngắn,
  không lặp lại các định nghĩa. Dùng: Algorithm 1.

Phải giữ:

- Tên chín subsection là của thầy. Section không có phần "Preliminaries"
  riêng: LoRA ở 3.3.1, FedAvg SFT ở 3.3.2, DPO ở 3.7.1, quy tắc average
  ở 3.8.1, mỗi thứ định nghĩa một lần.
- Mỗi bước theo thứ tự: làm gì, vì sao, rồi phương trình. Ví dụ của
  Fig. 1 được kể ở 1.3; 3.4 đến 3.6 trỏ tới hình.
- Bốn bước đánh số trên Fig. 2 (Sample, Execute, Pair, Train) khớp 3.4
  đến 3.7.
- CodeLutra chỉ được cite ở objective (3.7.2), cùng `pang2024irpo`.
- Cái thuộc về bài là thiết kế federated: communication round là đơn vị
  làm mới, global model được broadcast là nguồn sample và reference
  chung. Không câu nào trình bày việc làm mới pair từ model hiện tại,
  tự nó, là mới (`CLAIMS.md`, mục 2; `checks/01_checks.md`, mục 3).
- Không viết rằng prompt "chỉ có schema" (prompt Spider có ba row mẫu
  mỗi bảng, `checks/01_checks.md`, mục 1). Notation theo `TERMS.md` (q
  là câu hỏi, x là prompt). Từ của code ("execution reuse", "the
  labeler") không xuất hiện.
- 12 phương trình đánh số: Eq. 1 mục tiêu, Eq. 2 objective của round,
  Eq. 3 SFT, Eq. 4 sample, Eq. 5 và 6 label, Eq. 7 và 8 pair, Eq. 9
  DPO, Eq. 10 và 11 local objective, Eq. 12 aggregation.
- Computation thêm của preference round: việc gì ở 3.8.2, số đo ở
  4.6.3.

### 4 Experimental Setup and Results (7.5 trang, Table 2 đến 8, Fig. 3 và 4)

Mục tiêu: người đọc biết bốn RQ, setup đủ để tái hiện, rồi nhận câu trả
lời của từng RQ bằng lời, đọc được mà không cần mở bảng; bảng mang các
con số. 4.6 trả lời RQ1 đến RQ3, 4.7 trả lời RQ4, 4.8 diễn giải.

- 4.0 Đoạn dẫn. So các method federated trên BIRD và Spider ở cùng số
  communication round; kết quả sau T = 4 round trừ khi một so sánh ghi
  round khác.
- 4.1.1 Research questions. Bốn RQ của thầy, đúng lời ở bảng mục 3, thành list
  (bảng ở mục 3 của file này); mỗi RQ kèm một vế nói nó được đo bằng
  gì.
- 4.2.1 Dataset. BIRD cho mọi baseline, partition và ablation; Spider
  cho base model và tập evaluation thêm; số câu hỏi và database của
  BIRD train và Spider train; BIRD dev (1,534 câu hỏi) vì test set của
  BIRD không công khai; Spider test (2,147 câu hỏi); database của train
  và evaluation rời nhau. Model train trên Spider train được đánh giá
  thêm trên Spider dev (1,034) và hai variant: Spider-Syn (thay từ liên
  quan tới schema bằng từ đồng nghĩa chọn tay, 1,034) và
  Spider-Realistic (bỏ tên column tường minh khỏi câu hỏi, 508). Dùng:
  `li2023bird`, `yu2018spider`, `gan2021spidersyn`,
  `deng2021realistic`.
- 4.2.2 Federated partition. Mỗi database cùng mọi câu hỏi của nó ở một
  client, nên schema của các client rời nhau trong mọi partition, kể cả
  IID; mỗi câu hỏi của hai tập train được chấm easy, medium, hard hoặc
  extra-hard theo tiêu chí của script Spider (BIRD parse bằng sqlglot);
  database chia bốn tier theo tỷ lệ câu hard và extra-hard; theo
  NIID-Bench, tier là partition label và tỷ lệ database của client
  trong mỗi tier rút từ Dirichlet; α nhỏ hơn cho độ khó khác nhau nhiều
  hơn giữa các client. Partition non-IID chính α = 0.1, 5 client cho
  mỗi tập train; cho RQ2, BIRD train thêm α = 0.5 với 5, 10 hoặc 20
  client, và partition IID chia đều database ngẫu nhiên; mọi client
  tham gia mọi round, trừ một setup partial participation trên
  partition 10 client, nơi mỗi round rút ngẫu nhiên 5 client. Dùng:
  `li2022niidbench`.
- 4.3.1 Model và prompt. Model chính Qwen2.5-Coder-1.5B-Instruct; cho
  RQ1 thêm Qwen2.5-Coder-0.5B-Instruct và DeepSeek-Coder-1.3B-Instruct
  (họ khác); prompt trình bày schema bằng `CREATE TABLE`, thêm evidence
  của câu hỏi (BIRD) hoặc ba row mẫu mỗi bảng (Spider); đó là prompt
  evaluation của Qwen2.5-Coder, phỏng theo format của Chang và
  Fosler-Lussier. Dùng: `hui2024qwen25coder`, `guo2024deepseekcoder`,
  `chang2023prompt`.
- 4.3.2 Training. LoRA rank 16, alpha 32, trên module attention và
  feed-forward (q, k, v, o, gate, up, down projection); server average
  hai LoRA factor riêng; dropout 0.05 ở SFT round và 0 ở preference
  round; giới hạn sequence 7,168 token cho model chính. AdamW; learning
  rate 0.0002 cho SFT (kể cả local và centralized SFT) và 5e-05 ở
  preference round; SFT 16 example mỗi update, weight decay 0.01,
  cosine schedule, learning-rate warm-up 0.03 số update; preference
  round 16 pair mỗi update, weight decay 0.0001, cosine schedule,
  warm-up 0.1 số update. Dùng: `loshchilov2019adamw`.
- 4.3.3 Evaluation, seed, phần cứng và phần mềm. Greedy decoding, tối
  đa 256 new token, không repetition penalty; training seed 0 mặc định,
  FedAvg SFT và method thêm seed 1 và 2 cho so sánh chính trên BIRD
  dev; seed 42 cho client partition. Client chạy lần lượt trên một GPU
  (NVIDIA RTX A5000, 24 GB), labeling dùng 16 CPU thread; vLLM cho
  sampling và evaluation; Python, PyTorch, Transformers và PEFT kèm
  version; repo trong Availability statement chứa code, prompt cùng
  chat template, client partition và setting training và evaluation.
  Dùng: `kwon2023vllm`.
- 4.4.1 Baseline SFT. Cùng base model, cấu hình LoRA, prompt và
  decoding evaluation với method. No training; Local SFT (mỗi client
  một adapter, 3 epoch); Centralized SFT (gộp data, 3 epoch);
  FedAvg SFT, conventional federated SFT của RQ1, train T round và
  chung T_w round đầu với method, thêm round thứ năm trên cả hai
  benchmark; FedProx SFT trên partition non-IID chính của hai tập
  train, μ = 0.01 từ implementation của OpenFedLLM. Dùng: `mcmahan2017fedavg`,
  `zhang2023fl4sp`, `li2020fedprox`, `ye2024openfedllm`.
- 4.4.2 FedDPO. Scheme của OpenFedLLM: pair cố định, reference cố định,
  chỉ DPO loss. Client không có preference dataset, nên FedDPO nhận các
  pair của preference round đầu của method: hai method chung warm-up
  model, sample, execution label và M ở round T_w + 1, và ở round đó
  chỉ khác nhau ở NLL term; sau đó FedDPO giữ các pair đó và global
  model của round đó làm reference; dùng setting của preference round,
  tổng T round kể cả warm-up. Dùng: A6.
- 4.4.3 Method tại một site. Hàng tham chiếu, không phải baseline:
  centralized SFT 2 epoch trên data gộp, rồi hai preference round trên
  data gộp, cùng setting với method; nó cho biết federation lấy mất bao
  nhiêu của cả method.
- 4.5.1 Accuracy. EX trên greedy prediction, time limit 30 s trên BIRD
  (query và gold SQL cùng nhau) và 60 s trên Spider (mỗi query);
  prediction là execution error khi không chạy được theo tiêu chí của
  3.5 hoặc bị cắt ở token limit của evaluation; mức độ khó theo nhãn
  của BIRD dev và script của Spider. TS, vì một query sai có thể khớp
  gold result trên một database; TS đòi kết quả khớp qua các biến thể
  nội dung database; Spider dev, Spider-Syn và Spider-Realistic dùng
  chung database của Spider dev nên cả ba dùng official test suite của
  Spider dev. Dùng: `zhong2020testsuite`.
- 4.5.2 Test. Ghép outcome của hai method trên cùng câu hỏi, exact
  McNemar test hai phía cho mỗi so sánh chính, Holm correction qua các
  so sánh được test. Dùng: `mcnemar1947note`, `holm1979simple`.
- 4.5.3 Cost. Communication: số byte một client upload mỗi round.
  Computation: GPU time của sampling và training, thời gian labeling
  trên CPU, peak VRAM khi train.

RQ1 (4.6.1). Does execution-guided preference optimization improve
Text-to-SQL generation performance compared with conventional federated
SFT?

- 4.6.1.1 Câu trả lời, với Table 2. Có. Ở seed 0 method cao hơn FedAvg
  SFT 6.19 điểm EX trên BIRD dev và 3.49 trên Spider test, ở mọi mức độ
  khó; ba training seed trên BIRD dev: mean EX từ 43.63 lên 48.65, gain
  trung bình 5.02, từ 4.18 đến 6.19, độ lệch chuẩn 1.04 (FedAvg SFT) và
  0.25 (method); gain significant ở mức 0.05 trên hai benchmark và ở
  từng seed (exact McNemar, Holm). Dùng: Table 2; A1, A3.
- 4.6.1.2 Các baseline còn lại của Table 2. FedProx SFT gần bằng FedAvg
  SFT trên BIRD dev và method cao hơn cả hai; so với FedDPO (pair cố
  định của preference round đầu) method cao hơn 3.26 và 4.89;
  centralized SFT trên data gộp thêm dưới một điểm so với FedAvg SFT và
  method cao hơn nó 5.47 và 3.17 (so sánh hai model, không so hai nguồn
  supervision); các gain này significant. Trên Spider test, hàng
  FedProx SFT và hàng local SFT chờ R12 và R13 (`??`); khi có số, câu
  về FedProx SFT và local SFT nêu cho cả hai benchmark. Hàng method tại
  một site (4.4.3) chờ R17 (`??`) trên hai benchmark; bước nêu khoảng
  cách giữa method federated và hàng đó bằng giá trị đo được. Dùng:
  Table 2; A5, A6.
- 4.6.1.3 Theo round, với Fig. 3. Từ cùng warm-up adapter, một
  preference round tăng EX nhiều hơn một SFT round nữa (BIRD dev 3.52
  so với 0.98); FedAvg SFT không tăng thêm sau round 3 và đến round 5
  vẫn thấp hơn method sau 4 round trên cả hai benchmark; gain không đến
  từ việc train thêm. Dùng: Fig. 3; A2, A4.
- 4.6.1.4 Execution error, với cột execution error của Table 2. Khoảng
  một nửa: 268 xuống 128 (BIRD dev), 173 xuống 84 (Spider test); nêu
  như một quan sát. Dùng: Table 2; C1.
- 4.6.1.5 Base model và tập evaluation khác, với Table 3. Gain trên
  Spider test giữ với hai base model khác: 2.10 với
  Qwen2.5-Coder-0.5B-Instruct, 5.40 với DeepSeek-Coder-1.3B-Instruct;
  cả hai significant. Gain giữ trên Spider dev và hai variant, dưới cả
  EX và TS; nhỏ nhất ở Spider dev (2.51 EX, 2.42 TS), lớn nhất ở
  Spider-Syn (3.87 EX, 3.67 TS). Dùng: Table 3; D1, D2, D4.

RQ2 (4.6.2). How effective is the proposed framework when clients
hold heterogeneous, non-IID database distributions?

- 4.6.2.1 Qua các partition, với Table 4. Method cao hơn FedAvg SFT
  trên cả bốn partition của BIRD train (IID; α = 0.5 với 5 và 10
  client; α = 0.1 với 5 client), 4.57 đến 6.19 điểm EX trên BIRD dev,
  và cao hơn centralized SFT ở mọi partition. Table 4 thêm hai hàng
  đang chờ (`??`): α = 0.5 với 20 client (R16) và partition 10 client
  với 5 client mỗi round (R14); số setup và khoảng gain của câu này
  cập nhật khi có số. Dùng: Table 4; D3.
- 4.6.2.2 Skew, số client và participation. Gain giữ khi skew mạnh lên và khi số
  client tăng: ở cùng 5 client, EX của cả hai method gần như nhau giữa
  IID và α = 0.1 (FedAvg SFT 42.50 và 42.57; method 48.37 và 48.76); ở
  α = 0.5, từ 5 lên 10 client method vẫn hơn FedAvg SFT 5.28 điểm
  (FedAvg SFT 44.65 và 41.46, method 49.22 và 46.74). Văn nêu các giá
  trị của Table 4 và không nêu nguyên nhân cho mức thấp hơn ở 10
  client. Hai ý thêm khi có số: hàng 20 client đặt cạnh 5 và 10 client
  ở cùng α (R16); trên partition 10 client, hàng 5 client mỗi round
  đặt cạnh hàng mọi client tham gia (R14). Câu mở của bước chỉ giữ
  nguyên nếu hai hàng mới cho thấy vậy; nếu không, bước nêu giá trị đo
  được. Dùng: Table 4; D3, D6.
- 4.6.2.3 Theo client, với Table 5. Không client nào train một mình đạt
  mức của model chung (local SFT 34.16 đến 39.50 trên BIRD dev; Spider
  test chờ R13). Ở mọi
  client của hai partition chính, tỷ lệ sample correct cao hơn và tỷ lệ
  sample có execution error thấp hơn ở preference round thứ hai so với
  round đầu, dù các client rất khác nhau về số câu hỏi và số pair; văn
  không nêu số từng client, bảng mang chúng. Dùng: Table 5; A7, C6.
- 4.6.2.4 Client update, với Table 6. Ở preference round đầu, update
  của các client đồng hướng: mean cosine 0.31 trên BIRD và 0.27 trên
  Spider, trong khi FedAvg SFT ở cùng round là 0.01 và 0.00, SFT ở
  setting của preference round 0.09 và 0.07, chỉ NLL term 0.08 và 0.04;
  ở preference round thứ hai giá trị của method là 0.05 và 0.04. Văn
  chỉ nêu số của Table 6 (hai setup chính); khoảng qua các setup khác
  ở notes. Dùng: Table 6; D5.

RQ3 (4.6.3). What communication and computational overhead does
LoRA-based federated preference optimization incur?

- 4.6.3.1 Communication, với Table 7. Client chỉ train và gửi adapter:
  18.5 triệu trên 1.54 tỉ parameter, 73.9 MB so với 3,087.4 MB của full
  model mỗi lượt upload (2.4%); lượng upload bằng FedAvg SFT ở cả hai
  loại round, nên preference round không thêm communication; sample,
  label và pair không rời client. Dùng: Table 7; E1.
- 4.6.3.2 Computation preference round thêm, với Table 7. Preference
  round thêm sampling và labeling local; qua 4 round GPU time tăng 27%
  (BIRD) và 12% (Spider) so với FedAvg SFT; CPU labeling trung bình
  65.6 và 1.1 phút mỗi client qua hai preference round, trên BIRD phần
  lớn là query chạm time limit. Dùng: Table 7; E2.
- 4.6.3.3 Accuracy theo cost, với Fig. 4. Với round thứ năm, GPU time
  của FedAvg SFT gần bằng method trên BIRD (173.0 so với 175.8 phút
  mỗi client) và vượt method trên Spider (123.5 so với 110.8), như
  Fig. 4 vẽ và Table 7 in cho method, trong khi EX vẫn thấp hơn
  5.80 và 4.28 điểm; theo lượng upload, method sau 3 round đạt 46.22
  trên BIRD dev, FedAvg SFT sau 5 round là 42.96. Dùng: Fig. 4, Fig. 3;
  E2, E3.

RQ4 (4.7). What are the contributions of client-side execution
feedback, preference construction, and federated aggregation to the
overall performance?

- 4.7.1 Client-side execution feedback và preference term, với Table 8.
  Ba bậc ở cùng setting training, từ cùng adapter của round 2, mỗi bậc
  thêm một thứ: FedAvg SFT ở setting của preference round (43.09 BIRD
  dev, 75.08 Spider test); thêm execution label, chỉ NLL trên sample
  correct (45.24, +2.15; 76.94, +1.86); thêm preference term, tức
  method (48.76, +3.52; 78.20, +1.26). Trên BIRD dev execution error
  đứng yên ở bậc giữa (228 và 228) và chỉ giảm khi có preference term
  (128). Dùng: Table 8; B9, B11, B4.
- 4.7.2 Preference construction, với Table 8 và Table 3. Làm mới pair
  và reference mỗi round (BIRD dev 2.61, có hoặc không có NLL term) và
  NLL term (0.65, với pair làm mới hoặc cố định) cộng thành khoảng cách
  tới FedDPO trên BIRD dev; kết quả Spider test của bốn tổ hợp nằm
  trong bảng. Warm-up, hai kết quả tách riêng: trên BIRD dev, ở cùng
  tổng số round, warm-up tăng EX 3.06 điểm; trên Spider tác dụng nằm ở
  TS, tăng 3.20 đến 5.11 điểm trên ba tập có official test suite (hàng
  không warm-up của Table 3). Dùng: Table 8, Table 3; B1, B3, B10, B5.
- 4.7.3 Federated aggregation, với Table 8. Preference round federated
  so với cùng preference training trên data gộp tại một site: cách
  nhau 0.75 điểm EX trên Spider test; ô BIRD dev chờ R6 (`??`). Hàng
  không có aggregation: mỗi client BIRD chạy hai preference round một
  mình, từ local SFT của nó; mean và khoảng qua 5 client trên BIRD dev
  chờ R15 (`??`), đặt cạnh hàng federated và hàng một site. Cùng
  centralized SFT và FedAvg SFT, bảng có đủ bốn ô (SFT hay preference,
  federated hay một site). Đổi trọng số của server average sang số câu
  hỏi hoặc chia đều, sau preference round đầu, dịch EX tối đa 0.20 điểm
  trên BIRD dev và 0.52 trên Spider test. Dùng: Table 8; B7, B6.
- 4.8.1 Vì sao execution feedback giúp. Gold SQL là target ở warm-up và
  cấp kết quả để label ở preference round; gain so với FedAvg SFT trên
  hai benchmark ủng hộ rằng client cải thiện được model chung bằng
  label local; theo bậc thang của 4.7.1 (cột execution error của
  Table 8), trên BIRD execution error chỉ giảm khi rejected sample vào
  qua preference term (228, 228, rồi 128), còn trên Spider nó giảm ở cả
  hai bậc (175, 126, rồi 84). Dùng: A1, B4, B11.
- 4.8.2 Vì sao average đủ dùng với client heterogeneous. Diễn giải của
  bài, nói là diễn giải: client có schema rời nhau vẫn nhận cùng một
  loại tín hiệu từ execution label, khớp với việc update đồng hướng ở
  preference round đầu và với khoảng cách nhỏ tới preference training
  tại một site. Dùng: D5, B7.
- 4.8.3 Hai vai trò của gold SQL, warm-up và làm mới. Gold query trả lời
  câu hỏi khi row đổi, còn label ở client kiểm query trên row client
  đang giữ; warm-up cho nhiều câu hỏi có sample correct; diễn giải, nói
  là diễn giải: TS cao hơn trên Spider với warm-up cho thấy training
  ban đầu giúp model sinh query đúng qua các biến thể của test suite;
  làm mới pair quanh global model của round giữ tín hiệu bám lỗi hiện
  tại của nó. Dùng: B5, B1.
- 4.8.4 Liên hệ với kết quả centralized. Zhai et al. báo EX cao hơn với
  DPO trên pair reasoning trace có execution label, ở một site; ở đây
  gain so với FedAvg SFT khi client tính label riêng và train model
  chung trên chúng. Dùng: `zhai2025excot`.

Phải giữ:

- 4.1 in bốn RQ đúng lời ở bảng mục 3; mỗi subsection của 4.6 và 4.7 mở bằng câu
  trả lời cho RQ của nó.
- Mỗi đoạn mở bằng phát hiện, viết bằng lời. Văn chỉ nêu số mà một bảng
  hoặc hình của bài mang.
- RQ1: execution error là quan sát, không viết rằng đó là toàn bộ gain;
  không đặt method cạnh việc lọc query lúc inference (bảng execution
  filter ở notes, C28).
- RQ2: bài nêu gain giữ qua partition và số client, và các giá trị
  cosine đo được; không viết rằng method khắc phục non-IID, rằng độ
  đồng hướng giải thích gain EX, hay rằng nó là hệ quả của non-IID
  (limit của D5); không nêu nguyên nhân cho mức thấp hơn ở 10 client.
  Partial participation đo ở một mức (5 trên 10 client) và được nêu
  đúng mức đó. Probe server learning rate và product-space averaging không vào bài.
- RQ3: câu trả lời là overhead của framework so với FedAvg SFT: upload
  bằng nhau, computation thêm của preference round, rồi accuracy theo
  cost. Phần của LoRA chỉ là adapter so với full model về số parameter
  và byte upload (4.6.3.1). Không viết rằng LoRA giảm thời gian train
  hay memory, hay rằng method giảm computation so với FedAvg SFT. Phép
  đo LoRA so với full fine-tuning ở notes, không vào bài.
- RQ4: Table 8 xếp theo ba thành phần của thầy. So sánh preference
  round tại một site từ cùng warm-up federated chỉ ở 4.7.3 và Table 8;
  4.8.2 dùng một vế. Hàng method tại một site từ đầu (R17) là hàng khác,
  ở Table 2 và 4.6.1.2; văn không gộp hai hàng này thành một câu. Trọng số aggregation chỉ
  nêu cho preference round đầu (limit của B6); không claim gain EX cho
  trọng số. Hàng từng client chạy một mình bắt đầu từ local SFT của
  client, không từ warm-up federated; caption nói rõ.
- Phép so đã test (4.6.1.1, 4.6.1.2, 4.6.1.5) nói bằng lời, không in
  p-value; ablation (4.7) đọc như chênh lệch quan sát được.
- 4.2 đến 4.5 chỉ có dữ kiện setup: không câu nào kể một setting được
  chọn thế nào; baseline nêu nó là gì. Không nêu tên CodeLutra; setting
  của preference round nêu bằng giá trị (`checks/04_checks.md`). Đủ để
  tái hiện: mọi run parameter kèm giá trị, cách chấm độ khó và chia
  partition, hai time limit, seed; giá trị đã nêu ở Section 3 (T, T_w,
  N, temperature và token limit của sampling, β, λ) không lặp lại.
- FedDPO nhận các pair của preference round đầu của method, nói ở 4.4.2
  (limit của A6).
- 4.8 không có số nào ngoài số đã nêu ở 4.6 và 4.7, không pointer
  "(Section x)", không giới hạn (giới hạn ở Section 5). Diễn giải được
  nói là diễn giải, không như nguyên nhân đã chứng minh.
- Không nêu: incorrect result, nguyên nhân lỗi schema-binding, federated
  GRPO, client 4 của Spider, Spider-DK, cách chọn một setting; các nội
  dung đó ở `extended.tex` hoặc notes.
- Caption gọi tên thứ float cho thấy và giải thích ký hiệu.

### 5 Conclusion (nửa trang, ba đoạn ngắn)

Mục tiêu: người đọc nhận lại bốn ý thầy yêu cầu tóm tắt, rồi giới hạn
và hướng mở rộng của bài.

- 5.1 Tóm tắt. Framework federated Text-to-SQL; client dựng preference
  pair từ execution trên database của mình; federated DPO với reference
  chung của round; ở cùng số round gain EX so với FedAvg SFT 5.02 (BIRD
  dev, trung bình 3 training seed) và 3.49 (Spider test), execution
  error giảm khoảng một nửa; gain giữ qua partition và số client; với
  LoRA, client train và upload một phần nhỏ của full model. Dùng: A1,
  C1, D3, E1.
- 5.2 Limitations, một đoạn, theo các ý của thầy. Cần gold SQL cho mỗi
  câu hỏi train và database chạy được query ở client; label so kết quả
  trên một database, nên một pair có thể nhiễu khi query sai khớp gold
  result; các benchmark là database SQLite với câu hỏi tiếng Anh, tối
  đa 20 client, partial participation ở một mức (theo R14 và R16; trước
  đó là tối đa 10 client và mọi client tham gia mọi round); sinh
  candidate và
  execute thêm computation ở client (một vế); adapter update có thể lộ
  thông tin và bài không dùng differential privacy.
- 5.3 Extensions, một đoạn. Differential privacy cho adapter upload;
  số client lớn hơn và tỷ lệ participation thấp hơn; trọng số theo
  preference pair của từng client;
  federated reinforcement learning với execution reward; personalized
  federated preference optimization; thích nghi liên tục khi database
  đổi; label trên nhiều phiên bản của database local, theo nguyên tắc
  của test-suite evaluation.

Phải giữ:

- Hai số EX, không số nào khác.
- Computation: 5.1 nói về phần LoRA train và upload so với full model,
  không nói về thời gian train; 5.2 nêu phần thêm của preference round
  bằng một vế, không số.
- Limitations và extensions chỉ ở đây, viết thành văn; không câu nào
  nhượng bộ hay tự hạ kết quả ở các section khác.
- Không claim nào ngoài limit của `CLAIMS.md`. Privacy là data ở lại
  client; không claim về differential privacy.

## 5. Floats

Đánh số theo thứ tự nhắc lần đầu.

| Số | Nội dung | File |
|---|---|---|
| Fig. 1 | một câu hỏi BIRD train ở client k: (a) federated SFT train trên gold SQL mà không execute; (b) preference round đầu: 10 sample, label theo execution, 2 pair | `fig_idea`, vẽ ở `paper/figures/fig_idea.svg`, render bằng `render.py` |
| Table 1 | các method federated liên quan theo task, client supervision, preference pair, objective, reference model | viết trong section Related Work |
| Fig. 2 | overall architecture: warm-up round (FedAvg SFT trên gold SQL) và preference round với bốn bước Sample, Execute, Pair, Train, rồi aggregation | `fig_method_overview`, vẽ ở `paper/figures/fig_method_overview.svg` |
| Algorithm 1 | toàn bộ training procedure | viết trong section Methodology, ở 3.9 |
| Table 2 | BIRD dev và Spider test: EX, EX theo mức độ khó, Δ so với FedAvg SFT, số execution error; hai hàng trung bình 3 seed trên BIRD dev; khối Spider test thêm hàng Local SFT và FedProx SFT (R12, R13); mỗi khối thêm hàng method tại một site (R17) | `tab_main`, sinh bởi `tools/paper_numbers.py` |
| Fig. 3 | EX theo round trên BIRD dev và Spider test, mức centralized SFT, khoảng cách với FedAvg SFT sau 4 round | `fig_rounds`, sinh bởi `tools/charts.py` |
| Table 3 | xếp trên dưới (hai phần cạnh nhau không vừa bề rộng trang); trên: ba base model (Spider test); dưới: EX và TS trên Spider dev, Spider-Syn, Spider-Realistic (FedAvg SFT, method không warm-up, method, Δ) | `tab_models`, `tab_robust` |
| Table 4 | các partition của BIRD train trên BIRD dev: FedAvg SFT, method, Δ; mức centralized SFT; thêm hàng α = 0.5 với 20 client (R16) và hàng 10 client với 5 client mỗi round (R14) | `tab_federated` |
| Table 5 | theo client của hai partition chính: số câu hỏi train, EX của local SFT (BIRD; Spider sau R13), số pair ở hai preference round, tỷ lệ sample correct và tỷ lệ sample có execution error ở hai round đó | `tab_clients_main`, thêm cột local SFT |
| Table 6 | mean cosine giữa các client update, BIRD và Spider: FedAvg SFT, SFT ở setting của preference round, chỉ NLL term, method ở preference round đầu và thứ hai | `tab_agreement_main` (đã sinh) |
| Table 7 | cost: byte upload mỗi client mỗi round (adapter và full model); GPU time, thời gian labeling mỗi client qua 4 round và peak VRAM khi train của FedAvg SFT và method | `tab_cost`, thêm khối byte upload và cột peak VRAM (từ record của các round đã chạy) |
| Fig. 4 | EX theo GPU time cộng dồn của client, BIRD dev và Spider test, FedAvg SFT (tới round 5) và method | mới, `tools/charts.py` |
| Table 8 | ablation trên BIRD dev và Spider test sau 4 round, xếp theo ba thành phần: execution feedback và preference term (bậc thang), preference construction, federated aggregation (hàng một site, hàng từng client chạy một mình (R15) và trọng số) | `tab_ablation`, xếp lại |

Bài không có Supplementary Materials. Phần bài không in nằm ở
`extended.tex` ("FedExec-SQL: Extended Results and Reproduction
Details", build thành `build/extended.pdf`, chép sang
`fedicl-sql/docs/extended_results/` bằng `make repo-docs`), không thuộc
bản nộp.

## 6. Open

1. Trước khi nộp: điền bốn statement (Funding, Author Contributions,
   Availability of Data and Materials, Conflicts of Interest) và author
   block; ghi địa chỉ repo code trong Availability of Data and
   Materials; repo public lúc nộp.
2. Một câu về federated self-training ở 2.3: thêm hay không.
3. Đoạn của bước 2.3.4 chưa viết (bước thêm ngày 2026-12-11, owner):
   prompt cho writer ở `cold_reviews/2026-12-11_rel234_prompt.md`, gửi
   sau khi fix Section 2 của lượt rút gọn xong.

Chờ kết quả.

| # | Vào đâu | Người đọc cần hiểu gì | Chờ |
|---|---|---|---|
| R6 | 4.7.3, ô BIRD của hàng một site (Table 8) | vế federated aggregation của RQ4 trên BIRD; đủ bốn ô SFT hay preference, federated hay một site | `bird_pooled_k2` (đang chạy; round 1: 45.89 so với 46.22 federated trên BIRD dev) |
| R12 | 4.6.1.2, hàng FedProx SFT của khối Spider test (Table 2) | baseline SFT federated thứ hai có trên cả hai benchmark | `prox/*`: FedProx SFT trên Spider, 4 round (queue 2026-12-11) |
| R13 | 4.6.1.2 và 4.6.2.3, hàng Local SFT của khối Spider test (Table 2), cột local SFT của Spider (Table 5) | mốc local có trên cả hai benchmark: train một mình có đạt mức model chung không | `local/client_c`: local SFT của 5 client Spider, 3 epoch (queue 2026-12-11) |
| R14 | 4.6.2.1, 4.6.2.2, hàng partial participation (Table 4) | gain khi mỗi round chỉ một nửa số client tham gia | `bird_a05k10part5_sft`, `bird_a05k10part5_k2`: partition 10 client của BIRD, 5 client mỗi round, FedAvg SFT 4 round và method (queue 2026-12-11) |
| R15 | 4.7.3, hàng từng client chạy một mình (Table 8) | vế federated aggregation của RQ4: preference training không có aggregation so với federated | `bird_local_k2` (queue 2026-12-11) |
| R17 | 4.4.3, 4.6.1.2, hàng method tại một site (Table 2), hai benchmark | mốc centralized của chính method: federation lấy mất bao nhiêu của cả method (hàng một site của Table 8 chỉ gộp preference round, từ warm-up federated) | `central_k2`, `bird_central_k2`: centralized SFT epoch 2 rồi hai preference round gộp (queue 2026-12-11) |
| R16 | 4.6.2.1, 4.6.2.2, hàng 20 client (Table 4) | mức số client thứ ba ở cùng α | `bird_a05k20_sft`, `bird_a05k20_k2`: partition α = 0.5 với 20 client của BIRD, FedAvg SFT 4 round và method (queue 2026-12-11); split dựng với tối thiểu 2 database mỗi client (các split khác: 3) |

Mỗi hàng mới vào bài với giá trị đo được, kể cả khi nó thấp hơn mong
đợi; claim của nó (limit kèm theo) vào `CLAIMS.md` khi có số. Bài không
chờ các hàng này để viết: ô của chúng là `??` cho tới khi kết quả được
commit.

Không đưa vào bài (giữ ở notes cho rebuttal): bảng execution filter
(`tab_filter`); các hàng server learning rate 1.5 và 2 và product-space
averaging (probe 2026-12-11; server learning rate 2 nâng FedAvg SFT ở
10 client từ 41.46 lên 43.22, method vẫn hơn hàng đó 3.52); phép đo
LoRA so với full fine-tuning trên model 0.5B (probe `fullft_cost`,
2026-12-11: upload nhỏ hơn 28 lần, parameter được train ít hơn 56 lần,
peak memory allocated thấp hơn 35 đến 47%, thời gian train dài hơn 1.5
đến 1.6 lần; không bài nào trong 30 bài đã khảo sát đo phần này); câu
về cách chọn số warm-up round; baseline federated
GRPO (bỏ ngày 2026-12-10); FedPref, FedTOPS, vision paper về reference
reset, FedDePO.

## 7. Khác với outline của thầy

Bài theo outline của thầy về khung, thứ tự, tên mục, research problem,
bốn RQ và bốn contribution. Các chỗ khác, kèm lý do:

| Điểm của outline | Bài làm gì | Vì sao |
|---|---|---|
| Cụm "execution environments" trong research problem | bỏ cụm này | bài chỉ chạy SQLite và mọi client đều chạy được query; chính outline xếp khác biệt SQL dialect vào Limitations |
| Research Gap 4: naive aggregation không xử lý được khác biệt preference distribution giữa client | không nêu | số đo không ủng hộ: đổi trọng số aggregation dịch EX tối đa 0.20 và 0.52 điểm; FedProx SFT hơn FedAvg SFT 0.19 điểm; bài dùng FedAvg theo số pair |
| Objective 5 ("reduce communication and computational overhead through parameter-efficient fine-tuning") và câu kết "improvements in computational efficiency" | nêu mức giảm của LoRA so với full model ở communication và ở số parameter được train; không nêu thời gian train hay memory (owner, 2026-12-11) | các bài federated cùng loại lập luận mức giảm của LoRA từ số parameter và kích thước upload, không bài nào trong 30 bài đo full fine-tuning; phép đo của mình trên model 0.5B (ở notes) cho thấy thời gian train không giảm; method lại tốn thêm computation so với FedAvg SFT (Table 7) |
| RQ2: "in handling heterogeneous clients with non-IID database distributions" | đổi thành "when clients hold heterogeneous, non-IID database distributions" (owner, 2026-12-11; cần báo thầy); trả lời bằng cái số liệu cho thấy: gain giữ qua partition và số client, client update đồng hướng | "handling" ngụ ý method có một phần xử lý non-IID, mà method không có; skew đã dựng không làm FedAvg SFT giảm, chỉ số client làm giảm, và giảm ở cả hai method. Lời mới hỏi framework hiệu quả ra sao khi client không đồng nhất, như bài program repair trên ACM TOSEM (RQ2 về ảnh hưởng của data distribution, mục "Impact of data heterogeneity") và mục "Performance under different Non-IID Settings" của PPFedIT; trong 16 bài nhóm code, self-labelling và ứng dụng, 14 bài chỉ test dưới non-IID và claim gain giữ |
| RQ3: "How much communication and computational overhead can be reduced through LoRA-based federated preference optimization?" | đổi thành "What communication and computational overhead does LoRA-based federated preference optimization incur?" (owner, 2026-12-11; cần báo thầy); trả lời bằng overhead của framework so với FedAvg SFT (upload bằng nhau, computation thêm của preference round) và accuracy theo cost | lời gốc hỏi mức giảm, mà mức giảm là của LoRA: baseline federated nào cũng có nó. Trong 30 bài federated cùng loại không bài nào hỏi "giảm được bao nhiêu"; bài thêm một bước ở client thì báo overhead của bước đó (PPFedIT, ACM TIST 2026: mục "Additional computational overhead"; LESFT, CMC 2026). Lời mới giữ các chữ "communication and computational overhead" và "LoRA-based federated preference optimization" của thầy |
| Challenges, gaps, objectives, limitations, extensions dạng list | viết thành văn, đúng thứ tự của thầy; contributions giữ dạng list | bài 21 trang; list dài hơn mà không thêm nội dung |
| Extension "Multi-agent SQL generation and verification" | không nêu | không nối với bằng chứng nào của bài; năm extension còn lại được nêu |
| Subsection của 4.6 | chia theo RQ1 đến RQ3; 4.7 là RQ4 | outline không chia 4.6; chia theo RQ để mỗi câu hỏi có một chỗ trả lời |
| Roadmap cuối Introduction | thêm một câu | thông lệ của journal; outline không cấm |

## 8. Nguồn dữ kiện ở bản cũ

Bản cũ ở tag `v5` (`git show v5:paper/manuscript/sections/<file>`).
Dùng để tra số, citation, định nghĩa và setting đã kiểm; không dùng làm
khung hay nguồn câu chữ. Fact row của các bài được cite:
`checks/02_related_rows.md`, `checks/02_related_table1_rows.md`. Số:
`generated/results.md` và các macro.

| Phần của bài mới | Dữ kiện có ở bản cũ |
|---|---|
| Abstract, 1 Introduction | `00_abstract.tex`, `01_intro.tex` (motivation, hai dữ kiện, ví dụ Fig. 1, contributions cũ) |
| 2 Related Work | `02_related.tex` (mọi câu về bài được cite, Table 1) |
| 3.1 | `03_preliminaries.tex`, 3.1 |
| 3.2, 3.3 | `04_method.tex`, 4.1 và 4.2; `03_preliminaries.tex`, 3.2 (LoRA, FedAvg SFT) |
| 3.4 đến 3.6 | `04_method.tex`, 4.3 đến 4.5 |
| 3.7 | `03_preliminaries.tex`, 3.3 (DPO); `04_method.tex`, 4.6 |
| 3.8, 3.9 | `04_method.tex`, 4.7 và Algorithm 1; `03_preliminaries.tex`, 3.2 (aggregation) |
| 4.1 đến 4.5 | `05_setup.tex` (5.2 dataset và partition, 5.5 implementation, 5.3 baseline, 5.4 metric) |
| 4.6.1 | `06_results.tex`, 6.1; 6.2 (base model, tập evaluation) |
| 4.6.2 | `06_results.tex`, 6.2 (partition, theo client); `extended.tex` (bảng agreement) |
| 4.6.3 | `06_results.tex`, 6.4 |
| 4.7 | `06_results.tex`, 6.3; `extended.tex` (trọng số aggregation) |
| 4.8, 5 | `07_discussion.tex`, `08_conclusion.tex` |
