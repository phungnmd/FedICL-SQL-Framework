# Dàn ý bài báo FedExec-SQL

Cấu trúc, ngân sách trang và mạch lập luận của bài như văn hiện có trong
`sections/*.tex`. Khi file này và văn khác nhau, văn đúng và file này
được sửa. Claim id (A1 đến E2) là của `CLAIMS.md`. Dàn ý nói mỗi section
dẫn người đọc qua những bước nào và mỗi bước dùng gì; nó không phải câu
chữ của bài.

## 0. Các phase

Bài đi qua bốn phase; mỗi phase làm nội dung rõ thêm một mức. Trạng
thái là một trong: xong, chờ duyệt, đang làm, chưa bắt đầu.

| # | Phase | Nội dung của phase | Trạng thái |
|---|---|---|---|
| 1 | Khung bài | Bài nói gì: câu chuyện, contributions, bốn research question, problem formulation, cấu trúc section và số trang | chờ duyệt |
| 2 | Mạch lập luận | Mỗi section: mục tiêu, các bước lập luận người đọc đi qua và thứ mỗi bước dùng (float, claim, citation), điểm phải giữ | xong |
| 3 | Viết từng đoạn | Văn của từng đoạn, đặt cạnh bước lập luận của nó; mọi section đã viết và sửa lại | xong |
| 4 | Trình bày bài | Bài đã dàn trang: hình, bảng, phương trình, format của CMC; bản build 21 trang; còn bốn statement và author block | đang làm |

Phase 1 mở lại ngày 2026-12-10: research problem và bốn research
question đổi sang của thầy (mục 6, "Lượt sửa ngày 2026-12-10: bốn RQ
của thầy"). Mục 1 đến 5 của file này vẫn mô tả văn hiện có; chúng đổi
theo khi lượt sửa được viết vào văn.

Ở phase 3, mỗi đoạn trong `sections/*.tex` mang một dòng comment
`%% P <id>` ngay trước nó, với id của bước lập luận mà đoạn làm (ví dụ
`%% P 1.3`, `%% P A` cho abstract). Đoạn làm hai bước ghi cả hai id
(`%% P 2.1.1 2.1.2`); bước được tách thành hai đoạn thì mỗi đoạn mang
cùng id, hoặc đoạn thứ hai đi tiếp sau dòng trống mà không có marker.
Trang viết bài (Artifact, sinh bởi `paper/notes/tools/writing_page.py`)
dùng marker để ghép văn với bước.

## Câu chuyện

Trong federated Text-to-SQL, client giữ câu hỏi, gold SQL và database.
FedAvg SFT học từ gold SQL; model không sinh query khi train và gold SQL
không được execute. Chạy các query do model sinh trên database của
client tạo ra sample correct và incorrect mà client tự label được. Train
trên các pair này sau warm-up tăng EX của model chung so với FedAvg SFT,
với cùng lượng upload mỗi round.

## 1. Cấu trúc và ngân sách trang

Bản hiện tại.

- 21 trang (`build/main.pdf`); trang cuối là phần cuối của references,
  dùng khoảng 40%.
- 46 reference; Table 1 đến 7, Fig. 1 đến 3, Algorithm 1; 12 phương
  trình đánh số (Eq. 1 đến 5 ở Section 3, Eq. 6 đến 12 ở Section 4).
- Không có Supplementary Materials và không pointer nào tới tài liệu
  khác cho kết quả; bài trỏ về repo code cho code và tái hiện (5.5 và
  Availability statement). Những gì bài không in nằm ở `extended.tex`
  (mục 5).
- Tag `v3` là checkpoint 20 trang trước đợt viết lại văn; văn của mọi
  section đã viết lại sau tag đó.
- Tag `v4` là checkpoint đã gửi thầy: commit `3f2d05c` (tối 2026-12-09),
  21 trang; PDF đã gửi là `build/FedExec-SQL_v2.pdf`. Sau tag đó bài có
  thêm: round thứ năm của FedAvg SFT trên BIRD (sáng 2026-12-10), Table
  4 theo client và contribution 2 viết lại.
- Còn phải hoàn thành: bốn statement đang ghi "To be completed." và
  author block là placeholder (mục 6).
- History: `paper/notes/LAB_LOG.md`.

Phí: CMC không giới hạn số trang; phí gồm 15 trang, mỗi trang thêm 100
USD. Trang viết bài vẽ mốc này với nhãn Trần 15 trang; đó là số trang
phí đã gồm, không phải giới hạn.

Cột v1 và v2 cùng ghi số trang đo trên bản build hiện tại: trang bắt
đầu của section sau trừ trang bắt đầu của section này (section bắt đầu
ở trang 1, 3, 5, 7, 11, 13, 17, 18; references từ trang 18). Ô ghi chữ
là phần nằm chung trang với section khác. Trạng thái của một section:
dàn ý, đang viết, đã viết, đã check.

| # | Section | Subsections | Floats | v1 | v2 | Trạng thái |
|---|---|---|---|---|---|---|
|   | Title, abstract, keywords | | | trang 1 | trang 1 | đã check |
| 1 | Introduction | không chia | Fig. 1 | 2 | 2 | đã check |
| 2 | Related work | 2.1 Text-to-SQL; 2.2 Execution-guided Text-to-SQL; 2.3 Federated fine-tuning of language models; 2.4 Preference optimization; 2.5 Positioning | Table 1 | 2 | 2 | đã check |
| 3 | Preliminaries | 3.1 Problem formulation; 3.2 Federated averaging with LoRA; 3.3 Direct preference optimization | | 2 | 2 | đã check |
| 4 | Method | 4.1 Overview; 4.2 Warm-up rounds; 4.3 Sampling from the global model; 4.4 Execution labeling; 4.5 Pair construction; 4.6 Local objective; 4.7 Aggregation and communication | Fig. 2, Algorithm 1 | 4 | 4 | đã check |
| 5 | Experimental setup | 5.1 Research questions; 5.2 Datasets and federated partitions; 5.3 Baselines; 5.4 Metrics; 5.5 Implementation | | 2 | 2 | đã check |
| 6 | Results | 6.1 Execution accuracy and execution errors (RQ1); 6.2 Client heterogeneity and extent of gains (RQ2); 6.3 Component analysis (RQ3); 6.4 Communication and computation cost (RQ4) | Table 2 đến 7, Fig. 3 | 4 | 4 | đã check |
| 7 | Discussion | không chia | | 1 | 1 | đã check |
| 8 | Conclusion | không chia | | trang 18 | trang 18 | đã check |
|   | Statements, references | | | 4 | 4 | đang viết |
|   | Tổng | | | 21 | 21 |  |

Mọi section mở bằng một đoạn dẫn ngắn trước subsection đầu tiên.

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
  theo token length (Eq. 4) và `p_k^t = n_k / sum_j n_j`. Ở preference
  round, `L_k^t` là DPO term cộng NLL term trên các pair `P_k^t` dựng từ
  sample của global model đầu round, cũng là reference model (Eq. 11,
  12), và `p_k^t = |P_k^t| / sum_j |P_j^t|`.

Bảng ký hiệu ở `TERMS.md`.

## 3. Research questions (5.1)

| RQ | Câu hỏi | Trả lời ở | Claims |
|---|---|---|---|
| RQ1 | At the same number of rounds, how does FedExec-SQL compare with FedAvg SFT and FedDPO in EX? How does the number of execution errors change relative to FedAvg SFT? | 6.1, Table 2, Fig. 3 | A1 đến A7, C1 |
| RQ2 | How does the gain over FedAvg SFT vary across client partitions, base models, and Spider evaluation sets? | 6.2, Table 3 đến 5 | D1 đến D4, C6 |
| RQ3 | How do warm-up, the two loss terms, and updating the pairs and reference together affect accuracy? | 6.3, Table 6 và 5 | B1, B3, B4, B5, B7, B9, B10 |
| RQ4 | How much computation and communication does FedExec-SQL require compared with FedAvg SFT? | 6.4, Table 7 | E1, E2 |

Bốn câu trên là của văn hiện có. Chúng được thay bằng bốn RQ của thầy,
theo thứ tự của thầy (mục 6, "Lượt sửa ngày 2026-12-10: bốn RQ của
thầy").

## 4. Mạch lập luận

Mỗi section có ba phần.

- Mục tiêu: điều người đọc hiểu được sau section.
- Các bước người đọc đi qua, mỗi bước một dòng có id, đúng một id cho
  mỗi marker `%% P` trong văn: đoạn đó làm gì, rồi thứ nó dùng (float,
  claim, citation key có trong đoạn). Số ghi ở đây để biết bước nào mang
  số nào; trong bài số đi qua macro.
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
| FedAvg SFT không execute gold SQL, model không sinh query khi train | 1.2, Fig. 1 (a) | abstract (một vế) |
| Upload một LoRA adapter và một số đếm, bằng FedAvg SFT | 4.7.2 (thiết kế), 6.4.1 (kích thước đo được) | abstract; 1.4; contribution 3; 8.1 |
| Global model của round là nguồn sample và reference chung | 4.3.1 (sample), 4.6.1 (reference) | abstract; 1.4; contribution 2; 2.5.1 và Table 1; 4.1.1 |
| Warm-up cho nhiều câu hỏi có sample correct hơn | 4.2.1, kèm số | 1.4; 7.2 |
| FedDPO là gì | 2.4.3 (như đã công bố), 5.3.2 (như chạy ở đây) | 1.3; abstract, contribution 3 và 6.1.1 (pair cố định có execution label) |
| Execution error giảm khoảng một nửa | 6.1.4, cột execution error của Table 2 | abstract; contribution 3; 8.1; 7.1 diễn giải |
| Gộp gold SQL thêm ít; method cao hơn centralized SFT | 6.1.2, kèm số | 1.2 (dưới một điểm); abstract; contribution 3 |
| Database không có row không cho pair | 4.4.2 | 4.5.1 và Eq. 9 (điều kiện qualify) |
| TS kiểm tra gì | 5.4.1 | 6.2.4; 6.3.2; 7.2; 8.1 (next step) |
| Test của các so sánh chính | 5.4.2 (cách test) | 6.1.1, 6.1.2, 6.2.3 (kết quả, bằng lời) |
| Round thứ năm của FedAvg SFT | 5.3.1 | 6.1.3 và Fig. 3 (EX); 6.4.2 (GPU time) |
| Method so với preference round tại một site | 6.3.5, Table 6 | không chỗ nào khác |
| Phạm vi và future work | 7.4 | 8.1 nêu một next step khác (label trên nhiều phiên bản database) |
| Ví dụ của Fig. 1 | 1.4 | 4.3.1, 4.4.1, 4.5.1 trỏ tới hình |

### Abstract (một đoạn, trang 1, không citation)

Mục tiêu: trong một đoạn, người đọc biết bài toán, cách làm, kết quả
chính và ý nghĩa của chúng.

1. Setting: các tổ chức không chia sẻ được database hay câu hỏi có
   annotation vẫn train chung một small Text-to-SQL model bằng federated
   fine-tuning.
2. Gap: trong SFT client train trên gold SQL (định nghĩa ở lần nhắc
   đầu) mà không dùng kết quả execution; database của mỗi client là thêm
   một nguồn supervision, vì client kiểm được query của model có trả gold
   result hay không.
3. Method: FedExec-SQL dùng các phép kiểm đó cho preference training.
   Sau warm-up round FedAvg SFT, ở mỗi preference round client sample
   query mới từ global model được broadcast, execute tại chỗ và ghép
   sample correct với sample incorrect của cùng câu hỏi khi có cả hai và
   database có row. DPO ưu tiên sample correct, với model được broadcast
   giữ cố định làm reference chung của round; một loss term riêng tăng
   likelihood của sample correct. Mỗi client có update gửi một LoRA
   adapter và số training example, bằng lượng upload của FedAvg SFT.
4. Kết quả: sau 4 round với Qwen2.5-Coder-1.5B-Instruct, gain EX so với
   FedAvg SFT là 5.02 điểm trên BIRD dev (trung bình 3 training seed) và
   3.49 trên Spider test; execution error giảm khoảng một nửa trên cả
   hai benchmark; cao hơn federated DPO train trên các pair cố định có
   execution label của preference round đầu. Dùng: A1, C1, A6.
5. Câu kết: trên cả hai benchmark, method có EX cao hơn centralized SFT
   trên data gộp của các client (so sánh hai model, không so hai nguồn
   supervision). Dùng: A5.

Phải giữ:

- Một đoạn, không citation, 200 đến 400 từ (CMC); mỗi abbreviation viết
  đầy đủ ở lần dùng đầu.
- Hai số gain (5.02 trung bình ba seed, 3.49) và "khoảng một nửa" bằng
  chữ; không số kết quả nào khác.
- FedDPO được định danh bằng các pair cố định có execution label của
  preference round đầu.

### 1 Introduction (từ trang 1, 2 trang, có Fig. 1)

Mục tiêu: người đọc hiểu rằng database ở mỗi client kiểm được SQL do
model sinh, rằng federated SFT không dùng nguồn supervision này, và rằng
FedExec-SQL đưa nó vào federated training với cùng lượng upload.

- 1.1 Motivation. Text-to-SQL trong một câu; tổ chức như bệnh viện hay
  ngân hàng chạy model trên phần cứng của mình để câu hỏi và schema ở
  lại tại chỗ; open model đã fine-tune có sẵn, model 0.5 đến 1.5 billion
  tham số chạy được trên phần cứng local nhưng vẫn cần training cho
  task; mỗi tổ chức có ít câu hỏi có annotation và không gộp được; đoạn
  kết bằng federated Text-to-SQL: các tổ chức train model chung bằng
  cách trao đổi model update, câu hỏi và database ở lại; câu cuối nêu
  client heterogeneity là điều kiện của bài toán (mỗi tổ chức giữ
  database riêng nên dữ liệu của các client khác nhau về schema và độ
  khó câu hỏi; method federated phải giữ hiệu quả trong điều kiện đó),
  thứ mà RQ2 đo. Dùng: `li2024codes`, `li2025omnisql`,
  `sheng2025slmsql`, `mcmahan2017fedavg`.
- 1.2 Vấn đề, kèm hai dữ kiện. FedAvg SFT: mỗi client tối thiểu NLL của
  gold SQL; gold SQL là nguồn supervision duy nhất, model không sinh
  query khi train và client không execute gold SQL. Trên BIRD và Spider,
  gộp gold SQL cho centralized SFT thêm dưới một điểm EX so với FedAvg
  SFT; sau 4 round FedAvg SFT, 268 trên 1,534 prediction của BIRD dev
  vẫn không chạy được. Hai dữ kiện đó dẫn tới việc tìm tín hiệu khác
  trong database của client: execute cả query của model và gold SQL tại
  chỗ cho biết prediction nào trả đúng kết quả. Dùng: `li2023bird`,
  `yu2018spider`; A5, C1.
- 1.3 Cái đã biết và gap. Ở một site, execution dẫn Text-to-SQL lúc
  inference (rerank query), làm reward khi train, hoặc làm label cho
  preference pair; một vế định nghĩa execution-labeled pair (query
  correct và query incorrect của cùng câu hỏi), một vế nói DPO làm gì
  với nó (so với reference model đóng băng). Method federated Text-to-SQL
  đã có train trên gold SQL bằng SFT; FedDPO train trên preference
  dataset có sẵn ở mỗi client, với một reference model suốt quá trình.
  Đoạn kết bằng gap, nêu như câu hỏi còn mở: train model chung trên
  execution label sinh ra ở client thế nào. Dùng: `ni2023lever`,
  `papicchio2025think2sql`, `yao2026arctic`, `zhai2025excot`,
  `tao2024codelutra`, `rafailov2023dpo`, `zhang2023fl4sp`,
  `ye2024openfedllm`.
- 1.4 Hypothesis và FedExec-SQL, hai đoạn, với Fig. 1. Đoạn một: ví dụ
  của Fig. 1 trên một câu hỏi BIRD train mang một ý: một sample chạy
  không lỗi nhưng trả kết quả khác gold SQL, và client nhận ra điều đó
  bằng cách so hai kết quả trên database của mình; rồi hypothesis:
  supervision từ các phép so đó làm model chung tốt hơn FedAvg SFT trong
  khi client vẫn chỉ trao đổi model update. Đoạn hai: đề xuất
  FedExec-SQL, client dựng preference pair từ kết quả execution của chính
  mình. Mỗi lựa chọn thiết kế đi liền lý do của nó: client bắt đầu không
  có pair và một câu hỏi cần một sample correct, nên warm-up FedAvg SFT
  đi trước; server broadcast global model đầu mỗi round, client dùng nó
  vừa để sample query mới vừa làm reference chung của round, nên pair
  rút từ model hiện tại; client label, ghép pair và train tại chỗ với
  DPO term trên pair và NLL term trên sample correct (ghi công bằng
  citation). Upload: một LoRA adapter và số training example mà server
  dùng làm weight, bằng lượng upload của FedAvg SFT. Dùng: Fig. 1,
  `tao2024codelutra`, `pang2024irpo`, `hu2022lora`.
- 1.5 Contributions. Ba bullet có nhãn đậm, không pointer tới section:
  1. Client-side execution supervision: dùng database local để label
     query của model chung và train trên các label đó; "to our
     knowledge", method federated Text-to-SQL đầu tiên dùng nguồn
     supervision này.
  2. Federated preference rounds: lịch federated mở bằng warm-up FedAvg
     SFT rồi làm mới pair và reference ở mỗi communication round sau đó;
     model được broadcast cấp sample và reference chung cho mọi client;
     ở mọi client của hai partition chính (BIRD và Spider), sample rút
     từ global model tốt lên từ preference round này sang round sau;
     bằng chữ, không số. Dùng C6.
  3. Empirical evaluation: đúng hai số, gain so với FedAvg SFT ở cùng số
     round, 5.02 trên BIRD dev (trung bình 3 training seed) và 3.49 trên
     Spider test. Bằng chữ: execution error còn khoảng một nửa trên cả
     hai benchmark; EX cao hơn centralized SFT và FedDPO (kèm định danh:
     dùng pair cố định có execution label); gain giữ qua client
     partition, base model và tập evaluation của Spider, với cùng lượng
     upload mỗi round. Dùng A1, A5, A6, C1, D1 đến D4, E1.
- 1.6 Roadmap. Các section còn lại theo thứ tự, ngắn.

Phải giữ:

- Motivation, vấn đề, gap, hypothesis cùng aim, contributions, viết
  thành văn. Gap đứng trước aim, là câu hỏi mở cuối 1.3.
- "First" chỉ ở contribution 1, kèm "to our knowledge", trong phạm vi
  federated Text-to-SQL (limit 5 của `CLAIMS.md`).
- Số của section: 268 trên 1,534 và "dưới một điểm" của centralized SFT
  ở 1.2; đúng hai số ở contribution 3 (5.02, 3.49); "khoảng một nửa"
  bằng chữ. Không số cost hay ablation; contribution không nêu
  computation thêm.
- CodeLutra chỉ được cite (bằng số) ở 1.3 và ở câu DPO term cộng NLL
  term của 1.4; không câu nào gọi một bài trước là "closest", hay viết
  "as in", "follows", "builds on" về nó.
- Câu về FedAvg SFT nói model không sinh query khi train và gold SQL
  không được execute; không viết rằng không query nào được execute
  (prompt Spider đọc ba row mẫu mỗi bảng, `checks/01_checks.md`, mục 1).
- Caption Fig. 1: N = 10 sample, 8 correct (7 trong đó là SQL 1, sample
  correct còn lại là một query khác, không vẽ trong hình), 1 incorrect
  result (SQL 2), 1 execution error (SQL 3); SQL 1 là sample correct
  trong cả M = 2 pair.
- Non-IID không phải challenge: method không giải heterogeneity; độ
  rộng của gain là kết quả ở contribution 3.

### 2 Related work (từ trang 3, 2 trang, có Table 1)

Mục tiêu: người đọc thấy hai hướng (execution đánh giá query sinh ra;
adapt language model cho data ở nhiều site) và preference optimization
nối chúng, mỗi hướng làm gì và giả định gì, và chỗ của FedExec-SQL trong
Table 1.

- 2.0 Đoạn dẫn. Hai hướng liên quan tới việc client train chung một
  model Text-to-SQL, và preference optimization nối hai hướng bằng cách
  biến đánh giá output của model thành training pair.
- 2.1.1 Benchmark và schema linking. Spider và BIRD đánh giá parser trên
  database không có khi train; schema linking nối từ trong câu hỏi với
  table và column của schema chưa thấy; RAT-SQL (relation-aware
  self-attention encode câu hỏi và schema cùng nhau) và RESDSQL (tách
  schema linking khỏi việc sinh SQL skeleton). Dùng: `yu2018spider`,
  `li2023bird`, `wang2020ratsql`, `li2023resdsql`.
- 2.1.2 Model fine-tune cho task, viết chung đoạn với 2.1.1. CodeS và
  OmniSQL fine-tune open language model; SLM-SQL adapt small language
  model bằng reinforcement learning với execution reward. Ý kết: các
  method này giả định câu hỏi, gold SQL và database ở cùng một site.
  Dùng: `li2024codes`, `li2025omnisql`, `sheng2025slmsql`.
- 2.2.1 Execution lúc inference. Verifier hoặc outcome reward model
  train trên execution label rerank candidate; label train reranker,
  generator không đổi. Dùng: `ni2023lever`, `tritto2026gradesql`.
- 2.2.2 Execution supervise generator. Method dựa trên GRPO kết hợp
  execution reward với term về format, syntax hoặc partial credit;
  ExeSQL kết hợp sinh lặp, lọc theo execution và preference training cho
  SQL dialect ngoài SQLite. Ý kết: train ở một site có các database dùng
  để execute. Dùng: `papicchio2025think2sql`, `yao2026arctic`,
  `pourreza2025reasoningsql`, `zhang2025exesql`.
- 2.3.1 Federated fine-tuning, hai đoạn. Đoạn một: FedAvg cân update
  theo số training example; data của client không IID; Dirichlet
  partition tạo label skew để nghiên cứu heterogeneity; FedProx (proximal
  penalty) và FedCO (label skew trong image classification dưới
  Dirichlet partition). Đoạn hai: client cần cập nhật và trao đổi bao
  nhiêu tham số; OpenFedLLM dùng LoRA để client chỉ train và trao đổi
  adapter, và có FedDPO cho value alignment; LESFT dùng LoRA trong kiến
  trúc split federated cho model Qwen2.5 nhỏ; câu mở đoạn hai cite một
  survey về federated learning với LLM. Dùng: `mcmahan2017fedavg`,
  `li2022niidbench`, `li2020fedprox`, `wu2026fedco`, `hu2022lora`,
  `ye2024openfedllm`, `huang2026lesft`, `jiang2026fedllmsurvey`.
- 2.3.2 Federated Text-to-SQL. Zhang et al.: tám dataset single-domain
  cho tám client, fine-tune T5-base trên gold SQL local, FedAvg, FedOPT
  và FedProx với loss-reduction reweighting, đánh giá bằng exact string
  match. Bài này: execution result từ database local supervise small
  language model, đánh giá bằng EX trên BIRD và Spider cross-domain.
  Dùng: `zhang2023fl4sp`.
- 2.4.1 DPO và làm mới pair. DPO học từ response preferred và
  dispreferred với reference model; tập pair có thể cập nhật khi model
  đổi: Lanchantin et al. (tạo lại pair định kỳ hoặc liên tục từ model
  hiện tại tốt hơn offline DPO); iterative reasoning preference
  optimization (sample mới mỗi iteration, pair theo độ đúng của đáp án
  cuối, reference là model của iteration trước, NLL term chuẩn hóa theo
  độ dài trên response preferred). Dùng: `rafailov2023dpo`,
  `lanchantin2025bridging`, `pang2024irpo`.
- 2.4.2 Preference từ execution, ở một site. PLUM (sample code chạy trên
  test sinh ra); CodeLutra (sample lặp từ model hiện tại, label bằng
  execution, DPO term cộng likelihood term trên output correct); các
  round sau của ExCoT (output Text-to-SQL sample từ model, kiểm bằng
  execution); Liu et al. (pair dựng một lần từ SFT model, plain DPO). Ý
  kết: data và phương tiện execute output ở một site. Dùng:
  `zhang2024plum`, `tao2024codelutra`, `zhai2025excot`, `liu2025cotdpo`.
- 2.4.3 Federated preference optimization, hai đoạn. Đoạn một: FedDPO
  của OpenFedLLM (pair có sẵn ở client, reference cố định, chỉ DPO
  loss); các bản personalized (preference dataset cố định, head hoặc
  LoRA adapter riêng ở client); FedBiscuit (phần federated học chọn giữa
  response theo preference của người, server train DPO trên pair sinh
  một lần). Đoạn hai: method federated cho task kiểm chứng được: PubSwap
  và Fed-GRPO (correctness reward, GRPO), FedAgent (rollout policy hiện
  tại trong environment của client, GRPO hoặc PPO), Fed-SE (trajectory
  thành công làm target maximum likelihood, average LoRA adapter). Ý
  kết: các task này ngoài Text-to-SQL; câu hỏi mở là biến execution trên
  database của client thành preference pair cho global model hiện tại.
  Dùng: `ye2024openfedllm`, `zhu2026fedpdpo`, `jiang2026pfeddpo`,
  `wu2025fedbiscuit`, `nayak2026pubswap`, `guo2026fedgrpo`,
  `chen2026fedagent`, `chen2025fedse`.
- 2.5.1 Positioning, với Table 1. Trong các method federated của Table
  1, chỉ FedExec-SQL train model Text-to-SQL chung trên execution label
  tính ở client; mỗi preference round dùng global model server broadcast
  để dựng lại pair của mọi client và làm reference chung. Table 1 có sáu
  hàng (Zhang et al., FedDPO, PubSwap, Fed-GRPO, Fed-SE, FedExec-SQL) và
  năm cột: task, client supervision, preference pair, objective,
  reference model. Dùng: Table 1; `checks/02_related_table1_rows.md`;
  limit 5.

Phải giữ:

- 2.1 nêu RAT-SQL và RESDSQL qua schema linking, không method nào chạy
  lúc inference. PICARD, DIN-SQL, execution-guided decoding, MBR-EXEC,
  RLHF và Spider-DK không có trong bài.
- CodeLutra mô tả một lần, ở 2.4.2, bằng một câu trung tính giữa PLUM,
  ExCoT và Liu et al. Table 1 chỉ có method federated.
- Mỗi câu về một bài có fact row (`checks/02_related_rows.md`,
  `checks/02_related_table1_rows.md`); không từ xếp hạng một bài trước
  so với method.
- 2.5 không nhắc lại claim "first" (contribution 1 giữ nó).

### 3 Preliminaries (từ trang 5, 2 trang, Eq. 1 đến 5)

Mục tiêu: người đọc có bài toán, notation và hai thứ method dùng lại
(FedAvg với LoRA, DPO), đủ để đọc Section 4 mà không mở tài liệu khác.

- 3.0 Đoạn dẫn. Client dùng data local fit model chung trả lời câu hỏi
  trên database chưa thấy; section định nghĩa correctness bằng
  execution, FedAvg update và DPO loss.
- 3.1.1 Setting. K client, D_k gồm n_k bộ ba (q, d, y*) với gold SQL;
  client có thể giữ nhiều database; mọi training data ở lại; prompt x
  gồm câu hỏi, biểu diễn text của database và evidence của benchmark;
  một prompt format cho training, sampling và evaluation; `π_θ` là
  pretrained model đóng băng cộng LoRA adapter θ, phần duy nhất client
  train và gửi.
- 3.1.2 Correctness và mục tiêu. exec(y, d) và `ŷ_θ(x)`; EX(y, y*; d)
  theo quy tắc so của benchmark; EX là tỷ lệ câu hỏi có kết quả khớp;
  `θ⋆` tối đa EX kỳ vọng trên database chưa dùng khi train (Eq. 1); cùng
  phép so cho mỗi client label 1 hoặc 0 của sample trên database của nó.
- 3.1.3 Objective của round. Decoding và EX rời rạc nên training dùng
  loss khả vi; `F^t(θ)` là trung bình có trọng số `p_k^t` của loss
  client `L_k^t` (Eq. 2).
- 3.2.1 LoRA và một round FedAvg. LoRA thêm ma trận low-rank vào các
  linear layer chọn trước, pretrained weight đóng băng; server broadcast
  `θ^{t−1}`, client train, gửi `θ_k^t` và n_k; server average với
  `p_k^t = n_k / sum_j n_j` (Eq. 3). Dùng: `hu2022lora`,
  `mcmahan2017fedavg`.
- 3.2.2 FedAvg SFT. Gold SQL là target; `L_k^SFT` là trung bình local
  của NLL gold SQL chuẩn hóa theo token length (Eq. 4).
- 3.3.1 DPO. Output preferred y+ và rejected y− cho cùng prompt; loss so
  likelihood tương đối dưới `π_θ` với dưới `π_ref`; scale β và sigmoid σ
  (Eq. 5). Dùng: `rafailov2023dpo`.

Phải giữ:

- Chỉ phần Section 4 dùng; notation theo `TERMS.md` (q là câu hỏi, x là
  prompt).
- Section 3 không nhắc lại nhận xét của 1.2 (gold SQL không được
  execute); không viết rằng prompt "chỉ có schema" (prompt Spider có ba
  row mẫu mỗi bảng, `checks/01_checks.md`, mục 1).
- Năm phương trình đánh số: Eq. 1 mục tiêu, Eq. 2 objective của round,
  Eq. 3 aggregation, Eq. 4 SFT, Eq. 5 DPO.

### 4 Method (từ trang 7, 4 trang, có Fig. 2 và Algorithm 1)

Mục tiêu: người đọc theo được một preference round từ sampling tới
aggregation, biết mỗi bước làm gì và vì sao, và tái hiện được nó với
Algorithm 1.

- 4.0 Đoạn dẫn. Method dùng database local biến query được sample thành
  supervision; client train local và gửi server adapter update như
  FedAvg.
- 4.1.1 Overview, hai đoạn, với Fig. 2. Đoạn một: đầu round t server
  broadcast `θ^{t−1}`, mọi client có cùng global model; T_w round đầu
  train trên gold SQL bằng SFT để model sinh được sample correct cho
  preference round sau. Đoạn hai: ở preference round gold SQL cấp kết
  quả để label sample mới từ model được broadcast; client execute, ghép
  sample khác label và train với DPO term và NLL term; sampling và
  execution ở đầu round nên client train trên một tập pair cố định mà
  không truy cập database nữa; mặc định T = 4, T_w = 2, 1 local epoch
  mỗi round, N = 10, M = 2. Dùng: Fig. 2.
- 4.2.1 Warm-up round. Một câu hỏi cần ít nhất một sample correct để có
  pair, nên warm-up chạy FedAvg SFT (Eq. 4) trước lần sample đầu. Số:
  sample cho cả 9,428 câu hỏi BIRD train ở năm client; trong các câu hỏi
  có ít nhất một sample label được, 4,035 không có sample correct với
  pretrained model, còn 2,698 sau 2 warm-up round. Dùng: B5.
- 4.3.1 Sampling. Sample từ global model của round lộ ra lỗi nó đang
  mắc đầu round đó (Fig. 1); mỗi câu hỏi client rút N output ở
  temperature 1, tối đa 256 new token, giữ output lặp trong multiset Y(x)
  (Eq. 6). Dùng: Fig. 1.
- 4.4.1 Execution labeling, hai đoạn. Đoạn một: gold result là đích để
  so; với sample không bị cắt, client trích SQL và execute trên d mở
  read-only; sample correct khi hai kết quả khớp theo quy tắc EX của
  benchmark; execution error khi trích SQL thất bại, query không chạy
  hoặc quá thời gian; execution error và incorrect result đều nhận label
  incorrect (Fig. 1). Đoạn hai: sample bị cắt không được label; gold SQL
  không chạy hoặc quá thời gian thì mọi sample của câu hỏi đó không được
  label; label c(y) chia sample thành hai multiset `Y+(x)` và `Y−(x)`
  (Eq. 7, 8). Dùng: Fig. 1.
- 4.4.2 Database không có row. Vài database của Spider train có schema
  mà không có row; query khác nhau có thể cùng trả kết quả rỗng, nên câu
  hỏi trên các database này không vào pairing.
- 4.5.1 Pair construction, hai đoạn; Algorithm 1 đặt ở đầu 4.5. Đoạn
  một: câu hỏi qualify khi database có row và sample có cả hai label;
  client rút đều M sample từ mỗi multiset, có hoàn lại chỉ khi multiset
  có ít hơn M sample, rồi ghép theo thứ tự rút (Fig. 1); M pair mỗi câu
  hỏi cho mọi câu hỏi trọng số bằng nhau trong một local epoch; câu hỏi
  không có pair không vào loss term nào ở round đó. Đoạn hai: ký hiệu
  `Q_k^t` và `P_k^t`, `|P_k^t| = M |Q_k^t|` (Eq. 9, 10). Dùng: Fig. 1,
  Algorithm 1.
- 4.5.2 Dựng lại pair mỗi round. Ở mỗi preference round client sample
  lại mọi câu hỏi từ `π_{θ^{t−1}}`; khi global model đổi, câu hỏi chưa
  cho pair ở round trước có thể qualify, không thêm communication.
- 4.6.1 Local objective, hai đoạn. Đoạn một: global model là điểm so
  chung của mọi client; client bắt đầu từ `θ^{t−1}` và đóng băng
  `π_ref = π_{θ^{t−1}}` cho round t; objective là DPO loss (Eq. 5, gọi
  là preference term) cộng NLL term trên sample correct (ghi công bằng
  citation); preference term tính trên cả hai output đầy đủ, NLL term
  trên output correct đầy đủ, còn execution label lấy từ SQL được trích.
  Đoạn hai: loss mỗi pair dùng sequence log-probability cộng theo token
  và lấy trung bình qua các pair của round (Eq. 11, 12); term thứ hai là
  λ lần NLL của Eq. 4 với y+ thay y*, chuẩn hóa theo |y+|; β = 0.1,
  λ = 1; kết quả là loss client của Eq. 2 cho preference round. Dùng:
  `tao2024codelutra`, `pang2024irpo`.
- 4.6.2 Hai term làm gì. Preference term dùng y− để model ưu tiên sample
  correct hơn sample có execution error hoặc incorrect result; vì phụ
  thuộc hiệu của hai log-ratio, loss có thể giảm cả khi likelihood của
  y+ giảm; NLL term trực tiếp đẩy likelihood của y+ lên.
- 4.7.1 Aggregation. Server cân mỗi client theo phần training example
  của round: số câu hỏi n_k ở warm-up, số pair `|P_k^t|` ở preference
  round; client không có pair không gửi update và có `p_k^t = 0`;
  average theo Eq. 3.
- 4.7.2 Communication và computation. Mỗi client có update gửi một
  adapter và một số đếm, cùng kích thước update của FedAvg SFT; câu hỏi,
  database, gold SQL, sample, kết quả execution, label và pair ở lại
  client; preference round thêm việc local: sinh N n_k sample, execute
  SQL để label, rồi 1 epoch train trên `P_k^t`; câu cuối trỏ tới
  Algorithm 1. Dùng: Algorithm 1; E1, E2.

Phải giữ:

- Mỗi bước theo thứ tự: làm gì, vì sao, rồi phương trình. Ví dụ của
  Fig. 1 được kể ở 1.4; 4.3 đến 4.5 trỏ tới hình.
- Bốn bước đánh số trên Fig. 2 (Sample, Execute, Pair, Train) khớp 4.3
  đến 4.6.
- CodeLutra chỉ được cite ở objective (4.6.1), cùng `pang2024irpo`; 4.6
  không có câu riêng về length normalization kèm citation.
- Cái thuộc về bài là lịch federated: communication round là đơn vị làm
  mới, global model được broadcast là nguồn sample và reference chung.
  Không câu nào trình bày việc làm mới pair từ model hiện tại, tự nó,
  là mới (`CLAIMS.md`, contribution 2; `checks/01_checks.md`, mục 3).
- Bảy phương trình đánh số, Eq. 6 đến 12. Từ của code ("execution
  reuse", "the labeler") không xuất hiện.
- Computation thêm chỉ nêu ở 4.7.2 và 6.4.

### 5 Experimental setup (từ trang 11, 2 trang)

Mục tiêu: người đọc biết mỗi RQ được kiểm thế nào, và có đủ chi tiết
để tái hiện.

- 5.0 Đoạn dẫn. So các method federated trên BIRD và Spider ở cùng số
  communication round.
- 5.1.1 Research questions. Bốn RQ thành list, mỗi RQ trỏ subsection
  của Section 6 trả lời nó (bảng ở mục 3 của file này).
- 5.2.1 Dataset, hai đoạn. Đoạn một: BIRD cho mọi baseline và partition,
  Spider cho base model và tập evaluation thêm; số câu hỏi và database
  của BIRD train và Spider train; BIRD dev (1,534 câu hỏi) vì test set
  của BIRD không công khai; Spider test (2,147 câu hỏi); database của
  train và evaluation rời nhau. Đoạn hai: cho RQ2, model train trên
  Spider train được đánh giá thêm trên Spider dev (1,034) và hai
  variant: Spider-Syn (thay từ liên quan tới schema bằng từ đồng nghĩa
  chọn tay, 1,034) và Spider-Realistic (bỏ tên column tường minh khỏi
  câu hỏi, 508). Dùng: `li2023bird`, `yu2018spider`,
  `gan2021spidersyn`, `deng2021realistic`.
- 5.2.2 Partition, hai đoạn. Đoạn một: mỗi database cùng mọi câu hỏi
  của nó ở một client; mỗi câu hỏi của hai tập train được chấm easy,
  medium, hard hoặc extra-hard theo tiêu chí của script Spider (BIRD
  parse bằng sqlglot); database chia bốn tier theo tỷ lệ câu hard và
  extra-hard; theo NIID-Bench, tier là partition label và tỷ lệ database
  của client trong mỗi tier rút từ Dirichlet; α nhỏ hơn cho độ khó khác
  nhau nhiều hơn giữa các client. Đoạn hai: partition non-IID chính
  α = 0.1, 5 client cho mỗi tập train; cho RQ2, BIRD train thêm α = 0.5
  với 5 hoặc 10 client, và partition IID chia đều database ngẫu nhiên;
  mọi client tham gia mọi round. Dùng: `li2022niidbench`.
- 5.3.1 Baseline SFT, hai đoạn. Đoạn một: cùng base model, cấu hình
  LoRA, prompt và decoding evaluation với method; No training; Local SFT
  (BIRD, mỗi client một adapter, 3 epoch); Centralized SFT (gộp data, 3
  epoch). Đoạn hai: FedAvg SFT, một trong các thuật toán Zhang et al.
  dùng, train T round và chung T_w round đầu với method; trên cả hai
  benchmark thêm round thứ năm; FedProx SFT trên partition non-IID chính của BIRD,
  μ = 0.01 từ implementation của OpenFedLLM. Dùng: `mcmahan2017fedavg`,
  `zhang2023fl4sp`, `li2020fedprox`, `ye2024openfedllm`.
- 5.3.2 FedDPO. Scheme của OpenFedLLM: pair cố định, reference cố định,
  chỉ DPO loss. Client không có preference dataset, nên FedDPO nhận các
  pair của preference round đầu của method: hai method chung warm-up
  model, sample, execution label và M ở round T_w + 1, và ở round đó chỉ
  khác nhau ở NLL term; sau đó FedDPO giữ các pair đó và global model
  của round đó làm reference; dùng setting của preference round, tổng T
  round kể cả warm-up. Dùng: A6.
- 5.4.1 Metric, hai đoạn. Đoạn một: EX trên greedy prediction, time
  limit 30 s trên BIRD (query và gold SQL cùng nhau) và 60 s trên Spider
  (mỗi query); prediction là execution error khi không chạy được theo
  tiêu chí của 4.4 hoặc bị cắt ở token limit của evaluation; mức độ khó
  theo nhãn của BIRD dev và script của Spider. Đoạn hai: TS, vì một
  query sai có thể khớp gold result trên một database; TS đòi kết quả
  khớp qua các biến thể nội dung database; Spider dev, Spider-Syn và
  Spider-Realistic dùng chung database của Spider dev nên cả ba dùng
  official test suite của Spider dev. Dùng: `zhong2020testsuite`.
- 5.4.2 Test. Ghép outcome của hai method trên cùng câu hỏi, exact
  McNemar test hai phía cho mỗi so sánh chính, Holm correction qua các
  so sánh được test. Dùng: `mcnemar1947note`, `holm1979simple`.
- 5.5.1 Model và prompt. Model chính Qwen2.5-Coder-1.5B-Instruct; cho
  RQ2 thêm Qwen2.5-Coder-0.5B-Instruct và DeepSeek-Coder-1.3B-Instruct
  (họ khác); prompt trình bày schema bằng `CREATE TABLE`, thêm evidence
  của câu hỏi (BIRD) hoặc ba row mẫu mỗi bảng (Spider); đó là prompt
  evaluation của Qwen2.5-Coder, phỏng theo format của Chang và
  Fosler-Lussier. Dùng: `hui2024qwen25coder`, `guo2024deepseekcoder`,
  `chang2023prompt`.
- 5.5.2 Training, hai đoạn. Đoạn một: LoRA khởi tạo chung, rank 16,
  server average hai LoRA factor riêng; module attention và feed-forward
  (q, k, v, o, gate, up, down projection), alpha 32; dropout 0.05 ở SFT
  round và 0 ở preference round; giới hạn sequence 7,168 token cho model
  chính. Đoạn hai: AdamW; learning rate 0.0002 cho SFT (kể cả local và
  centralized SFT) và 5e-05 ở preference round; SFT 16 example mỗi
  update, weight decay 0.01, cosine schedule, learning-rate warm-up 0.03
  số update; preference round 16 pair mỗi update, weight decay 0.0001,
  cosine schedule, warm-up 0.1 số update; M = 2 pair mỗi câu hỏi
  qualify. Dùng: `loshchilov2019adamw`.
- 5.5.3 Evaluation, seed, phần cứng và phần mềm, hai đoạn. Đoạn một:
  greedy decoding, tối đa 256 new token, không repetition penalty;
  training seed 0 mặc định, FedAvg SFT và method thêm seed 1 và 2 cho so
  sánh chính trên BIRD dev; seed 42 cho client partition. Đoạn hai:
  client chạy lần lượt trên một GPU (NVIDIA RTX A5000, 24 GB), labeling
  dùng 16 CPU thread; vLLM cho sampling và evaluation; Python, PyTorch,
  Transformers và PEFT kèm version; repo trong Availability statement
  chứa code, prompt cùng chat template, client partition và setting
  training và evaluation. Dùng: `kwon2023vllm`.

Phải giữ:

- Section 5 không nêu tên CodeLutra; setting của preference round nêu
  bằng giá trị; nguồn của các giá trị đó nằm ở notes
  (`checks/04_checks.md`), không ở bài.
- FedDPO nhận các pair của preference round đầu của method, nói ở 5.3.2
  (limit của A6).
- Chỉ dữ kiện setup: không câu nào kể một setting được chọn thế nào;
  baseline nêu nó là gì, không kể vì sao chạy. Section 5 không có float.
- Đủ để tái hiện: mọi run parameter kèm giá trị, cách chấm độ khó và
  chia partition, hai time limit, seed. Giá trị đã nêu ở Section 4 (T,
  T_w, N, temperature và token limit của sampling, β, λ) không lặp lại.
- Hai variant set (Spider-Syn, Spider-Realistic); Spider-DK không có
  trong bài.

### 6 Results (từ trang 13, 4 trang, Table 2 đến 7, Fig. 3)

Mục tiêu: mỗi RQ có câu trả lời bằng lời, đọc được mà không cần mở
bảng; bảng mang các con số.

- 6.0 Đoạn dẫn. Kết quả sau T = 4 round trừ khi một so sánh ghi round
  khác.
- 6.1.1 Kết quả chính, hai đoạn, với Table 2. Đoạn một: ở seed 0 method
  cao hơn FedAvg SFT 6.19 điểm EX trên BIRD dev và 3.49 trên Spider
  test, ở mọi mức độ khó; ba training seed trên BIRD dev: mean EX từ
  43.63 lên 48.65, gain trung bình 5.02, từ 4.18 đến 6.19, độ lệch chuẩn
  1.04 (FedAvg SFT) và 0.25 (method). Đoạn hai: FedProx SFT gần bằng
  FedAvg SFT trên BIRD dev và method cao hơn cả hai; so với FedDPO (pair
  cố định của preference round đầu) method cao hơn 3.26 và 4.89; trên
  Spider test, ở preference round đầu hai method đi ngược chiều từ
  warm-up adapter chung (Fig. 3); gain EX so với FedAvg SFT và FedDPO
  trên hai benchmark và so với FedProx SFT trên BIRD dev significant ở
  mức 0.05 (exact McNemar, Holm), cũng như gain so với FedAvg SFT ở từng
  seed. Dùng: Table 2, Fig. 3; A1, A3, A6.
- 6.1.2 Gộp gold SQL. Method cao hơn centralized SFT trên data gộp
  (so sánh hai model, không so hai nguồn supervision): trên BIRD dev FedAvg SFT cao hơn mọi model train ở một client;
  centralized SFT thêm dưới một điểm EX trên cả hai benchmark; method cao
  hơn centralized SFT 5.47 và 3.17, cả hai significant. Dùng: Table 2;
  A5, A7.
- 6.1.3 Theo round, với Fig. 3. Từ cùng warm-up adapter, một preference
  round tăng EX nhiều hơn một SFT round nữa (BIRD dev 3.52 so với 0.98);
  FedAvg SFT không tăng thêm sau round 3 và đến round 5 vẫn thấp hơn
  method sau 4 round trên cả hai benchmark. Dùng: Fig. 3; A2, A4.
- 6.1.4 Execution error, với cột execution error của Table 2. Khoảng
  một nửa: 268 xuống 128 (BIRD dev), 173 xuống 84 (Spider test). Dùng:
  Table 2; C1.
- 6.2.1 Partition, với khối trái của Table 3. Method cao hơn FedAvg SFT
  trên cả bốn partition của BIRD train, 4.57 đến 6.19 điểm EX trên BIRD
  dev. Dùng: Table 3; D3.
- 6.2.2 Theo client, đoạn riêng, với Table 4. Mọi client của partition
  chính của BIRD và Spider có tỷ lệ sample correct cao hơn và tỷ lệ
  sample có execution error thấp hơn ở preference round thứ hai so với
  round đầu; model chung tốt lên trên câu hỏi train local ở các client
  rất khác nhau về số câu hỏi và số pair; văn không nêu số, bảng mang
  giá trị từng client. Dùng: Table 4; C6.
- 6.2.3 Base model, với khối phải của Table 3. Gain trên Spider test giữ
  với hai base model khác: 2.10 với Qwen2.5-Coder-0.5B-Instruct, 5.40
  với DeepSeek-Coder-1.3B-Instruct (họ khác); cả hai significant. Dùng:
  Table 3; D1, D2.
- 6.2.4 Tập evaluation, với Table 5. Gain so với FedAvg SFT trên Spider
  dev và hai variant, dưới cả EX và TS; nhỏ nhất ở Spider dev (2.51 EX,
  2.42 TS), lớn nhất ở Spider-Syn (3.87 EX, 3.67 TS). Dùng: Table 5; D4.
- 6.3.1 Training setting, với Table 6. Từ cùng adapter của round 2 và
  cùng training setting của preference round, method cao hơn SFT control
  này 5.67 (BIRD dev) và 3.12 (Spider test). Dùng: Table 6; B9.
- 6.3.2 Warm-up, hai kết quả tách riêng. BIRD dev: ở cùng tổng số
  round, warm-up tăng EX 3.06 điểm (Table 6). Spider: tác dụng của
  warm-up nằm ở TS, tăng 3.20 đến 5.11 điểm trên ba tập có official test
  suite, và khoảng cách giữa EX và TS lớn hơn khi không warm-up trên cả
  ba tập (Table 5). Không thêm số EX của Spider (các bảng đã in). Dùng:
  Table 5, Table 6; B5.
- 6.3.3 Preference term. Preference term cùng NLL term cao hơn chỉ train
  trên sample correct của model: 3.52 (BIRD dev) và 1.26 (Spider test)
  điểm EX; execution error 228 xuống 128 và 126 xuống 84. Dùng: Table 6;
  B4.
- 6.3.4 Làm mới và NLL term so với FedDPO. BIRD dev: gain riêng của làm
  mới pair và reference (2.61, có hoặc không có NLL term) và của NLL
  term (0.65, với pair làm mới hoặc cố định) cộng thành khoảng cách tới
  FedDPO. Đoạn chỉ nói BIRD dev; kết quả Spider test của bốn tổ hợp nằm
  trong Table 6, không có câu nào đọc nó. Dùng: Table 2, Table 6; B1, B3,
  B10.
- 6.3.5 Một site. Trên Spider test, preference round federated cách cùng
  preference training trên data gộp tại một site 0.75 điểm EX. Dùng:
  Table 6; B7.
- 6.4.1 Communication. Update cùng kích thước như FedAvg SFT: mỗi client
  có update gửi một LoRA adapter 73.9 MB và một số nguyên; full model
  3,087.4 MB. Dùng: E1.
- 6.4.2 Computation, với Table 7. Preference round thêm sampling và
  labeling local; qua 4 round GPU time tăng 27% (BIRD) và 12% (Spider);
  CPU labeling trung bình 65.6 và 1.1 phút mỗi client qua hai preference
  round, trên BIRD phần lớn là query chạm time limit; với round thứ năm,
  GPU time của FedAvg SFT gần bằng method trên BIRD (865 so với 879
  phút) và vượt method trên Spider (620 so với 555), trong khi EX vẫn
  thấp hơn 5.80 và 4.28 điểm. Dùng: Table 7; E2.

Phải giữ:

- Mỗi đoạn mở bằng phát hiện, viết bằng lời. Văn chỉ nêu số mà một bảng
  hoặc hình của bài mang; một ngoại lệ owner đã nhận: execution error
  của hàng No preference term ở 6.3.3.
- So sánh tại một site chỉ ở 6.3.5 và Table 6.
- Phép so đã test (6.1.1, 6.1.2, 6.2.3) nói bằng lời, không in p-value;
  ablation (6.3) đọc như chênh lệch quan sát được.
- Không nêu: incorrect result, nguyên nhân lỗi schema-binding, độ đồng
  thuận giữa client update, aggregation weight khác, client 4 của
  Spider, Spider-DK, cách chọn một setting. Bài không có Fig. 4 hay
  bảng nguyên nhân lỗi; các nội dung đó ở `extended.tex` (bảng label
  theo client đầy đủ cũng ở đó; Table 4 là bản gọn).
- Không pointer "(Section x)" trong Section 6. Caption gọi tên thứ float
  cho thấy và giải thích ký hiệu.

### 7 Discussion (từ trang 17, 1 trang)

Mục tiêu: người đọc hiểu vì sao method hiệu quả, mỗi phần của thiết kế
đóng góp gì, kết quả đứng đâu so với kết quả centralized, và phạm vi
của nó.

- 7.1 Hypothesis và preference term. Gold SQL là target ở warm-up và
  cấp kết quả để label ở preference round; gain so với FedAvg SFT trên
  hai benchmark ủng hộ hypothesis rằng client cải thiện được model chung
  bằng label local; ablation cho thấy đưa rejected sample vào qua
  preference term giảm execution error trên cả hai benchmark. Dùng: A1,
  B4.
- 7.2 Hai vai trò của gold SQL, warm-up và làm mới. Gold query trả lời
  câu hỏi khi row đổi, còn label ở client kiểm query trên row client
  đang giữ; warm-up cho nhiều câu hỏi có sample correct; diễn giải của
  bài, nói là diễn giải: TS cao hơn trên Spider với warm-up cho thấy
  training ban đầu giúp model sinh query đúng qua các biến thể của test
  suite; làm mới pair quanh global model của round giữ tín hiệu bám lỗi
  hiện tại của nó; ablation trên BIRD dev cho EX cao hơn với warm-up và
  với làm mới cả pair và reference. Dùng: B5, B1.
- 7.3 Liên hệ với kết quả centralized. Zhai et al. báo EX cao hơn với
  DPO trên pair reasoning trace có execution label, ở một site; ở đây
  gain so với FedAvg SFT khi client tính label riêng và train model
  chung trên chúng. Dùng: `zhai2025excot`.
- 7.4 Phạm vi và future work. Cần gold SQL cho mỗi câu hỏi train và
  database chạy được query; label, như EX, so kết quả trên một database;
  tiếng Anh, SQLite, tối đa 10 client, mọi client tham gia mọi round;
  câu hỏi, database và kết quả execution ở lại client. Future work:
  partial participation, differential privacy cho adapter upload,
  aggregation tính tới khác biệt giữa pair của các client.

Phải giữ:

- Không số nào ngoài số client ở 7.4; không pointer về section.
- Giới hạn chỉ ở 7.4, một đoạn phạm vi và future work; không câu nào
  nhượng bộ hay tự hạ kết quả.
- Không nhắc lại so sánh tại một site (đó là 6.3.5 và Table 6).
- Diễn giải ở 7.2 được nói là diễn giải, không như nguyên nhân đã chứng
  minh.
- Không nêu federated GRPO, incorrect result, độ đồng thuận giữa update
  hay lỗi schema-binding.

### 8 Conclusion (trang 18, hai đoạn ngắn)

- 8.1 Hai đoạn. Đoạn một: method cho client train model Text-to-SQL
  chung bằng execution label từ database của mình mà không tăng kích
  thước upload; ở cùng số round gain EX so với FedAvg SFT 5.02 (BIRD
  dev, trung bình 3 training seed) và 3.49 (Spider test); execution
  error giảm khoảng một nửa trên hai benchmark. Đoạn hai: next step:
  kiểm query với gold result trên nhiều phiên bản của database local,
  theo nguyên tắc của test-suite evaluation. Dùng: A1, C1.

Phải giữ:

- Hai số EX, không số nào khác; không nêu computation.
- Câu kết là next step. Không claim nào ngoài limit của `CLAIMS.md`.

## 5. Floats

Đánh số theo thứ tự nhắc lần đầu.

| Số | Nội dung | File |
|---|---|---|
| Fig. 1 | một câu hỏi BIRD train ở client k: (a) FedAvg SFT train trên gold SQL mà không execute; (b) preference round đầu: 10 sample, label theo execution, 2 pair | `fig_idea`, vẽ ở `paper/figures/fig_idea.svg`, render bằng `render.py` |
| Table 1 | các method federated liên quan theo task, client supervision, preference pair, objective, reference model | viết trong `sections/02_related.tex` |
| Fig. 2 | overview: warm-up round (FedAvg SFT trên gold SQL) và preference round với bốn bước Sample, Execute, Pair, Train | `fig_method_overview`, vẽ ở `paper/figures/fig_method_overview.svg` |
| Algorithm 1 | toàn bộ training procedure | viết trong `sections/04_method.tex`, khai báo ở đầu 4.5 |
| Table 2 | BIRD dev và Spider test: EX, EX theo mức độ khó, Δ so với FedAvg SFT, số execution error; hai hàng trung bình 3 seed trên BIRD dev | `tab_main`, sinh bởi `tools/paper_numbers.py` |
| Fig. 3 | EX theo round trên BIRD dev và Spider test, mức centralized SFT, khoảng cách với FedAvg SFT sau 4 round | `fig_rounds`, sinh bởi `tools/charts.py` |
| Table 3 | trái: bốn partition của BIRD train (BIRD dev); phải: ba base model (Spider test) | `tab_federated`, `tab_models`, sinh bởi `tools/paper_numbers.py` |
| Table 4 | theo client của hai partition chính: số câu hỏi train, số pair ở hai preference round (round 3 và 4), tỷ lệ sample correct và tỷ lệ sample có execution error ở hai round đó | `tab_clients_main`, sinh bởi `tools/paper_numbers.py` |
| Table 5 | EX và TS trên Spider dev, Spider-Syn, Spider-Realistic: FedAvg SFT, method không warm-up, method, hàng Δ so với FedAvg SFT | `tab_robust`, sinh bởi `tools/paper_numbers.py` |
| Table 6 | ablation trên BIRD dev và Spider test sau 4 round, Δ so với method | `tab_ablation`, sinh bởi `tools/paper_numbers.py` |
| Table 7 | GPU time và thời gian labeling mỗi client qua 4 round | `tab_cost`, sinh bởi `tools/paper_numbers.py` |

Bài không có Supplementary Materials. Phần bài không in nằm ở
`extended.tex` ("FedExec-SQL: Extended Results and Reproduction
Details", 9 trang, build thành `build/extended.pdf`, chép sang
`fedicl-sql/docs/extended_results/` bằng `make repo-docs`), không thuộc
bản nộp. Các section của nó: The prompt; Labels at each client;
Statistical tests and the gain by database; Settings; Federated setups;
Results by round, ablations, and test-suite analysis; Execution labels
and time limits.

## 6. Open

1. Bốn statement đang ghi "To be completed.": Funding, Author
   Contributions, Availability of Data and Materials, Conflicts of
   Interest.
2. Author block đang là placeholder.
3. Trước khi nộp: điền bốn statement và author block; ghi địa chỉ repo
   code trong Availability of Data and Materials; repo public lúc nộp.

### Lượt sửa ngày 2026-12-10: phần còn chờ kết quả

Mục đích: phần federated của bài đứng trên kết quả đo được trên cả hai
benchmark.
Lý do và số: `paper/notes/LAB_LOG.md`, 2026-12-10. Khi một mục được viết
vào văn, dòng bước tương ứng ở mục 4 được sửa theo và mục đó rời khỏi
đây.

Đã viết ngày 2026-12-10 (owner duyệt): R1 bảng theo client ở 6.2.2
(Table 4), R2 contribution 2 dựa trên nó, R3 survey của CMC ở 2.3.1.
Bài vẫn 21 trang.

Chờ kết quả (GPU chưa chạy):

| # | Bước | Người đọc cần hiểu gì | Chờ |
|---|---|---|---|
| R6 | 6.3.5 và ô BIRD của hàng "Preference rounds at one site" (Table 6); vế thứ hai của contribution 2; câu kết abstract, 6.1.2, 7.3 và 8.1 nếu số cho phép | trên cả hai benchmark, preference round federated so với cùng preference training trên data gộp tại một site; cùng centralized SFT và FedAvg SFT, bài có đủ bốn ô (SFT hay preference, federated hay một site), nên câu "execution label local hơn gộp gold SQL" không còn so chéo hai trục | `bird_pooled_k2` (đã queue, `fedicl-sql` `26a596c5`); ô đang in `??` |

R7 (baseline federated GRPO) đã bỏ ngày 2026-12-10 (owner: chi phí
khoảng 44 giờ; outline của thầy không có GRPO và xếp federated
reinforcement learning vào hướng mở rộng). Các line `bird_grpo`,
`bird_grpo_lr5e5`, `grpo`, `grpo_lr5e5` rời queue; 5.3 không thêm
baseline và Table 2 không thêm hàng.

Không đưa vào bài (giữ ở notes cho rebuttal): bảng execution filter
(`tab_filter`); câu về cách chọn số warm-up round; FedPref (fact row AM và entry
bib có sẵn), FedTOPS, vision paper về reference reset, FedDePO.
Bảng độ đồng thuận giữa client update (`tab_agreement_main`) vào 6.2
từ 2026-12-11 (lượt sửa bốn RQ bên dưới).

### Lượt sửa ngày 2026-12-10: bốn RQ của thầy

Mục đích: bài trả lời research problem và bốn research question thầy
đặt (`mentor-guideline-feedback/1-FedExec-SQL-Outline.pdf`, mục 4.1),
theo thứ tự của thầy. Văn hiện có đặt bốn câu hỏi theo cái đã đo; thí
nghiệm phần lớn giữ nguyên, khung và cách xếp kết quả đổi. Lý do và số:
`paper/notes/LAB_LOG.md`, 2026-12-10. Lượt này chờ owner duyệt trước
khi giao cho người viết; khi một mục được viết vào văn, mục 1 đến 5 của
file này sửa theo và mục đó rời khỏi đây.

Research problem (lời của thầy, bỏ cụm "and execution environments"):
"How can multiple clients collaboratively improve a shared Text-to-SQL
model by exploiting locally generated SQL execution feedback and
preference optimization, while preserving database privacy and
addressing heterogeneous schemas and data distributions?"

Bốn RQ, nguyên văn của thầy:

| RQ | Câu hỏi | Trả lời ở | Bằng chứng đã có | Còn chờ |
|---|---|---|---|---|
| RQ1 | Does execution-guided preference optimization improve Text-to-SQL generation performance compared with conventional federated SFT? | 6.1 | Table 2, Fig. 3 (A1 đến A7, C1); ba base model và ba tập Spider (D1, D2, D4), chuyển từ 6.2 sang | không |
| RQ2 | How effective is the proposed framework in handling heterogeneous clients with non-IID database distributions? | 6.2 | bốn partition của BIRD train, 5 và 10 client (D3); theo client (C6); local SFT thấp nhất và cao nhất so với model chung (A7) | R8 và R11, rồi R9 nếu một trong hai cho kết quả |
| RQ3 | How much communication and computational overhead can be reduced through LoRA-based federated preference optimization? | 6.3 | adapter so với full model (E1); GPU time và labeling so với FedAvg SFT, kể cả round thứ năm (E2) | R10 |
| RQ4 | What are the contributions of client-side execution feedback, preference construction, and federated aggregation to the overall performance? | 6.4 | SFT control (B9); preference term, NLL term, làm mới, warm-up (B4, B3, B1, B10, B5); một site trên Spider (B7); trọng số aggregation (B6, chưa in) | R6 |

Mỗi RQ được trả lời thế nào.

- RQ1. Có. Giữ các bước 6.1.1 đến 6.1.4. Hai bước 6.2.3 (base model) và
  6.2.4 (tập evaluation của Spider) chuyển về đây: chúng nói gain rộng
  tới đâu, không nói về client heterogeneity.
  Về cơ chế (owner, 2026-12-10): 6.1 nêu execution error giảm khoảng
  một nửa ở cả hai benchmark như một quan sát từ cột Err của Table 2
  (268 xuống 128 trên BIRD dev, 173 xuống 84 trên Spider test); bài
  không viết rằng đó là toàn bộ gain và không đặt method cạnh việc lọc
  query lúc inference. Bảng execution filter ở lại notes cho rebuttal
  (C28). Bằng chứng chính của RQ1 là BIRD dev.
- RQ2. Kết luận nêu đúng cái số liệu cho thấy. Gain so với FedAvg SFT
  giữ từ 4.57 đến 6.19 điểm EX qua bốn partition và ở từng client
  (Table 3 trái, Table 4). Method cao hơn centralized SFT ở mọi
  partition, kể cả 10 client. Skew về độ khó không làm FedAvg SFT giảm
  (IID 42.50, α = 0.1 42.57); thứ làm giảm là số client (5 lên 10
  client ở α = 0.5: FedAvg SFT 44.65 xuống 41.46, method 49.22 xuống
  46.74). Bài không viết rằng method khắc phục non-IID. Mọi partition,
  kể cả IID, giao mỗi database cho một client, nên schema của các
  client luôn rời nhau; 5.2.2 nói rõ điều này.
  Thêm (owner duyệt, 2026-12-11): 6.2 thêm một
  bước về cơ chế, từ bảng agreement đã sinh sẵn (`tab_agreement_main`,
  mean cosine giữa các client update). Ở preference round đầu trên BIRD
  các client update đồng hướng (0.31; 0.27 đến 0.35 qua chín setup),
  trong khi FedAvg SFT ở cùng round là 0.01, SFT ở setting của
  preference round 0.09, chỉ NLL 0.08; preference round thứ hai 0.05.
  Client có schema rời nhau vẫn kéo model về một hướng khi học từ
  execution label.
- RQ3. Hai phần. Communication: client chỉ train và gửi adapter, 18.5
  triệu trên 1.54 tỉ parameter, 73.9 MB so với 3,087.4 MB của full
  model mỗi lượt upload; lượng upload bằng FedAvg SFT. Computation:
  preference round thêm sampling và labeling ở client (GPU time +27%
  trên BIRD, +12% trên Spider; labeling 65.6 và 1.1 phút mỗi client); ở
  cùng GPU time, FedAvg SFT với round thứ năm vẫn thấp hơn. Mức giảm là
  của LoRA so với trao đổi cả model và mọi baseline cũng có; bài không
  viết rằng method giảm computation so với FedAvg SFT. Các số
  communication vào Table 7 thay vì chỉ nằm trong câu.
  Thêm (owner duyệt, 2026-12-11): 6.3 thêm
  accuracy theo cost, từ số theo round đã có: EX theo MB upload cộng
  dồn và theo GPU time (trên BIRD dev method đạt 46.22 sau 3 round
  upload, FedAvg SFT sau 5 round là 42.96). Vế computation của LoRA so
  với full fine-tuning lấy số đo từ R10.
- RQ4. Table 6 xếp theo ba thành phần của thầy, các hàng giữ nguyên.
  Client-side execution feedback và preference term đọc thành bậc
  thang (owner duyệt, 2026-12-11), mỗi bậc thêm một thứ vào bậc
  trước ở cùng setting training: FedAvg SFT ở setting của preference
  round (43.09 BIRD dev, 75.08 Spider test); thêm execution label,
  chỉ NLL trên sample correct (45.24, +2.15; 76.94, +1.86); thêm
  preference term, tức method (48.76, +3.52; 78.20, +1.26). Trên BIRD
  dev execution error đứng yên ở bậc giữa (228 và 228) và chỉ giảm
  khi có preference term (128). Các hàng còn lại của preference
  construction: warm-up (câu hỏi cần
  sample correct mới có pair), preference term, NLL term, làm mới pair
  và reference, FedDPO. Federated aggregation: preference round tại một
  site (ô BIRD chờ R6), local SFT so với FedAvg SFT, và trọng số
  aggregation (đổi sang số câu hỏi hoặc chia đều dịch EX tối đa 0.20
  điểm trên BIRD dev, 0.52 trên Spider test), in thành một câu có số
  trong bảng.

Đổi theo section.

| Section | Đổi gì | Theo outline của thầy |
|---|---|---|
| 1 Introduction | 1.1 nêu client heterogeneity là một challenge của setting mà RQ2 đo (dòng "Non-IID không phải challenge" ở Phải giữ được thay: bài nêu challenge, không claim một cơ chế riêng cho nó). 1.3 kết bằng research problem ở trên thay cho câu hỏi mở hiện có. Contribution 3 gọi tên bốn trục đánh giá: accuracy, client heterogeneity, communication, computation | Research Challenges 1 đến 4; Research Gaps 1 đến 3; Main Contributions 4 |
| 2 Related work | không đổi; 2.1 đến 2.5 đã trùng | 2.1 đến 2.5 |
| 3 Preliminaries, 4 Method | không đổi; các bước 3.1 đến 3.9 của thầy đã có ở 3.1, 4.1 đến 4.7 và Algorithm 1 (3.3 Federated Model Initialization là warm-up, 4.2) | 3.1 đến 3.9 |
| 5.1 | bốn RQ của thầy, đúng thứ tự | 4.1 |
| 5.2, 5.5 | base model và tập Spider thêm ghi cho RQ1 thay vì RQ2; 5.2.2 thêm một vế: mọi partition đều rời nhau về schema | 4.2, 4.3 |
| 6 Results | 6.1 RQ1 (6.1.1 đến 6.1.4, rồi 6.2.3 và 6.2.4 hiện có); 6.2 RQ2 (6.2.1, 6.2.2, thêm bước về số client và so với centralized SFT theo partition); 6.3 RQ3 (6.4.1 và 6.4.2 hiện có); 6.4 RQ4 (6.3.1 đến 6.3.5 hiện có, xếp theo ba thành phần) | 4.6, 4.7 |
| 7 Discussion | 7.4 giữ một đoạn phạm vi và future work; future work có thể nêu federated reinforcement learning với execution reward (thầy xếp nó vào hướng mở rộng; dòng "Không nêu federated GRPO" ở Phải giữ được nới cho đúng một vế này) | 5 (Limitations, Potential extensions) |
| 8 Conclusion | không đổi | 5 |

Hai dòng "Không nêu" ở phần Phải giữ của 6 và 7 được nới cho đúng
hai thứ lượt này thêm: độ đồng thuận giữa client update (6.2) và
trọng số aggregation khác (6.4). Các mục còn lại của hai dòng đó giữ
nguyên.

Floats đánh số lại theo thứ tự nhắc lần đầu: Table 3 (khối phải, base
model) và Table 5 hiện có (tập Spider) được nhắc ở 6.1; Table 3 (khối
trái, partition) và Table 4 (theo client) ở 6.2; Table 7 hiện có (cost,
thêm các số communication) đứng trước Table 6 hiện có (ablation). Số
float cuối cùng chốt khi viết.

Không lấy từ outline của thầy, kèm lý do.

| Điểm của outline | Vì sao không lấy |
|---|---|
| Cụm "execution environments" trong research problem | Bài chỉ chạy SQLite và mọi client đều chạy được query; chính outline xếp khác biệt SQL dialect vào Limitations |
| Research Gap 4: naive aggregation không xử lý được khác biệt preference distribution giữa client | Số đo không ủng hộ: đổi trọng số aggregation dịch EX tối đa 0.20 và 0.52 điểm; FedProx SFT hơn FedAvg SFT 0.19 điểm. Bài dùng FedAvg theo số pair |
| Objective "reduce communication and computational overhead through parameter-efficient fine-tuning" và câu kết "improvements in computational efficiency", nếu hiểu là method giảm computation so với FedAvg SFT | Lấy đúng như lời: mức giảm là của LoRA so với full fine-tuning, có số đo từ R10. Không viết thành method giảm computation so với FedAvg SFT: method tốn thêm (Table 7) |
| RQ2 hiểu như "method xử lý được non-IID" | FedAvg SFT không giảm dưới skew đã dựng; kết luận là gain ổn định và tác động của số client |
| Challenges, gaps, objectives, limitations, extensions dạng list; limitations và extensions ở Conclusion | Các bài federated của CMC viết thành văn và gộp giới hạn vào discussion; bài giữ một đoạn ở 7.4 |
| "Additional computational cost" trong Limitations | Cost có chỗ riêng ở 6.3; 7.4 không nhắc lại |

Chờ kết quả cho lượt này.

| # | Bước | Người đọc cần hiểu gì | Chờ |
|---|---|---|---|
| R6 | như hàng R6 ở trên | vế federated aggregation của RQ4 trên BIRD | `bird_pooled_k2` |
| R8 | chưa vào bài; quyết R9 | với 10 client, bước cập nhật của global model nhỏ đi (norm của update sau average trên norm trung bình của client update ở FedAvg SFT round 4: 0.48 đến 0.54 với 5 client, 0.40 với 10 client); server learning rate lớn hơn 1 có lấy lại EX không | probe không train: average lại các client adapter đã có của line 10 client với server learning rate 1.5 và 2.0, rồi evaluate (`PIPELINE_NEXT.md`) |
| R9 | 6.2, một hàng hoặc một bảng nhỏ | nếu R8 cho gain từ khoảng 1 điểm: FedAvg SFT và method với server learning rate đó ở 10 client, rồi cặp 20 client; nếu không: cân nhắc riêng cặp 20 client | chưa queue; owner quyết sau R8 |
| R10 | 6.3, một vế và một hàng của bảng cost | LoRA giảm bao nhiêu computation và upload ở client so với full fine-tuning, đo được: một client round SFT và một client round preference trên Qwen2.5-Coder-0.5B, LoRA và full fine-tuning trong cùng harness (GPU time, peak VRAM, byte upload); không evaluate (model chính không full fine-tune được trên card 24 GB) | probe `fullft_cost` (owner, 2026-12-11; `PIPELINE_NEXT.md`) |
| R11 | chưa vào bài; quyết cùng R8 | average A và B riêng cho mean(B)·mean(A), khác với mean của các tích B·A khi client lệch nhau; average trong không gian tích rồi cắt về rank 16 có đổi EX không, và hai cách lệch nhau bao nhiêu ở 5 và 10 client. Upload vẫn là một adapter | probe `product_avg` (owner, 2026-12-11), không train, trên bốn round của R8 |

Đã có sẵn, để ngoài queue: `bird_local_k2` (preference round chạy riêng
ở từng client trên BIRD), hàng "local" của chính method cho RQ4; chạy
khi owner muốn bộ ba local, federated, một site cho method.
