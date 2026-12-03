# Dàn ý bài báo (v2)

Cấu trúc, ngân sách trang và dàn ý từng đoạn của v2, lập sau feedback
của mentor cho v1 (`paper/notes/MENTOR_FEEDBACK_V1.md`); v1 ở commit
`a314656`. Claim id (A1 đến E2) là của `CLAIMS.md`. Dàn ý nói mỗi đoạn
làm gì và dùng gì; nó không phải câu chữ của bài.

## 0. Các phase

Bài đi qua bốn phase; mỗi phase làm nội dung rõ thêm một mức. Trạng
thái là một trong: xong, chờ duyệt, đang làm, chưa bắt đầu.

| # | Phase | Nội dung của phase | Trạng thái |
|---|---|---|---|
| 1 | Khung bài | Bài nói gì: câu chuyện, contributions, bốn research question, problem formulation, cấu trúc section và ngân sách trang | chờ duyệt |
| 2 | Dàn ý từng đoạn | Mỗi đoạn của bài một dòng: ý của đoạn và thứ nó dùng (float, claim, citation) | chờ duyệt |
| 3 | Viết từng đoạn | Văn của từng đoạn, đặt cạnh dòng dàn ý của nó; Introduction viết trước | chưa bắt đầu |
| 4 | Trình bày bài | Bài đã dàn trang: hình, bảng, phương trình, số trang so với trần 22, format của CMC | chưa bắt đầu |

Ở phase 3, mỗi đoạn trong `sections/*.tex` mang một dòng comment
`%% P <id>` ngay trước nó, với id của dòng dàn ý (ví dụ `%% P 1.3`,
`%% P A` cho abstract), để trang viết bài (Artifact, sinh bởi
`paper/notes/tools/writing_page.py`) ghép văn với dàn ý.

## Câu chuyện

Trong federated Text-to-SQL, client giữ các database mà federated
fine-tuning chưa từng chạy một query nào trên đó. Chạy chính các query
của model trên những database này cho ra ví dụ correct và incorrect mà
chỉ client label được. Train trên các ví dụ đó, sau các warm-up round
có giám sát, nâng model chung, còn client không upload gì thêm so với
trước.

## 1. Cấu trúc và ngân sách trang

Trần 22 trang (owner, 2026-12-03; phí gồm 15 trang, 100 USD mỗi trang
thêm). Cột v1 đo từ `build/main.pdf` (19 trang); cột v2 là ước lượng.
Trạng thái của một section: dàn ý, đang viết, đã viết, đã check.

| # | Section | Subsections | Floats | v1 | v2 | Trạng thái |
|---|---|---|---|---|---|---|
|   | Title, abstract, keywords | | | 0.9 | 0.9 | dàn ý |
| 1 | Introduction | không chia | Fig. 1 | 2.0 | 2.0 | dàn ý |
| 2 | Related work | 2.1 Text-to-SQL; 2.2 Execution-guided Text-to-SQL; 2.3 Federated fine-tuning of language models; 2.4 Preference optimization; 2.5 Positioning | Table 1 | 2.0 | 2.5 | dàn ý |
| 3 | Preliminaries | 3.1 Problem formulation; 3.2 Federated averaging with LoRA; 3.3 Direct preference optimization | | (trong Method) | 1.0 | dàn ý |
| 4 | Method | 4.1 Overview; 4.2 Warm-up rounds; 4.3 Sampling from the global model; 4.4 Execution labeling; 4.5 Pair construction; 4.6 Local objective; 4.7 Aggregation and communication; 4.8 Training algorithm | Fig. 2, Algorithm 1 | 2.6 | 3.5 | dàn ý |
| 5 | Experimental setup | 5.1 Research questions; 5.2 Datasets and federated partitions; 5.3 Baselines; 5.4 Metrics; 5.5 Implementation | | 1.6 | 1.8 | dàn ý |
| 6 | Results | 6.1 RQ1; 6.2 RQ2; 6.3 RQ3; 6.4 RQ4 | Table 2 đến 6, Fig. 3, Fig. 4 | 5.3 | 5.5 | dàn ý |
| 7 | Discussion | không chia | | 0.6 | 0.7 | dàn ý |
| 8 | Conclusion | không chia | | 0.3 | 0.3 | dàn ý |
|   | Statements, references | | | 3.5 | 3.8 | v1 |
|   | Tổng | | | 18.8 | 22.0 |  |

Ước lượng chạm trần, không dư. Phần tăng: Related work (+0.5), Method
với Algorithm 1 và ví dụ đi qua từng bước (+1.9 so với phần method của
v1 sau khi tách Preliminaries), bảng cost về bài chính (+0.4),
references (+0.3). Phần giảm: chữ của Results, từ khoảng 2,050 từ xuống
khoảng 1,500, vì bảng đã mang số. Nếu bản build vượt 22 trang, cắt theo
thứ tự: Fig. 4 xuống Supplementary; đoạn 5.5 thứ hai xuống Table S2;
2.1.1 và 2.1.2 gộp thành một đoạn.

Mọi section mở bằng một đoạn dẫn ngắn trước subsection đầu tiên.

## 2. Problem formulation (3.1)

- K client; client k giữ D_k gồm n_k bộ ba (câu hỏi q, database d, gold
  SQL y*), với d thuộc các database của client k. Không phần nào của
  D_k rời client. Gold SQL là bắt buộc.
- exec(y, d), kết quả của query y trên d, chỉ tính được ở client giữ d.
  Sample y của câu hỏi q là correct khi exec(y, d) = exec(y*, d), ngược
  lại là incorrect.
- Model pi_theta là pretrained model đóng băng cộng LoRA adapter theta;
  chỉ theta được train, gửi và average.
- Mục tiêu, bằng lời: một adapter chung cho EX cao trên database không
  có trong dữ liệu train.
- Objective viết theo round, giữ dạng sum_k p_k L_k của FedAvg:
  F^t(theta) = sum_k p_k^t L_k^t(theta), và round t là một round FedAvg
  trên F^t, bắt đầu từ theta^{t-1}. Ở warm-up round, L_k^t là NLL trung
  bình theo token của gold SQL và p_k^t = n_k / sum_j n_j; cả hai không
  đổi theo t, nên đây là objective quen thuộc
  theta* = argmin theo theta của sum_k p_k L_k(theta) của FedAvg SFT. Ở
  preference round t, L_k^t(theta; theta^{t-1}) là loss DPO + NLL trên
  các pair P_k^t ghép từ sample của global model theta^{t-1}, cũng là
  reference model, và p_k^t = |P_k^t| / sum_j |P_j^t|. Objective của
  preference round đổi theo round, nên bài không viết một theta* cho
  cả quá trình train.

Notation như v1 (q là câu hỏi, x là prompt) để các phương trình giữ
dạng; bảng ký hiệu ở `TERMS.md`.

## 3. Research questions (5.1)

| RQ | Câu hỏi | Trả lời ở | Claims |
|---|---|---|---|
| RQ1 | Does training on client-side execution labels raise accuracy over federated SFT and federated DPO at the same number of rounds, and which errors does it remove? | 6.1; Table 2, Fig. 3, Fig. 4 | A1 đến A7, C1, C2, C5, C6 |
| RQ2 | Does the gain hold across client partitions, models and evaluation sets? | 6.2; Table 3, Table 4 | D1 đến D4 |
| RQ3 | What does each component contribute: the warm-up rounds, the two terms of the loss, the renewal of pairs and reference, the aggregation? | 6.3; Table 5, Table 4 | B1 đến B9, C7 |
| RQ4 | What does the method cost a client in computation and communication against FedAvg SFT? | 6.4; Table 6 | E1, E2 |

## 4. Dàn ý từng đoạn

Mỗi dòng là một đoạn văn: ý của đoạn, rồi thứ nó dùng (float, claim,
citation key). Số ghi ở đây để biết đoạn nào mang số nào; trong bài số
đi qua macro.

### Abstract (một đoạn, 200 đến 250 từ, không citation)

1. Bối cảnh: các tổ chức giữ database và câu hỏi kèm gold SQL không
   chia sẻ được; federated fine-tuning cho họ train chung một small
   language model cho Text-to-SQL.
2. Gap: federated SFT chỉ học từ gold SQL; trong lúc train không query
   nào được chạy trên database của client.
3. Method: FedExec-SQL. Sau các warm-up round, mỗi preference round
   client sample query từ global model, execute trên database của
   mình, label theo kết quả của gold SQL, ghép pair và train với DPO
   term cộng NLL term; server average các adapter.
4. Client vẫn chỉ upload LoRA adapter, như FedAvg SFT.
5. Kết quả, đặt cuối: sau cùng 4 round, cao hơn FedAvg SFT 6.19 EX trên
   BIRD dev và 3.49 trên Spider test; cao hơn FedDPO và centralized
   SFT; execution error giảm khoảng một nửa. Không thêm số nào khác.

### 1 Introduction (2.0 trang, có Fig. 1)

Thứ tự: motivation, challenges, gap, objective và ý tưởng,
contributions, roadmap.

- 1.1 Motivation. Text-to-SQL cho người không viết SQL truy vấn được
  database; small language model đã fine-tune đủ tốt để một tổ chức tự
  chạy. Dùng: `yu2018spider`, `li2023bird`, `li2024codes`,
  `li2025omnisql`, `sheng2025slmsql`.
- 1.2 Vì sao federated. Dữ liệu train (câu hỏi, gold SQL, database) nằm
  ở từng tổ chức và không gộp được; federated learning với LoRA train
  chung một model mà dữ liệu ở lại client. Nói một lần rằng "federated
  Text-to-SQL" là federated training của model. Dùng:
  `mcmahan2017fedavg`, `hu2022lora`, `ye2024openfedllm`,
  `kuang2024fsllm`, `zhang2023fl4sp`.
- 1.3 Challenges, một đoạn văn xuôi (không list). Ba khó khăn nối
  nhau: (a) SFT bắt chước một gold SQL cho mỗi câu hỏi, nên model vẫn
  sinh query không chạy được hoặc trả sai kết quả mà training không hề
  thấy; (b) tín hiệu chỉ ra các lỗi đó là kết quả execution, mà
  execution chỉ làm được ở client giữ database và kết quả không rời
  client; (c) các client khác nhau về database và độ khó câu hỏi
  (non-IID), và không client nào có sẵn preference data. Không nói
  method giải heterogeneity; bài đánh giá dưới partition non-IID.
- 1.4 Gap, một đoạn. (a) Các method học từ execution (decoding,
  reinforcement learning, preference optimization) cần database và dữ
  liệu train ở cùng một nơi; (b) federated Text-to-SQL đã có chỉ train
  bằng SFT; (c) federated DPO đã công bố train trên preference dataset
  cố định với reference cố định. Câu chốt: chưa có method federated
  training nào cho Text-to-SQL dùng execution trên database của client
  làm supervision ("to our knowledge"). Dùng: `ni2023lever`,
  `papicchio2025think2sql`, `yao2026arctic`, `tao2024codelutra`,
  `zhai2025excot`, `zhang2023fl4sp`, `ye2024openfedllm`; limit 5 của
  `CLAIMS.md`, mục 4.
- 1.5 Objective và ý tưởng, với Fig. 1. Mở bằng một câu mục tiêu: train
  chung một model Text-to-SQL học được từ execution trên database của
  client, mà client không gửi gì ngoài adapter. Ý tưởng: database đã
  nằm sẵn ở client; client chạy chính các query do model sinh và so
  với kết quả của gold SQL, nên một gold SQL thành nhiều query có
  label, và chỉ client tính được label này. Đi qua ví dụ của Fig. 1: 10
  sample, 8 correct, 1 incorrect result, 1 execution error, ghép thành
  2 pair. Kết bằng hai câu gọi tên FedExec-SQL và hai loại round của
  nó (warm-up round, preference round).
- 1.6 Contributions, 3 bullet như `CLAIMS.md`, mục 2, mỗi bullet trỏ
  section của nó. Framework và kết quả chỉ nói ở đây, không có đoạn
  riêng trước đó:
  1. Nguồn supervision: execution ở client biến một gold SQL thành
     nhiều query correct và incorrect của chính model, chỉ client
     label được; method federated training đầu tiên cho Text-to-SQL
     dùng nó, "to our knowledge" (Section 2.5, 3.1).
  2. Framework FedExec-SQL: warm-up round là FedAvg SFT; ở preference
     round client sample từ global model của round, execute và label,
     ghép pair, train với DPO term cộng NLL term, global model của
     round làm reference; server average adapter theo số pair; thứ
     client upload không đổi (Section 4).
  3. Kết quả, tối đa ba số: cao hơn FedAvg SFT 6.19 EX trên BIRD dev và
     3.49 trên Spider test sau cùng số round, cao hơn FedDPO và
     centralized SFT; gain giữ ở partition, model và evaluation set
     khác; từng component có đóng góp đo được, gồm warm-up round; chi
     phí là computation ở client (GPU time +27% trên BIRD),
     communication không đổi (Section 6). Code, client split và
     prediction được công bố. Dùng: A1, A5, A6, B5, D1 đến D4, E1, E2.
- 1.7 Roadmap: một câu cho mỗi section còn lại.

### 2 Related work (2.5 trang với Table 1, dưới khoảng 1,200 từ)

Đoạn dẫn: bốn hướng nghiên cứu bài này nối lại, và 2.5 đặt bài vào
giữa chúng. Mỗi subsection kết bằng một câu nói hướng đó còn thiếu gì
so với bài toán của bài.

- 2.1.1 Từ parser neural đến LLM. Encoder cho schema, constrained
  decoding, rồi prompting với LLM lớn; hai benchmark Spider và BIRD.
  Dùng: `li2023resdsql`, `pourreza2023dinsql`, `gao2024dailsql`,
  `yu2018spider`, `li2023bird`; RAT-SQL và PICARD (cần thêm).
- 2.1.2 Small language model đã fine-tune. Model vài tỷ tham số đạt mức
  dùng được khi fine-tune, và là thứ một tổ chức tự train và tự chạy.
  Câu kết: các method này giả định dữ liệu train ở một nơi. Dùng:
  `li2024codes`, `li2025omnisql`, `sheng2025slmsql`, `yi2025sktsql`.
- 2.2.1 Execution lúc inference. Execution-guided decoding, chọn hoặc
  rerank candidate theo kết quả chạy, tự sửa query lỗi. Dùng:
  `shi2022mbrexec`, `ni2023lever`, `tritto2026gradesql`,
  `pourreza2023dinsql`; execution-guided decoding của Wang et al. 2018
  (cần thêm).
- 2.2.2 Execution lúc training. Kết quả chạy làm reward hoặc làm bộ lọc
  dữ liệu. Câu kết: mọi method đều chạy query ở nơi giữ toàn bộ dữ
  liệu; preference optimization từ execution để ở 2.4. Dùng:
  `papicchio2025think2sql`, `yao2026arctic`, `pourreza2025reasoningsql`,
  `zhang2025exesql`.
- 2.3.1 Federated fine-tuning với LoRA. FedAvg và FedProx; dữ liệu
  non-IID; LoRA làm federated fine-tuning của language model khả thi;
  các framework và benchmark. Dùng: `mcmahan2017fedavg`,
  `li2020fedprox`, `hsu2019noniid`, `li2022niidbench`, `zhang2024fedit`,
  `sun2024ffalora`, `wang2024flora`, `ye2024openfedllm`,
  `kuang2024fsllm`, `ye2024fedllmbench`, `wu2026fedsurvey`.
- 2.3.2 Federated semantic parsing. Bài federated Text-to-SQL đã có
  train bằng SFT trên gold SQL và không execute gì; một bài khác làm
  federated parsing sang SPARQL. Dùng: `zhang2023fl4sp`, `xu2024kgrfl`.
- 2.4.1 Từ RLHF đến DPO. DPO bỏ reward model và học thẳng từ pair; các
  bản lặp lại việc ghép pair từ model hiện tại và thêm likelihood term.
  Dùng: `rafailov2023dpo`, `pang2024irpo`, `lanchantin2025bridging`,
  `yuan2023rft`; RLHF của Ouyang et al. 2022 (cần thêm).
- 2.4.2 Preference từ execution, ở một nơi. CodeLutra được mô tả ở đây,
  một lần: sample, label bằng execution, train với DPO cộng likelihood
  term trên dữ liệu ở một site. Dùng: `tao2024codelutra`,
  `zhai2025excot`, `liu2025cotdpo`, `zhang2025codedpo`,
  `prasad2025scpo`.
- 2.4.3 Federated preference optimization. FedDPO train trên preference
  dataset cố định với reference cố định; các bài sau dùng preference
  của người hoặc reward kiểm chứng được cho toán, y khoa, code. Không
  bài nào dùng execution của SQL ở client. Dùng: `ye2024openfedllm`,
  `wu2025fedbiscuit`, `zhu2026fedpdpo`, `jiang2026pfeddpo`,
  `nayak2026pubswap`, `guo2026fedgrpo`.
- 2.5.1 Positioning, với Table 1. Table 1 chỉ gồm method federated,
  theo thuộc tính: task, label từ execution, pair từ output của chính
  model, pair ghép lại mỗi round, loss. Câu chốt đặt bài: federated
  training cho Text-to-SQL, label từ execution ở client. Dùng:
  `checks/02_related_table1_rows.md`; limit 5 và 7.

### 3 Preliminaries (1.0 trang)

Đoạn dẫn: bài toán, rồi hai thứ method dùng lại là FedAvg với LoRA và
DPO. Chỉ gồm phần method thật sự dùng.

- 3.1.1 Setting. K client, D_k, database ở client, không gì rời client,
  gold SQL bắt buộc; model là pretrained model đóng băng cộng adapter;
  prompt x dùng chung cho training, sampling và evaluation.
- 3.1.2 Execution và label. exec(y, d) chỉ tính được ở client giữ d;
  định nghĩa correct và incorrect.
- 3.1.3 Objective. Mục tiêu bằng lời, rồi objective theo round
  F^t(theta) = sum_k p_k^t L_k^t(theta), T round trong đó T_w là
  warm-up. Ở warm-up round nó là objective cố định của FedAvg SFT
  (theta* = argmin sum_k p_k L_k, trỏ tới 3.2); ở preference round
  L_k^t và p_k^t phụ thuộc theta^{t-1} (trỏ tới 4.6, 4.7).
- 3.2.1 LoRA và một round FedAvg. Adapter là phần duy nhất được train
  và gửi; server gửi, client train local, server average có trọng số
  (Eq. average). Dùng: `hu2022lora`, `mcmahan2017fedavg`.
- 3.2.2 FedAvg SFT. Loss local là NLL trung bình theo token của gold
  SQL (Eq. SFT), trọng số n_k. Nhận xét dẫn vào method: database chỉ
  vào loss dưới dạng schema trong prompt; không query nào được chạy.
- 3.3.1 DPO. Một pair (y+, y-), reference model, loss DPO (Eq. DPO) và
  một câu nói loss làm gì. DPO cần pair và reference; Section 4 nói hai
  thứ này đến từ đâu. Dùng: `rafailov2023dpo`.

### 4 Method (3.5 trang, có Fig. 2 và Algorithm 1)

Đoạn dẫn: method thêm gì vào FedAvg SFT và thứ tự các subsection. Mỗi
bước viết theo thứ tự: client hoặc server làm gì, vì sao, ví dụ của
Fig. 1 đi qua bước đó, rồi phương trình.

- 4.1.1 Overview, với Fig. 2. Hai loại round khác nhau ở vai trò của
  gold SQL: ở warm-up round nó là target, ở preference round nó được
  execute để label sample. Bốn bước của preference round, khớp số bước
  trên Fig. 2. Giá trị mặc định: T = 4, T_w = 2, N = 10, M = 2.
- 4.2.1 Warm-up round. Là round FedAvg SFT của 3.2. Vì sao cần: một
  pair cần một sample correct; sample từ pretrained model thì 4,035
  trong 9,428 câu hỏi BIRD không có sample correct nào, sau 2 warm-up
  round còn 2,698. T_w = 0 vẫn chạy được, kết quả ở 6.3.
- 4.3.1 Sampling. Client sample N query cho mỗi câu hỏi từ global model
  của round, temperature 1, tối đa 256 token. Vì sao từ global model
  hiện tại: lỗi tìm được là lỗi model đang mắc. Ví dụ: 10 sample của
  câu hỏi trong Fig. 1.
- 4.4.1 Execution labeling. Client execute từng sample và gold SQL trên
  d, mở read-only, với time limit của benchmark; label theo phép so
  kết quả của metric; sample không chạy được, quá thời gian hoặc không
  chứa query là incorrect. Hai loại incorrect: execution error và
  incorrect result. Ví dụ: 8 correct, 1 incorrect result, 1 execution
  error.
- 4.4.2 Khi execution không label được. Database không có row (có ở
  Spider train): query khác nghĩa trả cùng kết quả, nên câu hỏi không
  cho pair. Các trường hợp còn lại ở Section S4.
- 4.5.1 Pair construction. Câu hỏi cho pair khi có ít nhất một sample
  correct và một incorrect; rút M correct và M incorrect, ghép theo thứ
  tự; |P_k^t| = M lần số câu hỏi đó. Vì sao M cố định cho mỗi câu hỏi:
  mọi câu hỏi có pair góp ngang nhau vào một epoch. 62.3% câu hỏi BIRD
  cho pair ở preference round đầu. Ví dụ: 2 pair, mỗi pair là SQL 1 đối
  với SQL 2 hoặc SQL 3. Dùng: limit 9.
- 4.5.2 Pair được ghép lại mỗi round. Câu hỏi chưa có pair được sample
  lại ở round sau; một federated round trùng với một lần làm mới pair,
  nên lỗi của global model mới được tìm ra mà không thêm
  communication.
- 4.6.1 Loss. Margin với reference là global model của round (Eq.
  margin); loss là DPO term cộng lambda lần NLL term trên sample
  correct (Eq. loss); beta = 0.1, lambda = 1. Cite ở objective:
  `rafailov2023dpo`, `pang2024irpo`, `tao2024codelutra`.
- 4.6.2 Vì sao hai term và vì sao reference này. DPO term là term duy
  nhất dùng sample incorrect, nhưng chỉ ràng buộc hiệu của hai
  log-ratio; NLL term giữ likelihood của sample correct. Reference là
  global model của round: mọi client đo thay đổi từ cùng một điểm và
  không phải giữ thêm model nào. Một câu đối chiếu với FedDPO
  (reference và preference dataset cố định, không có NLL term).
- 4.7.1 Aggregation. Client upload adapter và số pair; server average
  theo số pair (Eq. average với p_k^t), như FedAvg cân theo số example
  local.
- 4.7.2 Communication và chi phí. Sample, execution result, label và
  pair ở lại client; communication mỗi round bằng FedAvg SFT. Chi phí
  thêm là computation ở client: sinh và execute N n_k sample, rồi một
  epoch trên các pair; trỏ tới 6.4.
- 4.8.1 Algorithm 1 và hai đến ba câu đi qua các dòng của nó. Dùng:
  `sections/S3_algorithm.tex`, chuyển vào đây.

### 5 Experimental setup (1.8 trang)

Đoạn dẫn: các thí nghiệm trả lời bốn câu hỏi.

- 5.1.1 Bốn RQ thành list, mỗi RQ trỏ subsection trả lời nó.
- 5.2.1 Dataset. BIRD train và BIRD dev; Spider train và Spider test;
  Spider dev cùng Spider-Syn, Spider-Realistic, Spider-DK cho model
  train trên Spider; database của train và evaluation rời nhau. Dùng:
  `li2023bird`, `yu2018spider`, `gan2021spidersyn`,
  `deng2021realistic`, `gan2021spiderdk`.
- 5.2.2 Partition. Mỗi database nằm trọn ở một client. Hai setup
  chính: 5 client, non-IID theo độ khó (Dirichlet, alpha = 0.1). Cho
  RQ2: IID, và alpha = 0.5 với 5 và 10 client. Mọi client tham gia mọi
  round. Chi tiết ở Table S1. Dùng: `li2022niidbench`.
- 5.3.1 Baseline SFT. No training, local SFT, centralized SFT, FedAvg
  SFT, FedProx SFT, mỗi cái một câu nói nó trả lời điều gì. Mọi baseline
  dùng chung model, adapter, prompt, decoding và số round. Dùng:
  `mcmahan2017fedavg`, `li2020fedprox`, `ye2024openfedllm`.
- 5.3.2 FedDPO. Preference dataset và reference cố định, chỉ DPO loss.
  Client không có preference data, nên FedDPO nhận các pair đã label
  bằng execution của preference round đầu của method; nói rõ ở đây.
  Dùng: `ye2024openfedllm`; limit của A6.
- 5.4.1 Metric. EX; hai loại prediction incorrect; TS trên suite chính
  thức của Spider dev; kết quả báo bằng chênh lệch điểm, test của các
  so sánh chính ở Table S5. Dùng: `zhong2020testsuite`.
- 5.5.1 Model và training. Qwen2.5-Coder-1.5B-Instruct, thêm hai model
  cho RQ2; cấu hình LoRA; setting của SFT round và của preference
  round. CodeLutra được nêu tên một lần ở đây: các setting của
  preference round theo bài đó, với M = 2. Dùng: `hui2024qwen25coder`,
  `guo2024deepseekcoder`, `loshchilov2019adamw`, `tao2024codelutra`.
- 5.5.2 Evaluation và phần mềm. Greedy decoding, một training run với
  seed cố định, một GPU RTX A5000, phần mềm kèm version; danh sách đầy
  đủ ở Table S2 và S3. Dùng: `kwon2023vllm`.

### 6 Results (5.5 trang, Table 2 đến 6, Fig. 3, Fig. 4)

Đoạn dẫn: một câu cho mỗi RQ nói câu trả lời. Mỗi đoạn dưới đây mở
bằng câu trả lời bằng chữ; bảng mang số; chữ chỉ nêu những chênh lệch
đáng kể và ý nghĩa của chúng.

6.1 RQ1, effectiveness
- 6.1.1 Trả lời, với Table 2. Sau 4 round method cao hơn FedAvg SFT
  6.19 trên BIRD dev và 3.49 trên Spider test, cao hơn FedDPO và
  FedProx SFT, và cao hơn ở mọi mức độ khó. Một câu trỏ Table S5.
  Dùng: A1, A3, A6.
- 6.1.2 So với centralized và local SFT. Method cao hơn centralized
  SFT trên dữ liệu gộp của các client (5.47 và 3.17): label từ
  execution ở client thêm nhiều hơn việc gộp gold SQL. Không client
  nào tự train đạt FedAvg SFT. Dùng: A5, A7.
- 6.1.3 Theo round, với Fig. 3. FedAvg SFT không tăng sau round thứ
  ba; từ cùng điểm xuất phát, một preference round thêm nhiều hơn một
  SFT round nữa (BIRD +3.52 so với +0.98). Dùng: A2, A4; Table S4.
- 6.1.4 Lỗi nào được gỡ, với Fig. 4. Execution error giảm khoảng một
  nửa trên cả hai benchmark (BIRD 268 xuống 128); incorrect result
  không giảm; các lỗi được gỡ chia thành correct và incorrect result.
  Một câu: tỷ lệ sample correct tăng ở mọi client giữa hai preference
  round (Table S6). Dùng: C1, C2, C5, C6.

6.2 RQ2, partitions, models and evaluation sets
- 6.2.1 Partition, với nửa trên Table 3. Gain trên partition IID
  (+5.87) ngang với alpha = 0.1 (+6.19); alpha = 0.5 với 5 và 10 client
  (chờ số). Dùng: D3.
- 6.2.2 Model, với nửa dưới Table 3. Gain giữ ở một model nhỏ hơn
  (+2.10) và một model của họ khác (+5.40). Dùng: D1, D2.
- 6.2.3 Evaluation set và metric, với Table 4. Gain giữ trên Spider
  dev và ba biến thể của nó, dưới cả EX và TS. Dùng: D4.

6.3 RQ3, components
- 6.3.1 Cách đọc Table 5. Mỗi dòng bỏ hoặc thay một component, so ở
  cùng tổng số round. Control: FedAvg SFT train với setting của
  preference round vẫn thấp hơn method 5.67 (BIRD) và 3.12 (Spider),
  nên setting không giải thích gain. Dùng: B9.
- 6.3.2 Warm-up round. Không có warm-up, method thấp hơn 3.06 EX trên
  BIRD dev; trên Spider EX ngang nhau nhưng TS trên Spider dev thấp
  hơn 3.20 (Table 4). Dùng: B5.
- 6.3.3 Hai term của loss. Bỏ DPO term: thấp hơn 3.52 trên BIRD và
  execution error còn 228 so với 128. Bỏ NLL term: trên Spider
  preference round kéo EX xuống dưới điểm xuất phát. Dùng: B3, B4.
- 6.3.4 Làm mới pair và reference. Giữ pair và reference của
  preference round đầu: thấp hơn 2.61 trên BIRD, ngang trên Spider;
  preference round thứ hai thêm 2.54 trên BIRD. FedDPO là trường hợp
  cố định cả hai và không có NLL term. Dùng: B1, B2, A6.
- 6.3.5 Aggregation. Client khác nhau về phần execution label được
  (một client Spider có 1,648 trong 3,479 câu hỏi trên database không
  có row), nhưng đổi trọng số của average chỉ dịch EX tối đa 0.52;
  chạy preference round ở một site cao hơn bản federated 0.75 trên
  Spider test. Dùng: C7, B6, B7.

6.4 RQ4, cost
- 6.4.1 Communication, với Table 6. Cùng một adapter ở cả hai loại
  round, 73.9 MB mỗi client mỗi round, so với kích thước full model;
  ngoài adapter chỉ thêm một con số đếm. Dùng: E1.
- 6.4.2 Computation. GPU time của 4 round tăng 27% trên BIRD và 12%
  trên Spider; preference round thứ hai rẻ hơn round đầu vì ít pair
  hơn; thời gian labeling trên CPU báo riêng (327 phút trên BIRD, 6
  phút trên Spider). Dùng: E2.

### 7 Discussion (0.7 trang, không lặp số của Results)

- 7.1 Vì sao hai loại round bổ sung nhau. Warm-up round cho model đủ
  sample correct để ghép pair; preference round sửa thứ SFT không
  thấy. Thứ được sửa chủ yếu là query không chạy được trên schema của
  client; query chạy được mà sai nghĩa thì còn lại.
- 7.2 So với kết quả đã công bố trên cùng phép đo. Likelihood term cần
  thiết, khớp với báo cáo từ training ở một site; đưa preference
  training từ execution sang federated mất ít so với chạy ở một site.
  Cite, không nêu tên CodeLutra. Dùng: `pang2024irpo`,
  `tao2024codelutra`; B3, B7.
- 7.3 Phạm vi và future work, một đoạn. Cần gold SQL và database chạy
  được; label, như EX, so kết quả trên một database, nên một query sai
  nghĩa vẫn có thể được label correct; benchmark là SQLite với câu hỏi
  tiếng Anh; tối đa 10 client,
  tất cả tham gia mọi round (partial participation); privacy là data
  isolation (differential privacy cho adapter); aggregation theo khác
  biệt preference giữa các client. Dùng: `CLAIMS.md`, mục 5.

### 8 Conclusion (0.3 trang, một đoạn)

- 8.1 Bài cho thấy gì: database ở client là nguồn supervision mà
  federated SFT bỏ qua, và dùng nó qua execution label nâng model
  chung mà client không gửi thêm gì. Còn lại gì: hai hướng của 7.3.
  Không lặp abstract, tối đa một số.

## 5. Floats

Đánh số theo thứ tự nhắc lần đầu.

| Số | Nội dung | File |
|---|---|---|
| Fig. 1 | một câu hỏi, hai cách train | `fig_idea` |
| Table 1 | các method federated gần nhất, theo thuộc tính | viết cùng Section 2 |
| Fig. 2 | overview: warm-up round và preference round | `fig_method_overview` |
| Algorithm 1 | training procedure | `sections/S3_algorithm.tex`, chuyển vào 4.8 |
| Table 2 | các dòng chính, BIRD dev và Spider test | `tab_main` |
| Fig. 3 | EX theo round | `fig_rounds` |
| Fig. 4 | prediction incorrect theo loại | `fig_errors` |
| Table 3 | partition khác (BIRD dev); model khác (Spider test) | `tab_federated`, `tab_models` |
| Table 4 | EX và TS trên Spider dev, Syn, Realistic, DK | `tab_robust` |
| Table 5 | ablation, BIRD dev và Spider test | `tab_ablation` |
| Table 6 | cost mỗi round và tổng | `tab_cost`, chuyển về từ Supplementary |

Supplementary Materials (`supplement.tex`): S1 prompt (Fig. S1); S2
federated setup (Table S1); S3 setting và phần mềm (Table S2, S3); S4
execution labeling và time limit; S5 EX theo round (Table S4); S6 test
của các so sánh chính (Table S5); S7 label ở từng client (Table S6).

## 6. Open

1. Chờ owner duyệt dàn ý này. Các lựa chọn cần xem: 3 contributions
   như `CLAIMS.md`, mục 2 (outline của mentor có 4); Introduction
   không có đoạn riêng cho framework và kết quả, hai thứ này nằm trong
   contributions; objective viết theo round; bảng TS thuộc RQ2 và
   thành Table 4; C7 đặt ở 6.3.5; RQ3 gộp năm component thành bốn
   nhóm.
2. Số còn chờ: bảng "Số còn chờ" ở cuối mục này. Mỗi dòng ghi số đó
   đến từ line nào của queue và vào đoạn, bảng, claim nào của bài.
3. Citation. Cần thêm vào `references.bib`: RAT-SQL, PICARD (2.1.1),
   execution-guided decoding của Wang et al. 2018 (2.2.1), RLHF của
   Ouyang et al. 2022 (2.4.1). Đã có trong `references.bib` nhưng chưa
   có fact row cho câu nói về nó: `li2023resdsql`, `shi2022mbrexec`,
   `pourreza2025reasoningsql`, `zhang2025codedpo`, `prasad2025scpo`,
   `hsu2019noniid`, `zhang2024fedit`, `ye2024fedllmbench`,
   `wu2026fedsurvey`. Mỗi bài cần fact row trước khi vào Section 2;
   bài nào không đọc được thì bỏ khỏi đoạn. Hai bài CMC ở R12 của
   `paper/notes/REBUTTAL_NOTES.md` chưa kiểm.
4. Fig. 2 giữ warm-up round và ghi loss như Eq. loss; không dùng hình
   minh họa của mentor (`MENTOR_FEEDBACK_V1.md`). Số bước trên Fig. 2
   phải khớp bốn bước của 4.3 đến 4.6.
5. Trước khi nộp: thứ tự cite bảng lần đầu; không line number trong
   supplement; khối tác giả, DOI placeholder và footer của template;
   bốn statement đang ghi "To be completed" (để trống, owner); nơi đặt
   code công bố.

Số còn chờ. Danh sách máy ghi là `generated/missing.txt` (`make
numbers` viết lại mỗi lần chạy); ô chưa có số in `??` trong bảng của
bài. Khi một dòng về: `make numbers`, `make`, đọc lại đoạn dùng số đó,
sửa dòng claim trong `CLAIMS.md`, rồi xóa dòng khỏi bảng này.

| Số | Line trong queue | Dùng ở | Claim | Trạng thái |
|---|---|---|---|---|
| FedAvg SFT và method sau 4 round, alpha = 0.5, 5 client, BIRD dev | `bird_a05_sft`, `bird_a05_k2` | Table 3; đoạn 6.2.1 | D3 | đang chạy |
| Như trên với 10 client | `bird_a05k10_sft`, `bird_a05k10_k2` | Table 3; đoạn 6.2.1 | D3 | trong queue |
| No NLL term sau 4 round, BIRD dev | `bird_nonll` | Table 5; đoạn 6.3.3 | B3 | trong queue |
| No NLL term sau 4 round, Spider test | `nonll/round_2` | Table 5; đoạn 6.3.3 | B3 | trong queue |
| No preference term sau 4 round, Spider test | `rft/round_2` | Table 5; đoạn 6.3.3 | B4 | trong queue |
| FedAvg SFT và method sau 4 round với training seed 1 và 2, BIRD dev | `bird_sft_s1`, `bird_k2_s1`, `bird_sft_s2`, `bird_k2_s2` | một câu ở đoạn 6.1.1 (gain của từng seed), một bảng mới ở Supplementary, câu về seed ở đoạn 5.5.2. Chưa có bảng trong `tools/paper_numbers.py`, nên chưa hiện trong `missing.txt` | A1; limit 2 | trong queue |
| Kích thước adapter so với full model | không cần chạy: tính từ số tham số | đoạn 6.4.1; Table 6 | E1 | chưa tính |

Khi ba ô của Table 5 về, xét lại bảng: block 3 round có còn cần không,
và dòng chỉ có trên Spider (preference rounds at one site) có nên thành
một câu ở đoạn 6.3.5.
