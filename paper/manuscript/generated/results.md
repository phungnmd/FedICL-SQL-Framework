# Kết quả của bài FedExec-SQL

Sinh bởi `tools/results_book.py` khi chạy `make numbers`, từ các evaluation và audit đã commit trong `fedicl-sql/`. Không sửa tay. Số giống hệt số của bài (cùng hàm nạp dữ liệu).

Phạm vi: những gì bài dùng, ở main text hoặc Supplementary: row mà bảng, hình và văn đọc (kể cả row còn chờ), so sánh bài nêu, số đếm và chi phí của các `\fact`, setting. Pilot không vào bài nằm ở `paper/notes/LAB_LOG.md` và `overview.html`.

Mặc định, trừ khi bảng ghi khác: model Qwen2.5-Coder-1.5B-Instruct, training seed 0, partition Dirichlet alpha 0.1 với 5 client, greedy decoding. Round là tổng số round (warm-up cộng preference); centralized và local SFT tính theo epoch. BIRD là BIRD dev (1,534 câu hỏi), Spider là Spider test (2,147).

Cột: EX và các mức độ khó (%); TS là test-suite accuracy (suite chính thức trên Spider dev, Spider-Syn, Spider-Realistic; suite sinh riêng, chỉ để trong notes, trên BIRD dev và Spider test); Err là execution error (gồm output bị cắt); Wrong là incorrect result; Δ là chênh lệch EX theo điểm; Chỉ b, Chỉ a là số câu chỉ một trong hai dòng đúng; p là exact McNemar hai phía, chưa hiệu chỉnh Holm (bài chỉ in p ở bảng test của Supplementary). `--` là row bài cần nhưng chưa commit.

Mục lục: 0 Tóm tắt; 1 Các line; 2 Setup; 3 Kết quả chính; 4 Theo round; 5 Component; 6 Partition; 7 Model; 8 Spider dev và biến thể; 9 Training seed; 10 Label và pair theo client; 11 Số đếm và chi phí; 12 Mọi row bài dùng; 13 Mọi so sánh bài dùng; 14 Execution filter lúc inference.

## 0. Tóm tắt

### Method

- Warm-up round (2): FedAvg SFT, mỗi client train NLL trên gold SQL, server average adapter theo số câu hỏi.
- Preference round (2): mỗi client sample 10 query cho mỗi câu hỏi từ global model của round (temperature 1), execute sample và gold SQL trên database của mình. Sample cùng kết quả với gold SQL là correct; còn lại là incorrect (execution error hoặc incorrect result).
- Câu hỏi có cả sample correct và incorrect cho 2 pair. Loss local: DPO term (beta 0.1, reference là global model của round) cộng NLL term trên sample correct (lambda 1).
- Server average adapter theo số pair. Client chỉ upload adapter và số pair, như FedAvg SFT; sample, label và pair ở lại client.
- Setup mặc định: Qwen2.5-Coder-1.5B-Instruct, LoRA rank 16, 5 client non-IID (alpha 0.1), 4 round. So sánh luôn ở cùng tổng số round.

### Phát hiện chính

Mỗi dòng: kết quả, claim id trong `CLAIMS.md` (nơi ghi giới hạn của claim), mục có số chi tiết. Δ tính theo điểm EX.

- Method cao hơn FedAvg SFT sau cùng 4 round: BIRD dev 48.76 so với 42.57 (+6.19), Spider test 78.20 so với 74.71 (+3.49) (A1; mục 3).
- Method cũng cao hơn centralized SFT trên dữ liệu gộp (+5.47 BIRD, +3.17 Spider), FedDPO (+3.26, +4.89) và FedProx SFT trên BIRD (+6.00). Không client nào tự train (local SFT) đạt FedAvg SFT: cao nhất 39.50 so với 42.57 (A5, A6, A7; mục 3).
- Gain theo mức độ khó: BIRD dev ở mọi mức (Simple +4.65, Moderate +9.70, Challenging +4.82; lớn nhất ở Moderate); Spider test ở mọi mức (Easy +1.27, Medium +3.73, Hard +4.32, Extra +4.76; lớn nhất ở Extra) (A3; mục 3).
- Thêm round SFT không bắt kịp. BIRD dev: FedAvg SFT cao nhất 43.68 ở round 3 và không tăng ở các round sau (tới round 5); một preference round từ FedAvg SFT round 2 thêm +3.52, một SFT round nữa thêm +0.98. Spider test: FedAvg SFT cao nhất 74.71 ở round 3 và không tăng ở các round sau (tới round 5); một preference round từ FedAvg SFT round 2 thêm +3.36, một SFT round nữa thêm +0.61 (A2, A4; mục 4).
- Execution error sau 4 round, FedAvg SFT so với method: BIRD 268 so với 128, Spider 173 so với 84. Incorrect result: BIRD 613 so với 658, Spider 370 so với 384. Trong các execution error của FedAvg SFT trên BIRD, method trả correct 75, incorrect result 107, còn lỗi 86 (C1, C2, C5; mục 3, mục 11 `moved`).
- Label ở client tốt lên giữa hai preference round, ở mọi client: tỷ lệ sample correct tăng 18.0 đến 22.9 điểm (BIRD), 10.5 đến 13.8 (Spider); tỷ lệ execution error giảm 23.5 đến 29.4 và 7.5 đến 12.3 (C6; mục 10).
- Training setting của preference round không giải thích gain: so với FedAvg SFT train với setting đó, method vẫn +5.67 (BIRD) và +3.12 (Spider) sau 4 round (B9; mục 5).
- Warm-up round: sample từ pretrained model để 4,035 câu hỏi BIRD không có sample correct nào (không ghép được pair), sau 2 warm-up round còn 2,698. Bỏ warm-up round: BIRD dev -3.06; Spider test EX 78.02 so với 78.20, TS trên Spider dev -3.20 (B5; mục 5, mục 8).
- Hai term của loss. Bỏ preference term (chỉ NLL trên sample correct): BIRD -3.52, execution error 228 so với 128. Bỏ NLL term, sau một preference round: Spider 73.59 so với 77.46, dưới điểm xuất phát FedAvg SFT round 2 (74.10); BIRD -1.24. Bản không NLL term sau 4 round: BIRD 48.11, Spider 76.85 (B3, B4; mục 5).
- Làm mới pair và reference mỗi round: giữ pair và reference của preference round đầu thì BIRD -2.61, Spider -0.18. Preference round thứ hai thêm +2.54 (BIRD) và +0.74 (Spider) (B1, B2; mục 4, mục 5).
- Aggregation: đổi trọng số average sang theo số câu hỏi hoặc bằng nhau dịch EX tối đa 0.20 (BIRD) và 0.52 (Spider). Preference round ở một site (không aggregation): Spider 78.95 so với 78.20 federated, BIRD 48.11 so với 48.76 (B6, B7, C7; mục 5, mục 10).
- Gain so với FedAvg SFT trên partition khác của BIRD: IID +5.87, alpha 0.5, 5 client +4.57, alpha 0.5, 10 client +5.28 (D3; mục 6).
- Gain trên model khác (Spider test): Qwen2.5-Coder-0.5B +2.10, DeepSeek-Coder-1.3B +5.40 (D1, D2; mục 7).
- Gain trên Spider dev và ba biến thể: EX +2.51 đến +3.92 trên cả bốn set, TS +2.42 đến +3.67 trên ba set có suite (D4; mục 8).
- Chi phí: communication không đổi, cùng một adapter 73.9 MB mỗi client mỗi round ở cả hai loại round. GPU time của 4 round: 879 so với 692 phút trên BIRD (+27%), 555 so với 496 trên Spider (+12%); thời gian label trên CPU báo riêng (E1, E2; mục 11 `cost`).

### Còn chờ

- `local1` sau 3 round: Spider test
- `local2` sau 3 round: Spider test
- `local3` sau 3 round: Spider test
- `local4` sau 3 round: Spider test
- `local5` sau 3 round: Spider test
- `fedprox` sau 4 round: Spider test
- `centralk2` sau 4 round: BIRD dev, Spider test
- `fedavg_a05k10part5` sau 4 round: BIRD dev
- `k2_a05k10part5` sau 4 round: BIRD dev
- `fedavg_a05k20` sau 4 round: BIRD dev
- `k2_a05k20` sau 4 round: BIRD dev
- `localk21` sau 4 round: BIRD dev
- `localk22` sau 4 round: BIRD dev
- `localk23` sau 4 round: BIRD dev
- `localk24` sau 4 round: BIRD dev
- `localk25` sau 4 round: BIRD dev

Khi một row về: `make numbers` (file này và tab Kết quả tự cập nhật), rồi đọc lại claim của nó trong `CLAIMS.md`.

## 1. Các line

| Line | Nhóm | Là gì | Bài dùng trên |
| --- | --- | --- | --- |
| `base` | Baseline | Pretrained model, không train | BIRD dev; Spider test |
| `local1` | Baseline | Local SFT ở client 1, không federated (epoch) | BIRD dev; Spider test |
| `local2` | Baseline | Local SFT ở client 2, không federated (epoch) | BIRD dev; Spider test |
| `local3` | Baseline | Local SFT ở client 3, không federated (epoch) | BIRD dev; Spider test |
| `local4` | Baseline | Local SFT ở client 4, không federated (epoch) | BIRD dev; Spider test |
| `local5` | Baseline | Local SFT ở client 5, không federated (epoch) | BIRD dev; Spider test |
| `central` | Baseline | Centralized SFT trên dữ liệu gộp của các client (epoch) | BIRD dev; Spider test |
| `fedavg` | Baseline | FedAvg SFT | BIRD dev; Spider dev; Spider test; Spider test (DeepSeek-Coder-1.3B); Spider test (Qwen2.5-Coder-0.5B); Spider-Realistic; Spider-Syn |
| `fedprox` | Baseline | FedProx SFT, mu 0.01 | BIRD dev; Spider test |
| `feddpo` | Baseline | FedDPO: DPO term, không NLL term, pair và reference của preference round đầu giữ cố định. Round 3 của nó cũng là method không có NLL term sau một preference round | BIRD dev; Spider test |
| `k2` | Method | FedExec-SQL: 2 warm-up round (FedAvg SFT), rồi preference round | BIRD dev; Spider dev; Spider test; Spider test (DeepSeek-Coder-1.3B); Spider test (Qwen2.5-Coder-0.5B); Spider-Realistic; Spider-Syn |
| `k0` | Component | Method không warm-up round: mọi round là preference round, từ pretrained model | BIRD dev; Spider dev; Spider test; Spider-Realistic; Spider-Syn |
| `k3` | Component | Method với 3 warm-up round | Spider test |
| `fixed` | Component | Method với pair và reference của preference round đầu giữ cố định | BIRD dev; Spider test |
| `nonll` | Component | Method không có NLL term, pair và reference làm mới mỗi round | BIRD dev; Spider test |
| `rft` | Component | Method không có preference term: chỉ NLL trên sample correct | BIRD dev; Spider test |
| `fedavgp` | Component | FedAvg SFT round 3, 4 với training setting của preference round (control) | BIRD dev; Spider test |
| `pooled` | Component | Preference round của method ở một site (5 client gộp, không aggregation) | BIRD dev; Spider test |
| `reaggq` | Component | Adapter của preference round đầu average lại theo số câu hỏi | BIRD dev; Spider test |
| `reagge` | Component | Adapter của preference round đầu average lại với trọng số bằng nhau | BIRD dev; Spider test |
| `fedavg_iid` | Partition | FedAvg SFT, partition IID theo database | BIRD dev |
| `k2_iid` | Partition | Method, partition IID | BIRD dev |
| `fedavg_a05` | Partition | FedAvg SFT, alpha 0.5, 5 client | BIRD dev |
| `k2_a05` | Partition | Method, alpha 0.5, 5 client | BIRD dev |
| `fedavg_a05k10` | Partition | FedAvg SFT, alpha 0.5, 10 client | BIRD dev |
| `k2_a05k10` | Partition | Method, alpha 0.5, 10 client | BIRD dev |
| `centralk2` | Khác |  | BIRD dev; Spider test |
| `fedavg_a05k10part5` | Khác |  | BIRD dev |
| `fedavg_a05k20` | Khác |  | BIRD dev |
| `k0gold` | Khác |  | BIRD dev |
| `k2_a05k10part5` | Khác |  | BIRD dev |
| `k2_a05k20` | Khác |  | BIRD dev |
| `localk21` | Khác |  | BIRD dev |
| `localk22` | Khác |  | BIRD dev |
| `localk23` | Khác |  | BIRD dev |
| `localk24` | Khác |  | BIRD dev |
| `localk25` | Khác |  | BIRD dev |

## 2. Setup

### 2.1 Client split

| Split | alpha | clients | databases | db_max | db_min | hard_max | hard_min | min_dbs | q_max | q_min | questions | seed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bird.a0.1.k5 | 0.1 | 5 | 69 | 18 | 5 | 58 | 25 | 5 | 3059 | 683 | 9428 | 42 |
| bird.a0.5.k10 | 0.5 | 10 | 69 | 10 | 3 | 53 | 26 | 3 | 1541 | 255 | 9428 | 42 |
| bird.a0.5.k20 | 0.5 | 20 | 69 | 5 | 2 | 58 | 26 | 2 | 940 | 180 | 9428 | 42 |
| bird.a0.5.k5 | 0.5 | 5 | 69 | 19 | 9 | 55 | 34 | 5 | 2830 | 1273 | 9428 | 42 |
| bird.iid.k5 |  | 5 | 69 | 14 | 13 | 43 | 40 |  | 2712 | 1432 | 9428 | 42 |
| spider.a0.1.k5 | 0.1 | 5 | 146 | 42 | 12 | 60 | 20 | 5 | 3479 | 734 | 8659 | 42 |

### 2.2 Setting

| Nhóm | Setting | Giá trị | Nguồn |
| --- | --- | --- | --- |
| Model and adapter | Model | Qwen2.5-Coder-1.5B-Instruct | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Parameters of the model | 1.5 billion | the name of the model |
| Model and adapter | Other models | Qwen2.5-Coder-0.5B-Instruct, DeepSeek-Coder-1.3B-Instruct | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Parameters of the smallest model | 0.5 billion | the names of the models |
| Model and adapter | Adapter | LoRA, rank 16, lora_alpha 32 | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Adapted matrices | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Adapter size | 73.9 MB | preference round records (setup.json, arm.json, round.json) |
| Model and adapter | Limit on a training sequence | 7168 tokens; no sequence is truncated | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Limit for DeepSeek-Coder-1.3B | 8704 tokens | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Rank | 16 | FedAvg SFT round records (config.json, train_config) |
| Model and adapter | Alpha | 32 | FedAvg SFT round records (config.json, train_config) |
| Federation | Clients in a round | all clients of the setup | FedAvg SFT round records (config.json, train_config) |
| Federation | Optimizer and schedule | new at every client in every round | fedls_sql/training/lora_trainer.py; fedls_sql/training/dpo.py |
| Federation | Rounds | 4: 2 warm-up rounds, then 2 preference rounds | queue and round records |
| Federation | Total rounds | 4 | round records |
| Federation | Warm-up rounds | 2 | round records |
| Federation | Preference rounds | 2 | round records |
| Federation | Training seed | 0 | FedAvg SFT round records (config.json, train_config) |
| Federation | The training seed sets | the initialization of the adapter, the order of the training examples, the sampling and the pairing of the preference rounds | fedls_sql/training/lora_trainer.py; fedls_sql/preference/sampling.py; fedls_sql/federated/pref_rounds.py |
| Federation | Seed of the client splits | 42 | split files (meta.json) |
| Federation | Fewest databases of a client | 5 (3 with ten clients, 2 with twenty); the partition is drawn again until every client holds as many | split files (meta.json) |
| Federation | Tiers of databases by difficulty | 4 | fedls_sql/data/hardness.py |
| Federation | Clients in a round, partial participation | 5 | queues/active.toml |
| Federation | SFT epochs before preference rounds, one site or one client | 2 | queues/active.toml |
| Federation | Hardness of training questions | Spider train: the evaluation script of Spider; BIRD train: its criteria on the query parsed by sqlglot | processed_data/protocol_v2/*/db_tiers.json; fedls_sql/data/hardness.py |
| Model and adapter | Example rows per table, Spider prompt | 3 | fedls_sql/data/spider.py |
| FedAvg SFT round | Local epochs | 1 | FedAvg SFT round records (config.json, train_config) |
| FedAvg SFT round | Learning rate | 0.0002 | FedAvg SFT round records (config.json, train_config) |
| FedAvg SFT round | Examples per update | 16 | FedAvg SFT round records (config.json, train_config) |
| FedAvg SFT round | Optimizer | AdamW, weight decay 0.01, cosine schedule | fedls_sql/training/lora_trainer.py |
| FedAvg SFT round | Weight decay | 0.01 | fedls_sql/training/checkpointing.py |
| FedAvg SFT round | Learning-rate warm-up | 0.03 of the updates | FedAvg SFT round records (config.json, train_config) |
| FedAvg SFT round | LoRA dropout | 0.05 | FedAvg SFT round records (config.json, train_config) |
| FedAvg SFT round | Averaging weights | number of questions | FedAvg SFT round records (aggregation) |
| FedAvg SFT round | Epochs of centralized and local SFT | 3 | centralized and local SFT records |
| Preference round | Samples per question | 10 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Sampling | temperature 1, top-p 1, no top-k | preference round records (setup.json, arm.json, round.json); fedls_sql/models/vllm_student.py |
| Preference round | Temperature | 1 | preference round records (setup.json, arm.json, round.json) |
| Preference round | New tokens per sample | 256 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Pairs per question | 2 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Pairing | 2 correct samples and 2 incorrect samples of the question, each set drawn uniformly, without replacement when the question has at least 2 samples of that label and with replacement otherwise; the two sets are drawn independently and paired in the order drawn | preference round records (setup.json, arm.json, round.json); fedls_sql/preference/pairs.py |
| Preference round | Sample without query text | labeled incorrect | fedls_sql/preference/sampling.py |
| Preference round | Sample truncated at the token limit | not executed, not labeled | fedls_sql/preference/sampling.py |
| Preference round | Questions on a database without rows | give no pair | preference round records (setup.json, arm.json, round.json) |
| Preference round | beta of the preference term | 0.1 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Weight lambda of the NLL term | 1 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Local epochs | 1 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Learning rate | 5e-05 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Pairs per update | 16 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Optimizer | AdamW, weight decay 0.0001, cosine schedule | preference round records (setup.json, arm.json, round.json) |
| Preference round | Weight decay | 0.0001 | preference round records (setup.json, arm.json, round.json) |
| Preference round | Learning-rate warm-up | 0.1 of the updates | preference round records (setup.json, arm.json, round.json) |
| Preference round | LoRA dropout | 0 | fedls_sql/federated/pref_rounds.py |
| Preference round | Averaging weights | number of pairs | preference round records (setup.json, arm.json, round.json) |
| Preference round | Time limit of the execution labels | the time limit of evaluation on the benchmark | fedls_sql/eval/metrics.py |
| Preference round | Threads of the execution labels | 16 | queues/active.toml |
| FedProx SFT round | Proximal coefficient mu | 0.01 | queues/active.toml; FedProx SFT round records |
| Evaluation | Decoding | greedy, one output | fedls_sql/models/vllm_student.py |
| Evaluation | New tokens | 256 | fedls_sql/eval/loop.py |
| Evaluation | Repetition penalty | none | evaluation records (config.json, metrics.json) |
| Evaluation | Result comparison on BIRD | rows as a set, as in the evaluation script of BIRD | fedls_sql/eval/sql_exec.py |
| Evaluation | Result comparison on Spider | that of the test-suite evaluation script: rows as a multiset, columns in any order, row order when the gold SQL query has ORDER BY; the predicted query is executed unchanged, with no value taken from the gold SQL query | fedls_sql/eval/sql_exec.py; fedls_sql/eval/_vendor/spider/exec_eval.py |
| Evaluation | Time limit on BIRD | 30 s for a query and the gold SQL query together | evaluation records (config.json, metrics.json); fedls_sql/eval/sql_exec.py |
| Evaluation | Time limit on Spider | 60 s for each query | evaluation records (config.json, metrics.json); fedls_sql/eval/sql_exec.py |
| Evaluation | Time limit on BIRD, seconds | 30 s | evaluation records (config.json, metrics.json); fedls_sql/eval/sql_exec.py |
| Evaluation | Time limit on Spider, seconds | 60 s | evaluation records (config.json, metrics.json); fedls_sql/eval/sql_exec.py |
| Software and hardware | Python | 3.11.15 (Python Software Foundation) | evaluation records (config.json, metrics.json) |
| Software and hardware | PyTorch | 2.11.0 (PyTorch Foundation), CUDA 12.8 (NVIDIA) | evaluation records (config.json, metrics.json) |
| Software and hardware | Transformers | 5.10.2 (Hugging Face) | uv.lock |
| Software and hardware | PEFT | 0.19.1 (Hugging Face) | uv.lock |
| Software and hardware | SQL parser | sqlglot 30.9.0 (sqlglot project) | uv.lock |
| Software and hardware | Generation engine (sampling and evaluation) | vLLM 0.33.0 (vLLM project) | evaluation records (config.json, metrics.json); preference round records (command) |
| Software and hardware | GPU | NVIDIA RTX A5000, 24 GB | evaluation records (config.json, metrics.json) |

## 3. Kết quả chính sau 4 round

Δ, Chỉ b, Chỉ a và p so với FedAvg SFT sau 4 round.

### BIRD dev

| Row | EX | Simple | Moderate | Challenging | TS | Err | Wrong | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No training | 29.47 | 35.89 | 20.47 | 17.24 | 24.45 | 646 | 436 | -13.10 | 78 | 279 | 1.2e-27 |
| Local SFT, client 1 | 34.81 | 42.49 | 23.49 | 22.07 | -- | 349 | 651 | -7.76 | 87 | 206 | 2.7e-12 |
| Local SFT, client 2 | 37.68 | 45.19 | 27.16 | 23.45 | -- | 399 | 557 | -4.89 | 82 | 157 | 1.4e-6 |
| Local SFT, client 3 | 38.98 | 46.16 | 29.96 | 22.07 | -- | 342 | 594 | -3.59 | 78 | 133 | 1.9e-4 |
| Local SFT, client 4 | 34.16 | 41.62 | 22.63 | 23.45 | -- | 490 | 520 | -8.41 | 83 | 212 | 3.6e-14 |
| Local SFT, client 5 | 39.50 | 46.92 | 29.53 | 24.14 | -- | 328 | 600 | -3.07 | 78 | 125 | 0.0012 |
| Centralized SFT | 43.29 | 52.11 | 32.33 | 22.07 | -- | 209 | 661 | +0.72 | 110 | 99 | 0.49 |
| FedAvg SFT | 42.57 | 51.35 | 29.96 | 26.90 | 36.70 | 268 | 613 |  |  |  |  |
| FedProx SFT | 42.76 | 51.46 | 29.53 | 29.66 | -- | 260 | 618 | +0.19 | 61 | 58 | 0.85 |
| FedDPO | 45.50 | 52.54 | 35.99 | 31.03 | 37.61 | 139 | 697 | +2.93 | 157 | 112 | 0.0072 |
| FedExec-SQL | 48.76 | 56.00 | 39.66 | 31.72 | 41.59 | 128 | 658 | +6.19 | 153 | 58 | 4.6e-11 |

### Spider test

| Row | EX | Easy | Medium | Hard | Extra | TS | Err | Wrong | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No training | 68.05 | 87.45 | 71.41 | 59.18 | 45.94 | 59.71 | 287 | 399 | -6.66 | 92 | 235 | 1.4e-15 |
| Local SFT, client 1 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Local SFT, client 2 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Local SFT, client 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Local SFT, client 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Local SFT, client 5 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Centralized SFT | 75.03 | 91.06 | 78.30 | 67.17 | 56.30 | 69.07 | 159 | 377 | +0.32 | 113 | 106 | 0.69 |
| FedAvg SFT | 74.71 | 90.64 | 78.18 | 66.74 | 55.74 | 68.05 | 173 | 370 |  |  |  |  |
| FedProx SFT | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| FedDPO | 73.31 | 88.72 | 75.61 | 66.31 | 56.58 | 64.51 | 163 | 410 | -1.40 | 146 | 176 | 0.11 |
| FedExec-SQL | 78.20 | 91.91 | 81.91 | 71.06 | 60.50 | 70.10 | 84 | 384 | +3.49 | 150 | 75 | 6.4e-7 |

## 4. Theo round

EX theo round của các row bài dùng, cho từng evaluation set, model và training seed.

### BIRD dev

| Line | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `base` | 29.47 |  |  |  |  |  |
| `local1` |  |  |  | 34.81 |  |  |
| `local2` |  |  |  | 37.68 |  |  |
| `local3` |  |  |  | 38.98 |  |  |
| `local4` |  |  |  | 34.16 |  |  |
| `local5` |  |  |  | 39.50 |  |  |
| `central` |  |  |  | 43.29 |  |  |
| `fedavg` |  | 38.85 | 42.70 | 43.68 | 42.57 | 42.96 |
| `fedprox` |  |  |  |  | 42.76 |  |
| `feddpo` |  |  |  | 44.98 | 45.50 |  |
| `k2` |  |  |  | 46.22 | 48.76 |  |
| `k0` |  | 41.85 |  | 45.31 | 45.70 |  |
| `fixed` |  |  |  |  | 46.15 |  |
| `nonll` |  |  |  |  | 48.11 |  |
| `rft` |  |  |  | 44.39 | 45.24 |  |
| `fedavgp` |  |  |  | 43.16 | 43.09 |  |
| `pooled` |  |  |  |  | 48.11 |  |
| `reaggq` |  |  |  | 46.22 |  |  |
| `reagge` |  |  |  | 46.02 |  |  |
| `fedavg_iid` |  |  |  |  | 42.50 |  |
| `k2_iid` |  |  |  |  | 48.37 |  |
| `fedavg_a05` |  |  |  |  | 44.65 |  |
| `k2_a05` |  |  |  |  | 49.22 |  |
| `fedavg_a05k10` |  |  |  |  | 41.46 |  |
| `k2_a05k10` |  |  |  |  | 46.74 |  |
| `centralk2` |  |  |  |  | -- |  |
| `fedavg_a05k10part5` |  |  |  |  | -- |  |
| `fedavg_a05k20` |  |  |  |  | -- |  |
| `k0gold` |  | 39.24 |  |  |  |  |
| `k2_a05k10part5` |  |  |  |  | -- |  |
| `k2_a05k20` |  |  |  |  | -- |  |
| `localk21` |  |  |  |  | -- |  |
| `localk22` |  |  |  |  | -- |  |
| `localk23` |  |  |  |  | -- |  |
| `localk24` |  |  |  |  | -- |  |
| `localk25` |  |  |  |  | -- |  |

### BIRD dev, seed 1

| Line | 4 |
| --- | ---: |
| `fedavg` | 44.65 |
| `k2` | 48.83 |

### BIRD dev, seed 2

| Line | 4 |
| --- | ---: |
| `fedavg` | 43.68 |
| `k2` | 48.37 |

### Spider test

| Line | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `base` | 68.05 |  |  |  |  |  |
| `local1` |  |  |  | -- |  |  |
| `local2` |  |  |  | -- |  |  |
| `local3` |  |  |  | -- |  |  |
| `local4` |  |  |  | -- |  |  |
| `local5` |  |  |  | -- |  |  |
| `central` |  |  |  | 75.03 |  |  |
| `fedavg` |  | 72.43 | 74.10 | 74.71 | 74.71 | 73.92 |
| `fedprox` |  |  |  |  | -- |  |
| `feddpo` |  |  |  | 73.59 | 73.31 |  |
| `k2` |  |  |  | 77.46 | 78.20 |  |
| `k0` |  |  |  | 77.69 | 78.02 |  |
| `k3` |  |  |  |  | 77.97 |  |
| `fixed` |  |  |  |  | 78.02 |  |
| `nonll` |  |  |  |  | 76.85 |  |
| `rft` |  |  |  | 75.87 | 76.94 |  |
| `fedavgp` |  |  |  | 75.45 | 75.08 |  |
| `pooled` |  |  |  |  | 78.95 |  |
| `reaggq` |  |  |  | 77.78 |  |  |
| `reagge` |  |  |  | 76.94 |  |  |
| `centralk2` |  |  |  |  | -- |  |

### Spider dev

| Line | 4 |
| --- | ---: |
| `fedavg` | 75.15 |
| `k2` | 77.66 |
| `k0` | 77.27 |

### Spider-Syn

| Line | 4 |
| --- | ---: |
| `fedavg` | 59.09 |
| `k2` | 62.96 |
| `k0` | 62.09 |

### Spider-Realistic

| Line | 4 |
| --- | ---: |
| `fedavg` | 67.72 |
| `k2` | 70.47 |
| `k0` | 71.26 |

### Spider test, DeepSeek-Coder-1.3B

| Line | 4 |
| --- | ---: |
| `fedavg` | 70.80 |
| `k2` | 76.20 |

### Spider test, Qwen2.5-Coder-0.5B

| Line | 4 |
| --- | ---: |
| `fedavg` | 64.09 |
| `k2` | 66.19 |

## 5. Component (ablation)

Mỗi dòng bỏ hoặc thay một phần của method, so ở cùng tổng số round. Δ, Chỉ b, Chỉ a, p: dòng đó so với method (Δ âm là thấp hơn method).

### BIRD dev, sau 4 round

| Line | EX | TS | Err | Wrong | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `k2` (method) | 48.76 | 41.59 | 128 | 658 |  |  |  |  |
| `fedavg` | 42.57 | 36.70 | 268 | 613 | -6.19 | 58 | 153 | 4.6e-11 |
| `fedavgp` | 43.09 | 36.83 | 228 | 645 | -5.67 | 62 | 149 | 1.9e-9 |
| `feddpo` | 45.50 | 37.61 | 139 | 697 | -3.26 | 59 | 109 | 1.4e-4 |
| `fixed` | 46.15 | 39.05 | 91 | 735 | -2.61 | 45 | 85 | 5.7e-4 |
| `nonll` | 48.11 | -- | 141 | 655 | -0.65 | 55 | 65 | 0.41 |
| `rft` | 45.24 | 38.20 | 228 | 612 | -3.52 | 60 | 114 | 5.2e-5 |
| `pooled` | 48.11 | -- | 196 | 600 | -0.65 | 101 | 111 | 0.54 |
| `k0` | 45.70 | 37.87 | 160 | 673 | -3.06 | 89 | 136 | 0.0021 |

### BIRD dev, sau 3 round

| Line | EX | TS | Err | Wrong | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `k2` (method) | 46.22 | 39.05 | 102 | 723 |  |  |  |  |
| `fedavg` | 43.68 | 37.22 | 276 | 588 | -2.54 | 86 | 125 | 0.0087 |
| `fedavgp` | 43.16 | 36.96 | 252 | 620 | -3.06 | 81 | 128 | 0.0014 |
| `feddpo` | 44.98 | 38.92 | 133 | 711 | -1.24 | 75 | 94 | 0.17 |
| `rft` | 44.39 | 37.35 | 248 | 605 | -1.83 | 87 | 115 | 0.057 |
| `k0` | 45.31 | 36.83 | 157 | 682 | -0.91 | 122 | 136 | 0.42 |
| `reaggq` | 46.22 | 39.31 | 105 | 720 | +0.00 | 10 | 10 | 1.00 |
| `reagge` | 46.02 | 38.92 | 112 | 716 | -0.20 | 27 | 30 | 0.79 |

### Spider test, sau 4 round

| Line | EX | TS | Err | Wrong | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `k2` (method) | 78.20 | 70.10 | 84 | 384 |  |  |  |  |
| `fedavg` | 74.71 | 68.05 | 173 | 370 | -3.49 | 75 | 150 | 6.4e-7 |
| `fedavgp` | 75.08 | -- | 175 | 360 | -3.12 | 74 | 141 | 5.7e-6 |
| `feddpo` | 73.31 | 64.51 | 163 | 410 | -4.89 | 61 | 166 | 2.1e-12 |
| `fixed` | 78.02 | 69.12 | 97 | 375 | -0.18 | 54 | 58 | 0.78 |
| `nonll` | 76.85 | -- | 116 | 381 | -1.35 | 51 | 80 | 0.014 |
| `rft` | 76.94 | -- | 126 | 369 | -1.26 | 67 | 94 | 0.04 |
| `pooled` | 78.95 | 70.47 | 79 | 373 | +0.75 | 97 | 81 | 0.26 |
| `k0` | 78.02 | 68.56 | 69 | 403 | -0.18 | 116 | 120 | 0.85 |
| `k3` | 77.97 | 70.33 | 112 | 361 | -0.23 | 68 | 73 | 0.74 |

### Spider test, sau 3 round

| Line | EX | TS | Err | Wrong | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `k2` (method) | 77.46 | 69.26 | 99 | 385 |  |  |  |  |
| `fedavg` | 74.71 | 68.10 | 164 | 379 | -2.75 | 75 | 134 | 5.4e-5 |
| `fedavgp` | 75.45 | -- | 177 | 350 | -2.01 | 83 | 126 | 0.0036 |
| `feddpo` | 73.59 | 65.16 | 167 | 400 | -3.87 | 62 | 145 | 7.6e-9 |
| `rft` | 75.87 | -- | 153 | 365 | -1.59 | 76 | 110 | 0.015 |
| `k0` | 77.69 | 67.68 | 82 | 397 | +0.23 | 124 | 119 | 0.80 |
| `reaggq` | 77.78 | -- | 99 | 378 | +0.32 | 18 | 11 | 0.26 |
| `reagge` | 76.94 | -- | 106 | 389 | -0.52 | 12 | 23 | 0.09 |

## 6. Partition khác

FedAvg SFT và method sau 4 round trên từng partition của train set; Δ là method trừ FedAvg SFT.

| Evaluated on | Partition | FedAvg SFT | Method | Δ | Chỉ b | Chỉ a | p |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BIRD dev | alpha 0.1, 5 client | 42.57 | 48.76 | +6.19 | 153 | 58 | 4.6e-11 |
| BIRD dev | IID, 5 client | 42.50 | 48.37 | +5.87 | 160 | 70 | 2.8e-9 |
| BIRD dev | alpha 0.5, 5 client | 44.65 | 49.22 | +4.57 | 141 | 71 | 1.7e-6 |
| BIRD dev | alpha 0.5, 10 client | 41.46 | 46.74 | +5.28 | 159 | 78 | 1.6e-7 |
| Spider test | alpha 0.1, 5 client | 74.71 | 78.20 | +3.49 | 150 | 75 | 6.4e-7 |

## 7. Model khác

Spider test, sau 4 round; Δ là method trừ FedAvg SFT.

| Model | No training | FedAvg SFT | Method | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-Coder-1.5B | 68.05 | 74.71 | 78.20 | +3.49 | 150 | 75 | 6.4e-7 |
| Qwen2.5-Coder-0.5B | -- | 64.09 | 66.19 | +2.10 | 149 | 104 | 0.0056 |
| DeepSeek-Coder-1.3B | -- | 70.80 | 76.20 | +5.40 | 184 | 68 | 1.6e-13 |

## 8. Spider dev và biến thể, EX và TS

Model train trên Spider, sau 4 round. Δ là method trừ FedAvg SFT. TS: suite sinh riêng trên Spider test (notes), suite chính thức trên các set còn lại; Spider-DK chưa có suite.

| Set | EX FedAvg SFT | EX method | Δ EX | p EX | TS FedAvg SFT | TS method | Δ TS | p TS | EX k0 | TS k0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Spider test | 74.71 | 78.20 | +3.49 | 6.4e-7 | 68.05 | 70.10 | +2.05 | 0.0022 | 78.02 | 68.56 |
| Spider dev | 75.15 | 77.66 | +2.51 | 0.021 | 67.99 | 70.41 | +2.42 | 0.027 | 77.27 | 67.21 |
| Spider-Syn | 59.09 | 62.96 | +3.87 | 6.3e-4 | 51.84 | 55.51 | +3.67 | 4.2e-4 | 62.09 | 51.35 |
| Spider-Realistic | 67.72 | 70.47 | +2.75 | 0.10 | 58.86 | 62.20 | +3.34 | 0.036 | 71.26 | 57.09 |
| Spider-DK | -- | -- | +3.92 | 0.017 | -- | -- | -- | -- | -- | -- |

## 9. Training seed

BIRD dev, sau 4 round; Δ là method trừ FedAvg SFT của cùng seed. Seed 1 và 2 vào một bảng của Supplementary khi commit.

| Seed | FedAvg SFT | Method | Δ | Chỉ b | Chỉ a | p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 42.57 | 48.76 | +6.19 | 153 | 58 | 4.6e-11 |
| 1 | 44.65 | 48.83 | +4.18 | 136 | 72 | 1.1e-5 |
| 2 | 43.68 | 48.37 | +4.69 | 151 | 79 | 2.4e-6 |

## 10. Label và pair theo client

Sample của labeling step: từ model lúc bắt đầu preference round (Start), sau một preference round (After) và, trên BIRD, sau một round không có preference term (No pref.). Yield pairs: câu hỏi có cả sample correct và incorrect, trừ câu hỏi trên database không có row.

### BIRD train

| Client | Questions | Không có row | Yield pairs 1 | Pairs 1 | Yield pairs 2 | Pairs 2 | Correct % Start | After | No pref. | Err % Start | After | No pref. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2,011 | 0 | 1,363 | 2,726 | 760 | 1,520 | 37.9 | 59.0 | 47.7 | 31.1 | 6.3 | 20.0 |
| 2 | 1,595 | 0 | 961 | 1,922 | 611 | 1,222 | 29.2 | 47.9 | 38.0 | 37.4 | 10.0 | 27.1 |
| 3 | 2,080 | 0 | 1,379 | 2,758 | 874 | 1,748 | 33.5 | 56.4 | 43.4 | 36.8 | 8.2 | 25.7 |
| 4 | 683 | 0 | 391 | 782 | 243 | 486 | 30.0 | 48.0 | 38.8 | 38.4 | 9.0 | 26.2 |
| 5 | 3,059 | 0 | 1,783 | 3,566 | 1,045 | 2,090 | 31.3 | 51.8 | 40.1 | 29.8 | 6.3 | 20.1 |

### Spider train

| Client | Questions | Không có row | Yield pairs 1 | Pairs 1 | Yield pairs 2 | Pairs 2 | Correct % Start | After | No pref. | Err % Start | After | No pref. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 895 | 0 | 457 | 914 | 167 | 334 | 74.5 | 85.0 | 78.7 | 12.7 | 4.3 | 9.2 |
| 2 | 1,542 | 0 | 821 | 1,642 | 327 | 654 | 75.2 | 85.9 | 79.8 | 11.0 | 3.5 | 8.1 |
| 3 | 2,009 | 111 | 1,124 | 2,248 | 467 | 934 | 67.9 | 81.7 | 73.8 | 14.1 | 4.3 | 10.0 |
| 4 | 3,479 | 1,648 | 1,178 | 2,356 | 548 | 1,096 | 71.0 | 84.4 | 76.7 | 18.9 | 6.6 | 13.7 |
| 5 | 734 | 0 | 433 | 866 | 168 | 336 | 71.5 | 84.4 | 76.6 | 13.7 | 5.6 | 9.9 |

## 11. Số đếm và chi phí

Mọi `\fact` của bài, theo nhóm; tên là tên macro. Client split ở mục 2.1.

### questions: Số câu hỏi của mỗi evaluation set

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `questions.bird` | 1534 | rows of the BIRD dev evaluations |
| `questions.dk` | 535 | rows of the Spider-DK evaluations |
| `questions.realistic` | 508 | rows of the Spider-Realistic evaluations |
| `questions.spider` | 2147 | rows of the Spider test evaluations |
| `questions.spiderdev` | 1034 | rows of the Spider dev evaluations |
| `questions.syn` | 1034 | rows of the Spider-Syn evaluations |

### local: Local SFT: trung bình, client thấp nhất và cao nhất

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `local.bird.max` | 39.50 | the local SFT rows of BIRD dev |
| `local.bird.mean` | 37.03 | the local SFT rows of BIRD dev |
| `local.bird.min` | 34.16 | the local SFT rows of BIRD dev |

### warmup: Vì sao cần warm-up round: câu hỏi có hoặc không có sample correct, từ pretrained model và sau warm-up

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `warmup.bird.k0.all_correct` | 156 | round record of fedpref_bird_base_p2_ddl_alpha01_ev3_s0, pair_stats |
| `warmup.bird.k0.no_correct` | 4035 | round record of fedpref_bird_base_p2_ddl_alpha01_ev3_s0, pair_stats |
| `warmup.bird.k0.no_label` | 380 | round record of fedpref_bird_base_p2_ddl_alpha01_ev3_s0, pair_stats |
| `warmup.bird.k0.paired` | 4857 | round record of fedpref_bird_base_p2_ddl_alpha01_ev3_s0, pair_stats |
| `warmup.bird.k0.samples` | 94280 | round record of fedpref_bird_base_p2_ddl_alpha01_ev3_s0, pair_stats |
| `warmup.bird.k0.truncated` | 8947 | round record of fedpref_bird_base_p2_ddl_alpha01_ev3_s0, pair_stats |
| `warmup.bird.k2.all_correct` | 416 | round record of fedpref_bird_sftr2_p2_ddl_alpha01_s0, pair_stats |
| `warmup.bird.k2.no_correct` | 2698 | round record of fedpref_bird_sftr2_p2_ddl_alpha01_s0, pair_stats |
| `warmup.bird.k2.no_label` | 437 | round record of fedpref_bird_sftr2_p2_ddl_alpha01_s0, pair_stats |
| `warmup.bird.k2.paired` | 5877 | round record of fedpref_bird_sftr2_p2_ddl_alpha01_s0, pair_stats |
| `warmup.bird.k2.samples` | 94280 | round record of fedpref_bird_sftr2_p2_ddl_alpha01_s0, pair_stats |
| `warmup.bird.k2.truncated` | 37 | round record of fedpref_bird_sftr2_p2_ddl_alpha01_s0, pair_stats |
| `warmup.spider.k0.all_correct` | 1427 | round record of fedpref_base_p2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k0.no_correct` | 1016 | round record of fedpref_base_p2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k0.no_label` | 3 | round record of fedpref_base_p2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k0.paired` | 4454 | round record of fedpref_base_p2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k0.samples` | 86590 | round record of fedpref_base_p2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k0.truncated` | 1663 | round record of fedpref_base_p2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k2.all_correct` | 2327 | round record of fedpref_sftr2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k2.no_correct` | 557 | round record of fedpref_sftr2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k2.no_label` | 3 | round record of fedpref_sftr2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k2.paired` | 4013 | round record of fedpref_sftr2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k2.samples` | 86590 | round record of fedpref_sftr2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k2.truncated` | 18 | round record of fedpref_sftr2_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k3.all_correct` | 2817 | round record of fedpref_sft_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k3.no_correct` | 470 | round record of fedpref_sft_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k3.no_label` | 3 | round record of fedpref_sft_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k3.paired` | 3610 | round record of fedpref_sft_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k3.samples` | 86590 | round record of fedpref_sft_ddlrows_alpha01_s0, pair_stats |
| `warmup.spider.k3.truncated` | 21 | round record of fedpref_sft_ddlrows_alpha01_s0, pair_stats |

### train: Label của training question (gold SQL lỗi, timeout)

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `train.bird.gold_error` | 350 | round record, pair_stats |
| `train.bird.gold_timeout.pref1` | 87 | round record, pair_stats |
| `train.bird.gold_timeout.pref2` | 92 | round record, pair_stats |
| `train.bird.no_rows` | 0 | round record, pair_stats |
| `train.bird.samples.pref1` | 94280 | round record, pair_stats |
| `train.bird.samples.pref2` | 94280 | round record, pair_stats |
| `train.bird.truncated.pref1` | 37 | round record, pair_stats |
| `train.bird.truncated.pref2` | 112 | round record, pair_stats |
| `train.bird.with_rows` | 9428 | round record, pair_stats |
| `train.spider.gold_error` | 3 | round record, pair_stats |
| `train.spider.gold_timeout.pref1` | 0 | round record, pair_stats |
| `train.spider.gold_timeout.pref2` | 0 | round record, pair_stats |
| `train.spider.no_rows` | 1759 | round record, pair_stats |
| `train.spider.no_rows.databases` | 7 | audits/protocol_v2/db_fuzz_probe/empty_vs_suite_gold/summary.json |
| `train.spider.samples.pref1` | 86590 | round record, pair_stats |
| `train.spider.samples.pref2` | 86590 | round record, pair_stats |
| `train.spider.truncated.pref1` | 18 | round record, pair_stats |
| `train.spider.truncated.pref2` | 38 | round record, pair_stats |
| `train.spider.with_rows` | 6900 | round record, pair_stats |

### pairs: Thành phần của pair (loại của rejected side) theo preference round

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `pairs.bird.pref1.neg_error` | 6616 | round record, pair_stats |
| `pairs.bird.pref1.neg_error_pct` | 56 | round record, pair_stats |
| `pairs.bird.pref1.neg_wrong` | 5138 | round record, pair_stats |
| `pairs.bird.pref2.neg_error` | 1788 | round record, pair_stats |
| `pairs.bird.pref2.neg_error_pct` | 25 | round record, pair_stats |
| `pairs.bird.pref2.neg_wrong` | 5278 | round record, pair_stats |
| `pairs.spider.pref1.neg_error` | 4087 | round record, pair_stats |
| `pairs.spider.pref1.neg_error_pct` | 51 | round record, pair_stats |
| `pairs.spider.pref1.neg_wrong` | 3939 | round record, pair_stats |
| `pairs.spider.pref2.neg_error` | 1433 | round record, pair_stats |
| `pairs.spider.pref2.neg_error_pct` | 43 | round record, pair_stats |
| `pairs.spider.pref2.neg_wrong` | 1921 | round record, pair_stats |

### clients: Label và pair ở từng client

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `clients.bird.1.mixed` | 1,363 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.1.mixed_no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.1.no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.1.paired` | 1,363 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.1.questions` | 2,011 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.2.mixed` | 961 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.2.mixed_no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.2.no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.2.paired` | 961 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.2.questions` | 1,595 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.3.mixed` | 1,379 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.3.mixed_no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.3.no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.3.paired` | 1,379 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.3.questions` | 2,080 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.4.mixed` | 391 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.4.mixed_no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.4.no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.4.paired` | 391 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.4.questions` | 683 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.5.mixed` | 1,783 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.5.mixed_no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.5.no_rows` | 0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.5.paired` | 1,783 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.5.questions` | 3,059 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.correct_gain_max` | 22.9 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.correct_gain_min` | 18.0 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.error_fall_max` | 29.4 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.error_fall_min` | 23.5 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.n` | 5 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.no_rows_none` | 5 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1 |
| `clients.bird.rft.correct_gain_max` | 9.9 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.rft.correct_gain_min` | 8.8 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.rft.error_fall_max` | 12.2 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.bird.rft.error_fall_min` | 9.7 | client pairs_stats of fedpref_bird_sftr2_p2_ddl_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.1.mixed` | 457 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.1.mixed_no_rows` | 0 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.1.no_rows` | 0 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.1.paired` | 457 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.1.questions` | 895 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.2.mixed` | 821 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.2.mixed_no_rows` | 0 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.2.no_rows` | 0 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.2.paired` | 821 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.2.questions` | 1,542 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.3.mixed` | 1,205 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.3.mixed_no_rows` | 81 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.3.no_rows` | 111 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.3.paired` | 1,124 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.3.questions` | 2,009 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.4.mixed` | 2,276 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.4.mixed_no_rows` | 1,098 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.4.no_rows` | 1,648 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.4.paired` | 1,178 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.4.questions` | 3,479 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.5.mixed` | 433 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.5.mixed_no_rows` | 0 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.5.no_rows` | 0 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.5.paired` | 433 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.5.questions` | 734 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.correct_gain_max` | 13.8 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.correct_gain_min` | 10.5 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.error_fall_max` | 12.3 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.error_fall_min` | 7.5 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.n` | 5 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.no_rows_none` | 3 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1 |
| `clients.spider.rft.correct_gain_max` | 5.9 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.rft.correct_gain_min` | 4.2 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.rft.error_fall_max` | 5.2 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |
| `clients.spider.rft.error_fall_min` | 2.9 | client pairs_stats of fedpref_sftr2_ddlrows_alpha01_s0, dpo/round_1, dpo/round_2, rft/round_2 |

### weights: Trọng số của server average: EX dịch tối đa bao nhiêu

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `weights.bird.equal.max_shift` | 13.3 | records of reagg_bird_sftr2_p2_ddl_alpha01_s0, normalised_weights |
| `weights.bird.ex_max` | 0.20 | the rows reaggq and reagge against k2 after one preference round |
| `weights.bird.questions.max_shift` | 2.1 | records of reagg_bird_sftr2_p2_ddl_alpha01_s0, normalised_weights |
| `weights.spider.equal.max_shift` | 9.4 | records of reagg_sftr2_ddlrows_alpha01_s0, normalised_weights |
| `weights.spider.ex_max` | 0.52 | the rows reaggq and reagge against k2 after one preference round |
| `weights.spider.questions.max_shift` | 10.8 | records of reagg_sftr2_ddlrows_alpha01_s0, normalised_weights |

### cost: Chi phí: GPU phút, phút label trên CPU, số pair, kích thước adapter

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `cost.adapter_dtype` | 32-bit floating point | round record, communication_bytes = 4 x 18464768 LoRA parameters + 52008 bytes of header |
| `cost.adapter_mb` | 73.9 | round record, communication_bytes |
| `cost.adapter_params` | 18.5 million | LoRA shape of the round records |
| `cost.adapter_pct` | 2.4 | audits/protocol_v2/model_size (scripts/model_size.py); round record, communication_bytes |
| `cost.bird.adapter_mb` | 73.9 | round record, communication_bytes |
| `cost.bird.fedavg.peak_gib` | 18.9 | round records: gpu_peak_reserved_mb_all_calls of the FedAvg SFT rounds, peak_reserved_gib of client_*_train.json of the preference rounds |
| `cost.bird.fedavg4.gpu_client` | 138.4 | the cost tables: mean minutes of one client |
| `cost.bird.fedavg4.gpu_total` | 692 | sum of the GPU minutes of tab_cost_rounds |
| `cost.bird.fedavg5.gpu_client` | 173.0 | the cost tables: mean minutes of one client |
| `cost.bird.fedavg5.gpu_total` | 865 | sum of the GPU minutes of tab_cost_rounds |
| `cost.bird.k2.gpu_client` | 175.8 | the cost tables: mean minutes of one client |
| `cost.bird.k2.gpu_extra_pct` | 27 | the GPU totals of tab_cost_rounds |
| `cost.bird.k2.gpu_total` | 879 | sum of the GPU minutes of tab_cost_rounds |
| `cost.bird.k2.label_client` | 65.6 | the cost tables: mean minutes of one client |
| `cost.bird.k2.label_total` | 327 | sum of the labeling minutes of tab_cost_rounds |
| `cost.bird.k2.peak_gib` | 18.9 | round records: gpu_peak_reserved_mb_all_calls of the FedAvg SFT rounds, peak_reserved_gib of client_*_train.json of the preference rounds |
| `cost.bird.pref1.all_correct` | 416 | round record, pair_stats |
| `cost.bird.pref1.gpu_min` | 310 | round records and queue logs |
| `cost.bird.pref1.gpu_ratio` | 1.8 | round records and queue logs |
| `cost.bird.pref1.label_client` | 31.9 | the cost tables: mean minutes of one client |
| `cost.bird.pref1.label_min` | 159 | round records and queue logs |
| `cost.bird.pref1.paired` | 5877 | round record, pair_stats |
| `cost.bird.pref1.paired_pct` | 62.3 | round record, pair_stats |
| `cost.bird.pref1.pairs` | 11754 | round record, pair_stats |
| `cost.bird.pref1.questions` | 9428 | round record, pair_stats |
| `cost.bird.pref1.sample_min` | 28 | round records and queue logs |
| `cost.bird.pref1.train_min` | 282 | round records and queue logs |
| `cost.bird.pref2.all_correct` | 3016 | round record, pair_stats |
| `cost.bird.pref2.gpu_min` | 223 | round records and queue logs |
| `cost.bird.pref2.gpu_ratio` | 1.3 | round records and queue logs |
| `cost.bird.pref2.label_client` | 33.7 | the cost tables: mean minutes of one client |
| `cost.bird.pref2.label_min` | 168 | round records and queue logs |
| `cost.bird.pref2.paired` | 3533 | round record, pair_stats |
| `cost.bird.pref2.paired_pct` | 37.5 | round record, pair_stats |
| `cost.bird.pref2.pairs` | 7066 | round record, pair_stats |
| `cost.bird.pref2.questions` | 9428 | round record, pair_stats |
| `cost.bird.pref2.sample_min` | 28 | round records and queue logs |
| `cost.bird.pref2.train_min` | 195 | round records and queue logs |
| `cost.bird.sft.train_min` | 173 | FedAvg SFT rounds 1, 2, 4 |
| `cost.model_dtype` | bfloat16 | audits/protocol_v2/model_size (scripts/model_size.py) |
| `cost.model_mb` | 3,087.4 | audits/protocol_v2/model_size (scripts/model_size.py) |
| `cost.model_params` | 1.54 billion | audits/protocol_v2/model_size (scripts/model_size.py) |
| `cost.spider.adapter_mb` | 73.9 | round record, communication_bytes |
| `cost.spider.fedavg.peak_gib` | 18.9 | round records: gpu_peak_reserved_mb_all_calls of the FedAvg SFT rounds, peak_reserved_gib of client_*_train.json of the preference rounds |
| `cost.spider.fedavg4.gpu_client` | 98.8 | the cost tables: mean minutes of one client |
| `cost.spider.fedavg4.gpu_total` | 496 | sum of the GPU minutes of tab_cost_rounds |
| `cost.spider.fedavg5.gpu_client` | 123.5 | the cost tables: mean minutes of one client |
| `cost.spider.fedavg5.gpu_total` | 620 | sum of the GPU minutes of tab_cost_rounds |
| `cost.spider.k2.gpu_client` | 110.8 | the cost tables: mean minutes of one client |
| `cost.spider.k2.gpu_extra_pct` | 12 | the GPU totals of tab_cost_rounds |
| `cost.spider.k2.gpu_total` | 555 | sum of the GPU minutes of tab_cost_rounds |
| `cost.spider.k2.label_client` | 1.1 | the cost tables: mean minutes of one client |
| `cost.spider.k2.label_total` | 6 | sum of the labeling minutes of tab_cost_rounds |
| `cost.spider.k2.peak_gib` | 19.0 | round records: gpu_peak_reserved_mb_all_calls of the FedAvg SFT rounds, peak_reserved_gib of client_*_train.json of the preference rounds |
| `cost.spider.pref1.all_correct` | 2327 | round record, pair_stats |
| `cost.spider.pref1.gpu_min` | 201 | round records and queue logs |
| `cost.spider.pref1.gpu_ratio` | 1.6 | round records and queue logs |
| `cost.spider.pref1.label_client` | 0.6 | the cost tables: mean minutes of one client |
| `cost.spider.pref1.label_min` | 3 | round records and queue logs |
| `cost.spider.pref1.paired` | 4013 | round record, pair_stats |
| `cost.spider.pref1.paired_pct` | 46.3 | round record, pair_stats |
| `cost.spider.pref1.pairs` | 8026 | round record, pair_stats |
| `cost.spider.pref1.questions` | 8659 | round record, pair_stats |
| `cost.spider.pref1.sample_min` | 18 | round records and queue logs |
| `cost.spider.pref1.train_min` | 183 | round records and queue logs |
| `cost.spider.pref2.all_correct` | 4623 | round record, pair_stats |
| `cost.spider.pref2.gpu_min` | 106 | round records and queue logs |
| `cost.spider.pref2.gpu_ratio` | 0.9 | round records and queue logs |
| `cost.spider.pref2.label_client` | 0.5 | the cost tables: mean minutes of one client |
| `cost.spider.pref2.label_min` | 3 | round records and queue logs |
| `cost.spider.pref2.paired` | 1677 | round record, pair_stats |
| `cost.spider.pref2.paired_pct` | 19.4 | round record, pair_stats |
| `cost.spider.pref2.pairs` | 3354 | round record, pair_stats |
| `cost.spider.pref2.questions` | 8659 | round record, pair_stats |
| `cost.spider.pref2.sample_min` | 18 | round records and queue logs |
| `cost.spider.pref2.train_min` | 88 | round records and queue logs |
| `cost.spider.sft.train_min` | 124 | FedAvg SFT rounds 1, 2 |

### moved: Prediction đổi loại từ FedAvg SFT sang method (sau round cuối)

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `moved.bird.correct.correct` | 595 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.correct.error` | 9 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.correct.wrong` | 49 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.error.correct` | 75 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.error.error` | 86 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.error.wrong` | 107 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.wrong.correct` | 78 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.wrong.error` | 33 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.bird.wrong.wrong` | 502 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.correct.correct` | 1529 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.correct.error` | 15 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.correct.wrong` | 60 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.error.correct` | 67 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.error.error` | 55 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.error.wrong` | 51 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.wrong.correct` | 83 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.wrong.error` | 14 | committed predictions of FedAvg SFT and the method after the last round |
| `moved.spider.wrong.wrong` | 273 | committed predictions of FedAvg SFT and the method after the last round |

### timeouts: Prediction quá time limit

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `timeouts.bird.fedavg.4` | 2 | committed predictions after the last round, exec_error |
| `timeouts.bird.k2.4` | 6 | committed predictions after the last round, exec_error |
| `timeouts.spider.fedavg.4` | 0 | committed predictions after the last round, exec_error |
| `timeouts.spider.k2.4` | 0 | committed predictions after the last round, exec_error |

### bydb: Gain theo database của evaluation set

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `bydb.bird.ci_high` | 8.83 | committed predictions of FedAvg SFT and the method after the last round, grouped by database, bootstrap over databases |
| `bydb.bird.ci_low` | 4.06 | committed predictions of FedAvg SFT and the method after the last round, grouped by database, bootstrap over databases |
| `bydb.bird.databases` | 11 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.bird.gain` | 10 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.bird.loo_max` | 6.65 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.bird.loo_min` | 5.20 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.bird.loss` | none | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.bootstrap` | 10,000 | number of bootstrap draws over databases |
| `bydb.ci_level` | 95 | level of the interval: the 2.5th and 97.5th percentiles of the draws |
| `bydb.spider.ci_high` | 5.26 | committed predictions of FedAvg SFT and the method after the last round, grouped by database, bootstrap over databases |
| `bydb.spider.ci_low` | 1.78 | committed predictions of FedAvg SFT and the method after the last round, grouped by database, bootstrap over databases |
| `bydb.spider.databases` | 40 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.spider.gain` | 25 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.spider.loo_max` | 3.73 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.spider.loo_min` | 2.95 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |
| `bydb.spider.loss` | 4 | committed predictions of FedAvg SFT and the method after the last round, grouped by database |

### ts: Prediction correct dưới EX nhưng sai dưới test suite

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `ts.bird.base.0.rejected` | 77 | committed predictions correct under EX and not under the test suite |
| `ts.bird.base.0.rejected_pct` | 17.0 | committed predictions correct under EX and not under the test suite, of 452 correct under EX |
| `ts.bird.fedavg.1.rejected` | 90 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fedavg.1.rejected_pct` | 15.1 | committed predictions correct under EX and not under the test suite, of 596 correct under EX |
| `ts.bird.fedavg.2.rejected` | 101 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fedavg.2.rejected_pct` | 15.4 | committed predictions correct under EX and not under the test suite, of 655 correct under EX |
| `ts.bird.fedavg.3.rejected` | 99 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fedavg.3.rejected_pct` | 14.8 | committed predictions correct under EX and not under the test suite, of 670 correct under EX |
| `ts.bird.fedavg.4.rejected` | 90 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fedavg.4.rejected_pct` | 13.8 | committed predictions correct under EX and not under the test suite, of 653 correct under EX |
| `ts.bird.fedavgp.3.rejected` | 95 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fedavgp.3.rejected_pct` | 14.4 | committed predictions correct under EX and not under the test suite, of 662 correct under EX |
| `ts.bird.fedavgp.4.rejected` | 96 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fedavgp.4.rejected_pct` | 14.5 | committed predictions correct under EX and not under the test suite, of 661 correct under EX |
| `ts.bird.feddpo.3.rejected` | 93 | committed predictions correct under EX and not under the test suite |
| `ts.bird.feddpo.3.rejected_pct` | 13.5 | committed predictions correct under EX and not under the test suite, of 690 correct under EX |
| `ts.bird.feddpo.4.rejected` | 121 | committed predictions correct under EX and not under the test suite |
| `ts.bird.feddpo.4.rejected_pct` | 17.3 | committed predictions correct under EX and not under the test suite, of 698 correct under EX |
| `ts.bird.fixed.4.rejected` | 109 | committed predictions correct under EX and not under the test suite |
| `ts.bird.fixed.4.rejected_pct` | 15.4 | committed predictions correct under EX and not under the test suite, of 708 correct under EX |
| `ts.bird.k0.1.rejected` | 128 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0.1.rejected_pct` | 19.9 | committed predictions correct under EX and not under the test suite, of 642 correct under EX |
| `ts.bird.k0.2.rejected` | 119 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0.2.rejected_pct` | 18.0 | committed predictions correct under EX and not under the test suite, of 660 correct under EX |
| `ts.bird.k0.3.rejected` | 130 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0.3.rejected_pct` | 18.7 | committed predictions correct under EX and not under the test suite, of 695 correct under EX |
| `ts.bird.k0.4.rejected` | 120 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0.4.rejected_pct` | 17.1 | committed predictions correct under EX and not under the test suite, of 701 correct under EX |
| `ts.bird.k0fixed.2.rejected` | 114 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0fixed.2.rejected_pct` | 18.2 | committed predictions correct under EX and not under the test suite, of 626 correct under EX |
| `ts.bird.k0gold.1.rejected` | 121 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0gold.1.rejected_pct` | 20.1 | committed predictions correct under EX and not under the test suite, of 602 correct under EX |
| `ts.bird.k0goldnll.2.rejected` | 113 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k0goldnll.2.rejected_pct` | 17.4 | committed predictions correct under EX and not under the test suite, of 650 correct under EX |
| `ts.bird.k1.2.rejected` | 125 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k1.2.rejected_pct` | 18.4 | committed predictions correct under EX and not under the test suite, of 679 correct under EX |
| `ts.bird.k2.3.rejected` | 110 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k2.3.rejected_pct` | 15.5 | committed predictions correct under EX and not under the test suite, of 709 correct under EX |
| `ts.bird.k2.4.rejected` | 110 | committed predictions correct under EX and not under the test suite |
| `ts.bird.k2.4.rejected_pct` | 14.7 | committed predictions correct under EX and not under the test suite, of 748 correct under EX |
| `ts.bird.reagge.3.rejected` | 109 | committed predictions correct under EX and not under the test suite |
| `ts.bird.reagge.3.rejected_pct` | 15.4 | committed predictions correct under EX and not under the test suite, of 706 correct under EX |
| `ts.bird.reaggq.3.rejected` | 106 | committed predictions correct under EX and not under the test suite |
| `ts.bird.reaggq.3.rejected_pct` | 15.0 | committed predictions correct under EX and not under the test suite, of 709 correct under EX |
| `ts.bird.rft.3.rejected` | 108 | committed predictions correct under EX and not under the test suite |
| `ts.bird.rft.3.rejected_pct` | 15.9 | committed predictions correct under EX and not under the test suite, of 681 correct under EX |
| `ts.bird.rft.4.rejected` | 108 | committed predictions correct under EX and not under the test suite |
| `ts.bird.rft.4.rejected_pct` | 15.6 | committed predictions correct under EX and not under the test suite, of 694 correct under EX |
| `ts.realistic.base.0.rejected` | 71 | committed predictions correct under EX and not under the test suite |
| `ts.realistic.base.0.rejected_pct` | 21.5 | committed predictions correct under EX and not under the test suite, of 331 correct under EX |
| `ts.realistic.central.2.rejected` | 42 | committed predictions correct under EX and not under the test suite |
| `ts.realistic.central.2.rejected_pct` | 12.3 | committed predictions correct under EX and not under the test suite, of 341 correct under EX |
| `ts.realistic.fedavg.4.rejected` | 45 | committed predictions correct under EX and not under the test suite |
| `ts.realistic.fedavg.4.rejected_pct` | 13.1 | committed predictions correct under EX and not under the test suite, of 344 correct under EX |
| `ts.realistic.fixed.4.rejected` | 48 | committed predictions correct under EX and not under the test suite |
| `ts.realistic.fixed.4.rejected_pct` | 13.4 | committed predictions correct under EX and not under the test suite, of 359 correct under EX |
| `ts.realistic.k0.4.rejected` | 72 | committed predictions correct under EX and not under the test suite |
| `ts.realistic.k0.4.rejected_pct` | 19.9 | committed predictions correct under EX and not under the test suite, of 362 correct under EX |
| `ts.realistic.k2.4.rejected` | 42 | committed predictions correct under EX and not under the test suite |
| `ts.realistic.k2.4.rejected_pct` | 11.7 | committed predictions correct under EX and not under the test suite, of 358 correct under EX |
| `ts.spider.base.0.rejected` | 179 | committed predictions correct under EX and not under the test suite |
| `ts.spider.base.0.rejected_pct` | 12.3 | committed predictions correct under EX and not under the test suite, of 1461 correct under EX |
| `ts.spider.central.3.rejected` | 128 | committed predictions correct under EX and not under the test suite |
| `ts.spider.central.3.rejected_pct` | 7.9 | committed predictions correct under EX and not under the test suite, of 1611 correct under EX |
| `ts.spider.fedavg.1.rejected` | 157 | committed predictions correct under EX and not under the test suite |
| `ts.spider.fedavg.1.rejected_pct` | 10.1 | committed predictions correct under EX and not under the test suite, of 1555 correct under EX |
| `ts.spider.fedavg.2.rejected` | 149 | committed predictions correct under EX and not under the test suite |
| `ts.spider.fedavg.2.rejected_pct` | 9.4 | committed predictions correct under EX and not under the test suite, of 1591 correct under EX |
| `ts.spider.fedavg.3.rejected` | 142 | committed predictions correct under EX and not under the test suite |
| `ts.spider.fedavg.3.rejected_pct` | 8.9 | committed predictions correct under EX and not under the test suite, of 1604 correct under EX |
| `ts.spider.fedavg.4.rejected` | 143 | committed predictions correct under EX and not under the test suite |
| `ts.spider.fedavg.4.rejected_pct` | 8.9 | committed predictions correct under EX and not under the test suite, of 1604 correct under EX |
| `ts.spider.fedavg.5.rejected` | 140 | committed predictions correct under EX and not under the test suite |
| `ts.spider.fedavg.5.rejected_pct` | 8.8 | committed predictions correct under EX and not under the test suite, of 1587 correct under EX |
| `ts.spider.feddpo.3.rejected` | 181 | committed predictions correct under EX and not under the test suite |
| `ts.spider.feddpo.3.rejected_pct` | 11.5 | committed predictions correct under EX and not under the test suite, of 1580 correct under EX |
| `ts.spider.feddpo.4.rejected` | 189 | committed predictions correct under EX and not under the test suite |
| `ts.spider.feddpo.4.rejected_pct` | 12.0 | committed predictions correct under EX and not under the test suite, of 1574 correct under EX |
| `ts.spider.fixed.4.rejected` | 191 | committed predictions correct under EX and not under the test suite |
| `ts.spider.fixed.4.rejected_pct` | 11.4 | committed predictions correct under EX and not under the test suite, of 1675 correct under EX |
| `ts.spider.k0.1.rejected` | 225 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k0.1.rejected_pct` | 13.8 | committed predictions correct under EX and not under the test suite, of 1629 correct under EX |
| `ts.spider.k0.2.rejected` | 227 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k0.2.rejected_pct` | 13.7 | committed predictions correct under EX and not under the test suite, of 1657 correct under EX |
| `ts.spider.k0.3.rejected` | 215 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k0.3.rejected_pct` | 12.9 | committed predictions correct under EX and not under the test suite, of 1668 correct under EX |
| `ts.spider.k0.4.rejected` | 203 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k0.4.rejected_pct` | 12.1 | committed predictions correct under EX and not under the test suite, of 1675 correct under EX |
| `ts.spider.k2.3.rejected` | 176 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k2.3.rejected_pct` | 10.6 | committed predictions correct under EX and not under the test suite, of 1663 correct under EX |
| `ts.spider.k2.4.rejected` | 174 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k2.4.rejected_pct` | 10.4 | committed predictions correct under EX and not under the test suite, of 1679 correct under EX |
| `ts.spider.k3.4.rejected` | 164 | committed predictions correct under EX and not under the test suite |
| `ts.spider.k3.4.rejected_pct` | 9.8 | committed predictions correct under EX and not under the test suite, of 1674 correct under EX |
| `ts.spider.pooled.4.rejected` | 182 | committed predictions correct under EX and not under the test suite |
| `ts.spider.pooled.4.rejected_pct` | 10.7 | committed predictions correct under EX and not under the test suite, of 1695 correct under EX |
| `ts.spiderdev.base.0.rejected` | 110 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.base.0.rejected_pct` | 15.4 | committed predictions correct under EX and not under the test suite, of 713 correct under EX |
| `ts.spiderdev.central.2.rejected` | 68 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.central.2.rejected_pct` | 9.0 | committed predictions correct under EX and not under the test suite, of 755 correct under EX |
| `ts.spiderdev.fedavg.1.rejected` | 77 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.fedavg.1.rejected_pct` | 10.5 | committed predictions correct under EX and not under the test suite, of 736 correct under EX |
| `ts.spiderdev.fedavg.2.rejected` | 72 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.fedavg.2.rejected_pct` | 9.6 | committed predictions correct under EX and not under the test suite, of 752 correct under EX |
| `ts.spiderdev.fedavg.3.rejected` | 73 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.fedavg.3.rejected_pct` | 9.6 | committed predictions correct under EX and not under the test suite, of 757 correct under EX |
| `ts.spiderdev.fedavg.4.rejected` | 74 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.fedavg.4.rejected_pct` | 9.5 | committed predictions correct under EX and not under the test suite, of 777 correct under EX |
| `ts.spiderdev.fedavg.5.rejected` | 72 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.fedavg.5.rejected_pct` | 9.4 | committed predictions correct under EX and not under the test suite, of 767 correct under EX |
| `ts.spiderdev.feddpo.3.rejected` | 87 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.feddpo.3.rejected_pct` | 11.6 | committed predictions correct under EX and not under the test suite, of 750 correct under EX |
| `ts.spiderdev.fixed.4.rejected` | 70 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.fixed.4.rejected_pct` | 8.9 | committed predictions correct under EX and not under the test suite, of 788 correct under EX |
| `ts.spiderdev.k0.1.rejected` | 123 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k0.1.rejected_pct` | 15.3 | committed predictions correct under EX and not under the test suite, of 805 correct under EX |
| `ts.spiderdev.k0.2.rejected` | 113 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k0.2.rejected_pct` | 14.1 | committed predictions correct under EX and not under the test suite, of 804 correct under EX |
| `ts.spiderdev.k0.3.rejected` | 112 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k0.3.rejected_pct` | 13.5 | committed predictions correct under EX and not under the test suite, of 828 correct under EX |
| `ts.spiderdev.k0.4.rejected` | 104 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k0.4.rejected_pct` | 13.0 | committed predictions correct under EX and not under the test suite, of 799 correct under EX |
| `ts.spiderdev.k2.3.rejected` | 68 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k2.3.rejected_pct` | 8.8 | committed predictions correct under EX and not under the test suite, of 776 correct under EX |
| `ts.spiderdev.k2.4.rejected` | 75 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k2.4.rejected_pct` | 9.3 | committed predictions correct under EX and not under the test suite, of 803 correct under EX |
| `ts.spiderdev.k3.4.rejected` | 68 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.k3.4.rejected_pct` | 8.6 | committed predictions correct under EX and not under the test suite, of 791 correct under EX |
| `ts.spiderdev.rft.3.rejected` | 72 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.rft.3.rejected_pct` | 9.3 | committed predictions correct under EX and not under the test suite, of 772 correct under EX |
| `ts.spiderdev.strict.3.rejected` | 62 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.strict.3.rejected_pct` | 8.0 | committed predictions correct under EX and not under the test suite, of 775 correct under EX |
| `ts.spiderdev.strictd.3.rejected` | 60 | committed predictions correct under EX and not under the test suite |
| `ts.spiderdev.strictd.3.rejected_pct` | 7.8 | committed predictions correct under EX and not under the test suite, of 774 correct under EX |
| `ts.syn.base.0.rejected` | 109 | committed predictions correct under EX and not under the test suite |
| `ts.syn.base.0.rejected_pct` | 18.6 | committed predictions correct under EX and not under the test suite, of 587 correct under EX |
| `ts.syn.central.2.rejected` | 80 | committed predictions correct under EX and not under the test suite |
| `ts.syn.central.2.rejected_pct` | 12.7 | committed predictions correct under EX and not under the test suite, of 629 correct under EX |
| `ts.syn.fedavg.4.rejected` | 75 | committed predictions correct under EX and not under the test suite |
| `ts.syn.fedavg.4.rejected_pct` | 12.3 | committed predictions correct under EX and not under the test suite, of 611 correct under EX |
| `ts.syn.fixed.4.rejected` | 69 | committed predictions correct under EX and not under the test suite |
| `ts.syn.fixed.4.rejected_pct` | 11.0 | committed predictions correct under EX and not under the test suite, of 628 correct under EX |
| `ts.syn.k0.4.rejected` | 111 | committed predictions correct under EX and not under the test suite |
| `ts.syn.k0.4.rejected_pct` | 17.3 | committed predictions correct under EX and not under the test suite, of 642 correct under EX |
| `ts.syn.k2.4.rejected` | 77 | committed predictions correct under EX and not under the test suite |
| `ts.syn.k2.4.rejected_pct` | 11.8 | committed predictions correct under EX and not under the test suite, of 651 correct under EX |

### suite: Test suite: phạm vi và calibration

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `suite.bird.counted` | 1452 | audits/protocol_v2/test_suite/qwen15b_bird_dev/summary.json |
| `suite.bird.databases` | 11 | audits/protocol_v2/test_suite/qwen15b_bird_dev/summary.json |
| `suite.bird.none` | 82 | audits/protocol_v2/test_suite/qwen15b_bird_dev/summary.json |
| `suite.calib.agreement` | 99.54 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.agreement_ex_correct` | 99.34 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.candidates` | 10, 20, 50 and 100 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.ex_correct` | 20977 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.files` | 29 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.official_accepted` | 18710 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.official_rejected` | 2267 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.ours_only` | 62 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.recall` | 96.65 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.calib.rows` | 29986 | audits/protocol_v2/db_fuzz_probe/suite_calibration_spider_dev_s0/summary.json |
| `suite.spider.counted` | 2117 | audits/protocol_v2/test_suite/qwen15b_spider_test/summary.json |
| `suite.spider.databases` | 40 | audits/protocol_v2/test_suite/qwen15b_spider_test/summary.json |
| `suite.spider.none` | 30 | audits/protocol_v2/test_suite/qwen15b_spider_test/summary.json |
| `suite.variants` | 100 | audits/protocol_v2/test_suite/qwen15b_bird_dev/summary.json |

### lucky: Prediction correct dưới EX khác cấu trúc với gold SQL

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `lucky.realistic.base.0.all` | 71 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.base.0.subquery` | 4 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.fedavg.4.all` | 45 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.fedavg.4.subquery` | 7 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.k0.4.all` | 72 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.k0.4.subquery` | 23 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.k2.4.all` | 42 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.realistic.k2.4.subquery` | 9 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.base.0.all` | 110 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.base.0.subquery` | 15 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.fedavg.4.all` | 74 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.fedavg.4.subquery` | 7 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.k0.4.all` | 104 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.k0.4.subquery` | 43 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.k2.4.all` | 75 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.spiderdev.k2.4.subquery` | 16 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.base.0.all` | 109 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.base.0.subquery` | 5 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.fedavg.4.all` | 75 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.fedavg.4.subquery` | 3 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.k0.4.all` | 111 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.k0.4.subquery` | 27 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.k2.4.all` | 77 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |
| `lucky.syn.k2.4.subquery` | 11 | audits/protocol_v2/test_suite/lucky_sql/lucky_rows.csv (structural comparison with the gold SQL) |

### form: Prediction đọc đúng bảng và cột của gold SQL hay không

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `form.bird.base.0.gold` | 459 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.base.0.gold_right` | 333 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.base.0.gold_right_ts` | 296 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.base.0.gold_ts_fail_pct` | 11.1 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.base.0.other` | 1075 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.base.0.other_right` | 119 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.base.0.other_right_ts` | 79 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.base.0.other_ts_fail_pct` | 33.6 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.base.0.unparsed` | 22 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.2.gold` | 690 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.2.gold_right` | 519 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.2.gold_right_ts` | 470 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.2.gold_ts_fail_pct` | 9.4 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.2.other` | 844 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.2.other_right` | 136 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.2.other_right_ts` | 84 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.2.other_ts_fail_pct` | 38.2 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.2.unparsed` | 2 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.3.gold` | 715 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.3.gold_right` | 535 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.3.gold_right_ts` | 490 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.3.gold_ts_fail_pct` | 8.4 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.3.other` | 819 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.3.other_right` | 135 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.3.other_right_ts` | 81 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.3.other_ts_fail_pct` | 40.0 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.3.unparsed` | 4 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.4.gold` | 706 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.4.gold_right` | 517 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.4.gold_right_ts` | 477 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.4.gold_ts_fail_pct` | 7.7 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.4.other` | 828 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.4.other_right` | 136 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.fedavg.4.other_right_ts` | 86 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.4.other_ts_fail_pct` | 36.8 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.fedavg.4.unparsed` | 7 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.3.gold` | 655 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.3.gold_right` | 477 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.3.gold_right_ts` | 413 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.3.gold_ts_fail_pct` | 13.4 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.3.other` | 879 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.3.other_right` | 218 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.3.other_right_ts` | 152 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.3.other_ts_fail_pct` | 30.3 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.3.unparsed` | 26 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.4.gold` | 663 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.4.gold_right` | 483 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.4.gold_right_ts` | 431 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.4.gold_ts_fail_pct` | 10.8 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.4.other` | 871 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.4.other_right` | 218 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k0.4.other_right_ts` | 150 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.4.other_ts_fail_pct` | 31.2 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k0.4.unparsed` | 20 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.3.gold` | 718 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.3.gold_right` | 535 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.3.gold_right_ts` | 482 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.3.gold_ts_fail_pct` | 9.9 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.3.other` | 816 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.3.other_right` | 174 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.3.other_right_ts` | 117 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.3.other_ts_fail_pct` | 32.8 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.3.unparsed` | 9 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.4.gold` | 731 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.4.gold_right` | 557 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.4.gold_right_ts` | 506 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.4.gold_ts_fail_pct` | 9.2 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.4.other` | 803 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.4.other_right` | 191 | committed predictions; tables and columns read by gold_tables_columns |
| `form.bird.k2.4.other_right_ts` | 132 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.4.other_ts_fail_pct` | 30.9 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.bird.k2.4.unparsed` | 10 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.base.0.gold` | 1551 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.base.0.gold_right` | 1378 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.base.0.gold_right_ts` | 1243 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.base.0.gold_ts_fail_pct` | 9.8 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.base.0.other` | 596 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.base.0.other_right` | 83 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.base.0.other_right_ts` | 39 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.base.0.other_ts_fail_pct` | 53.0 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.base.0.unparsed` | 0 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.fedavg.4.gold` | 1678 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.fedavg.4.gold_right` | 1521 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.fedavg.4.gold_right_ts` | 1417 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.fedavg.4.gold_ts_fail_pct` | 6.8 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.fedavg.4.other` | 469 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.fedavg.4.other_right` | 83 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.fedavg.4.other_right_ts` | 44 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.fedavg.4.other_ts_fail_pct` | 47.0 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.fedavg.4.unparsed` | 2 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k0.4.gold` | 1722 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k0.4.gold_right` | 1534 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k0.4.gold_right_ts` | 1403 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k0.4.gold_ts_fail_pct` | 8.5 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k0.4.other` | 425 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k0.4.other_right` | 141 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k0.4.other_right_ts` | 69 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k0.4.other_ts_fail_pct` | 51.1 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k0.4.unparsed` | 3 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k2.4.gold` | 1747 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k2.4.gold_right` | 1576 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k2.4.gold_right_ts` | 1454 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k2.4.gold_ts_fail_pct` | 7.7 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k2.4.other` | 400 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k2.4.other_right` | 103 | committed predictions; tables and columns read by gold_tables_columns |
| `form.spider.k2.4.other_right_ts` | 51 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k2.4.other_ts_fail_pct` | 50.5 | committed predictions; tables and columns read by gold_tables_columns; test-suite scores |
| `form.spider.k2.4.unparsed` | 2 | committed predictions; tables and columns read by gold_tables_columns |

### agree

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `agree.bird.dpo.r3` | 0.34 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.dpo.r4` | 0.06 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.k2.r3` | 0.31 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.k2.r4` | 0.05 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.nll.r3` | 0.08 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.nll.r4` | 0.03 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.sft.r1` | 0.22 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.sft.r2` | 0.04 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.sft.r3` | 0.01 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.sft.r4` | 0.00 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.sftp.r3` | 0.09 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.bird.sftp.r4` | 0.03 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.first.max` | 0.35 | round records, delta_stats: mean pairwise cosine between the client updates, first preference round of every setup |
| `agree.first.min` | 0.27 | round records, delta_stats: mean pairwise cosine between the client updates, first preference round of every setup |
| `agree.first.setups` | 9 | tools/paper_numbers.py, AGREE_FIRST |
| `agree.spider.dpo.r3` | 0.34 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.dpo.r4` | 0.05 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.k2.r3` | 0.27 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.k2.r4` | 0.04 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.nll.r3` | 0.04 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.nll.r4` | 0.02 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.sft.r1` | 0.22 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.sft.r2` | 0.03 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.sft.r3` | 0.00 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.sft.r4` | 0.00 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.sftp.r3` | 0.07 | round records, delta_stats: mean pairwise cosine between the client updates |
| `agree.spider.sftp.r4` | 0.02 | round records, delta_stats: mean pairwise cosine between the client updates |

### causes

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `causes.bird.fedavg.ambig` | 1 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fedavg.bind` | 220 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fedavg.cut` | 1 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fedavg.nocol` | 18 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fedavg.notable` | 10 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fedavg.other` | 8 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fedavg.syntax` | 10 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.ambig` | 14 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.bind` | 56 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.cut` | 30 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.nocol` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.notable` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.other` | 11 | committed predictions after the last round, by the error message of the database |
| `causes.bird.feddpo.syntax` | 23 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.ambig` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.bind` | 56 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.cut` | 12 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.nocol` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.notable` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.other` | 8 | committed predictions after the last round, by the error message of the database |
| `causes.bird.fixed.syntax` | 7 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.ambig` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.bind` | 91 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.cut` | 12 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.nocol` | 4 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.notable` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.other` | 13 | committed predictions after the last round, by the error message of the database |
| `causes.bird.k2.syntax` | 4 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.ambig` | 5 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.bind` | 112 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.cut` | 4 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.nocol` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.notable` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.other` | 7 | committed predictions after the last round, by the error message of the database |
| `causes.bird.nonll.syntax` | 5 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.ambig` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.bind` | 181 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.cut` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.nocol` | 15 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.notable` | 7 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.other` | 14 | committed predictions after the last round, by the error message of the database |
| `causes.bird.rft.syntax` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.ambig` | 4 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.bind` | 153 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.cut` | 0 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.nocol` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.notable` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.other` | 7 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fedavg.syntax` | 3 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.ambig` | 20 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.bind` | 52 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.cut` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.nocol` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.notable` | 12 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.other` | 21 | committed predictions after the last round, by the error message of the database |
| `causes.spider.feddpo.syntax` | 50 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.ambig` | 12 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.bind` | 45 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.cut` | 0 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.nocol` | 8 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.notable` | 5 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.other` | 18 | committed predictions after the last round, by the error message of the database |
| `causes.spider.fixed.syntax` | 9 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.ambig` | 8 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.bind` | 46 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.cut` | 0 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.nocol` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.notable` | 16 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.other` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.spider.k2.syntax` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.ambig` | 8 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.bind` | 82 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.cut` | 0 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.nocol` | 7 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.notable` | 4 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.other` | 9 | committed predictions after the last round, by the error message of the database |
| `causes.spider.nonll.syntax` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.ambig` | 1 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.bind` | 108 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.cut` | 1 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.nocol` | 6 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.notable` | 2 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.other` | 4 | committed predictions after the last round, by the error message of the database |
| `causes.spider.rft.syntax` | 4 | committed predictions after the last round, by the error message of the database |

### em

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `em.spider.fedavg` | 64.46 | committed predictions on Spider test after the last round, column em |
| `em.spider.k0` | 54.73 | committed predictions on Spider test after the last round, column em |
| `em.spider.k2` | 64.42 | committed predictions on Spider test after the last round, column em |

### filter

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `filter.bird.fedavg.err` | 29 | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json, committed de8d4bdc |
| `filter.bird.fedavg.ex` | 46.74 | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json, committed de8d4bdc |
| `filter.bird.gain` | +3.85 | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json and experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, filtered predictions paired by question |
| `filter.bird.gap` | 3.85 | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json and experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, filtered predictions paired by question |
| `filter.bird.k2.err` | 18 | experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, committed cfb90638 |
| `filter.bird.k2.ex` | 50.59 | experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, committed cfb90638 |
| `filter.bird.nbrk` | 68 | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json and experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, filtered predictions paired by question |
| `filter.bird.nfix` | 127 | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json and experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, filtered predictions paired by question |
| `filter.bird.p` | $2.9\times10^{-5}$ | experiments/exec_filter/results/fedavg_bird_ddl_a01_r4_execfilter_bird.json and experiments/exec_filter/results/fedpref_bird_sftr2_p2_dpo_ddl_a01_r2_execfilter_bird.json, filtered predictions paired by question, exact McNemar, not adjusted |
| `filter.samples` | 10 | experiments/exec_filter/results, identity.sampling.k |
| `filter.spider.fedavg.err` | 26 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json, committed 77a936f1 |
| `filter.spider.fedavg.ex` | 78.25 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json, committed 77a936f1 |
| `filter.spider.gain` | +1.44 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json and experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, filtered predictions paired by question |
| `filter.spider.gap` | 1.44 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json and experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, filtered predictions paired by question |
| `filter.spider.k2.err` | 21 | experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, committed 4d4f9d37 |
| `filter.spider.k2.ex` | 79.69 | experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, committed 4d4f9d37 |
| `filter.spider.nbrk` | 85 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json and experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, filtered predictions paired by question |
| `filter.spider.nfix` | 116 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json and experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, filtered predictions paired by question |
| `filter.spider.p` | 0.034 | experiments/exec_filter/results/fedavg_ddl_rows_a01_r4_execfilter_spider_test.json and experiments/exec_filter/results/fedpref_sftr2_dpo_ddl_rows_a01_r2_execfilter_spider_test.json, filtered predictions paired by question, exact McNemar, not adjusted |
| `filter.temperature` | 1 | experiments/exec_filter/results, identity.sampling.temperature |

### probe

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `probe.bird.b30.budget` | 30 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b30.changed_pct` | 0.45 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b30.label_client` | 32.7 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b30.met_budget` | 681 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b30.paired` | 5,879 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b5.budget` | 5 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b5.label_client` | 9.5 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b5.met_budget` | 1,439 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b5.paired` | 5,550 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b5.paired_pct` | 94 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.b5.time_pct` | 29 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |
| `probe.bird.top2_time_pct` | 70 | label budget probe of the first BIRD preference round (summary.json at 30 s and 5 s) |

### seeds

| Tên | Giá trị | Nguồn |
| --- | ---: | --- |
| `seeds.extra` | 1 and 2 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.fedavg.mean` | 43.63 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.fedavg.sd` | 1.04 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.gap.max` | 6.19 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.gap.mean` | 5.02 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.gap.min` | 4.18 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.gap.sd` | 1.04 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.k2.mean` | 48.65 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.k2.sd` | 0.25 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.n` | 3 | committed evaluations of seeds 0, 1, 2 (BIRD dev, round 4) |
| `seeds.p_max` | $4.3\times10^{-5}$ | tab_tests, Holm-adjusted exact McNemar |

## 12. Mọi row bài dùng

Dùng ở: bảng, hình hoặc văn đọc row đó (tên bảng theo `tools/paper_numbers.py`).

### BIRD dev

| Line | Round | EX | Simple | Moderate | Challenging | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `base` | 0 | 29.47 | 35.89 | 20.47 | 17.24 | 24.45 | 646 | 1 | 436 | bfa497a8 | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Section 5.2, form of the answers; Table 2, BIRD dev |
| `local1` | 3 | 34.81 | 42.49 | 23.49 | 22.07 | -- | 349 | 1 | 651 | d2416af7 | Table 2, BIRD dev; tab_clients_main (not printed), BIRD dev |
| `local2` | 3 | 37.68 | 45.19 | 27.16 | 23.45 | -- | 399 | 2 | 557 | 1686ec94 | Table 2, BIRD dev; tab_clients_main (not printed), BIRD dev |
| `local3` | 3 | 38.98 | 46.16 | 29.96 | 22.07 | -- | 342 | 4 | 594 | 2158a276 | Table 2, BIRD dev; tab_clients_main (not printed), BIRD dev |
| `local4` | 3 | 34.16 | 41.62 | 22.63 | 23.45 | -- | 490 | 2 | 520 | c7b5a689 | Table 2, BIRD dev; tab_clients_main (not printed), BIRD dev |
| `local5` | 3 | 39.50 | 46.92 | 29.53 | 24.14 | -- | 328 | 2 | 600 | b90847de | Table 2, BIRD dev; tab_clients_main (not printed), BIRD dev |
| `central` | 3 | 43.29 | 52.11 | 32.33 | 22.07 | -- | 209 | 1 | 661 | fbef1fc5 | Fig. 3, BIRD dev; Table 2, BIRD dev; Table 4; Table 7, BIRD dev; Table S5, BIRD dev |
| `fedavg` | 1 | 38.85 | 46.16 | 28.66 | 24.83 | 32.99 | 372 | 1 | 566 | 91e5fcdd | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Table S4, BIRD dev |
| `fedavg` | 2 | 42.70 | 50.49 | 31.25 | 29.66 | 36.11 | 286 | 1 | 593 | 53c7bee1 | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Section 5.2, form of the answers; Table 4, BIRD dev; Table 7, BIRD dev; Table S4, BIRD dev; text |
| `fedavg` | 3 | 43.68 | 51.57 | 32.54 | 28.97 | 37.22 | 276 | 2 | 588 | f5b4eba2 | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Section 5.2, form of the answers; Table 4, BIRD dev; Table S4, BIRD dev; text |
| `fedavg` | 4 | 42.57 | 51.35 | 29.96 | 26.90 | 36.70 | 268 | 1 | 613 | 0603f35a | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Section 5.2, form of the answers; Table 2, BIRD dev; Table 4; Table 6; Table 7, BIRD dev; Table S (seeds); Table S4, BIRD dev; Table S5, BIRD dev; Table of the execution filter, BIRD dev; tab_causes; text |
| `fedavg` | 5 | 42.96 | 51.46 | 31.03 | 26.90 | -- | 259 | 1 | 616 | 30678fc7 | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Table 6; Table S4, BIRD dev; text |
| `fedprox` | 4 | 42.76 | 51.46 | 29.53 | 29.66 | -- | 260 | 3 | 618 | 08669404 | Table 2, BIRD dev; Table S5, BIRD dev |
| `feddpo` | 3 | 44.98 | 52.11 | 35.34 | 30.34 | 38.92 | 133 | 19 | 711 | 42ad870d | Fig. 3, BIRD dev; Table 4, BIRD dev; text |
| `feddpo` | 4 | 45.50 | 52.54 | 35.99 | 31.03 | 37.61 | 139 | 30 | 697 | 15f9df7d | Fig. 3, BIRD dev; Table 2, BIRD dev; Table 7, BIRD dev; Table S5, BIRD dev; tab_causes; text |
| `k2` | 3 | 46.22 | 53.08 | 36.85 | 32.41 | 39.05 | 102 | 11 | 723 | 7e36808c | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Section 5.2, form of the answers; Table 4, BIRD dev; Table 7, BIRD dev; Table S4, BIRD dev; Table of server weights (Supplementary), BIRD dev; text |
| `k2` | 4 | 48.76 | 56.00 | 39.66 | 31.72 | 41.59 | 128 | 12 | 658 | 7fec4eae | Fig. 3, BIRD dev; Figure of EX by GPU minutes (extended results), BIRD dev; Section 5.2, form of the answers; Table 2, BIRD dev; Table 4; Table 6; Table 7, BIRD dev; Table S (seeds); Table S4, BIRD dev; Table S5, BIRD dev; Table of the execution filter, BIRD dev; Table of warm-up schedules (Supplementary), BIRD dev; tab_causes; text |
| `k0` | 1 | 41.85 | 50.16 | 31.25 | 22.76 | 33.51 | 219 | 8 | 673 | 2dceb56f | Table of warm-up schedules (Supplementary), BIRD dev; text |
| `k0` | 3 | 45.31 | 52.97 | 36.21 | 25.52 | 36.83 | 157 | 11 | 682 | 6e216115 | Section 5.2, form of the answers |
| `k0` | 4 | 45.70 | 52.86 | 38.15 | 24.14 | 37.87 | 160 | 7 | 673 | f95ac4f1 | Section 5.2, form of the answers; Table 7, BIRD dev; Table of warm-up schedules (Supplementary), BIRD dev; text |
| `fixed` | 4 | 46.15 | 53.51 | 36.64 | 29.66 | 39.05 | 91 | 12 | 735 | 7f68fe95 | Table 7, BIRD dev; tab_causes; text |
| `nonll` | 4 | 48.11 | 56.00 | 37.28 | 32.41 | -- | 141 | 4 | 655 | ca6a569b | Table 7, BIRD dev; tab_causes; text |
| `rft` | 3 | 44.39 | 51.78 | 34.70 | 28.28 | 37.35 | 248 | 1 | 605 | 62b41303 | Table 4, BIRD dev |
| `rft` | 4 | 45.24 | 52.11 | 36.64 | 28.97 | 38.20 | 228 | 3 | 612 | 7dc8e9c3 | Table 7, BIRD dev; tab_causes; text |
| `fedavgp` | 3 | 43.16 | 50.92 | 31.68 | 30.34 | 36.96 | 252 | 1 | 620 | 2ec3679e | Table 4, BIRD dev; text |
| `fedavgp` | 4 | 43.09 | 51.57 | 31.25 | 26.90 | 36.83 | 228 | 0 | 645 | a87eea60 | Table 7, BIRD dev; text |
| `pooled` | 4 | 48.11 | 56.97 | 35.56 | 31.72 | -- | 196 | 13 | 600 | 6dfcf1ad | Table 7, BIRD dev |
| `reaggq` | 3 | 46.22 | 53.30 | 37.07 | 30.34 | 39.31 | 105 | 11 | 720 | 7196832a | Table 7, BIRD dev; Table of server weights (Supplementary), BIRD dev; text |
| `reagge` | 3 | 46.02 | 52.32 | 37.50 | 33.10 | 38.92 | 112 | 7 | 716 | 7196832a | Table 7, BIRD dev; Table of server weights (Supplementary), BIRD dev; text |
| `fedavg_iid` | 4 | 42.50 | 50.05 | 32.76 | 25.52 | -- | 264 | 3 | 618 | 3359f6b0 | Table 4 |
| `k2_iid` | 4 | 48.37 | 55.68 | 39.44 | 30.34 | -- | 158 | 5 | 634 | 31793cbc | Table 4 |
| `fedavg_a05` | 4 | 44.65 | 52.00 | 34.70 | 29.66 | -- | 231 | 3 | 618 | 3e2513f1 | Table 4 |
| `k2_a05` | 4 | 49.22 | 56.32 | 39.66 | 34.48 | -- | 95 | 8 | 684 | d4fa3529 | Table 4 |
| `fedavg_a05k10` | 4 | 41.46 | 49.95 | 28.23 | 29.66 | -- | 300 | 2 | 598 | bfa9d430 | Table 4 |
| `k2_a05k10` | 4 | 46.74 | 53.19 | 38.36 | 32.41 | -- | 144 | 9 | 673 | e8a2489a | Table 4 |
| `centralk2` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, BIRD dev; text |
| `fedavg_a05k10part5` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 4 |
| `fedavg_a05k20` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 4 |
| `k0gold` | 1 | 39.24 | 46.38 | 29.74 | 24.14 | 31.36 | 105 | 29 | 827 | ff917437 | Table of warm-up schedules (Supplementary), BIRD dev; text |
| `k2_a05k10part5` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 4 |
| `k2_a05k20` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 4 |
| `localk21` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 7, BIRD dev |
| `localk22` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 7, BIRD dev |
| `localk23` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 7, BIRD dev |
| `localk24` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 7, BIRD dev |
| `localk25` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 7, BIRD dev |

### BIRD dev, seed 1

| Line | Round | EX | Simple | Moderate | Challenging | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 44.65 | 52.22 | 33.84 | 31.03 | -- | 247 | 0 | 602 | b2928687 | Table 2, BIRD dev; Table S (seeds); Table S5, BIRD dev; text |
| `k2` | 4 | 48.83 | 55.35 | 41.16 | 31.72 | -- | 138 | 5 | 647 | a35efada | Table 2, BIRD dev; Table S (seeds); Table S5, BIRD dev; text |

### BIRD dev, seed 2

| Line | Round | EX | Simple | Moderate | Challenging | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 43.68 | 51.46 | 32.33 | 30.34 | -- | 268 | 0 | 596 | 40878258 | Table 2, BIRD dev; Table S (seeds); Table S5, BIRD dev; text |
| `k2` | 4 | 48.37 | 55.68 | 38.79 | 32.41 | -- | 122 | 11 | 670 | 9a50127c | Table 2, BIRD dev; Table S (seeds); Table S5, BIRD dev; text |

### Spider test

| Line | Round | EX | Easy | Medium | Hard | Extra | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `base` | 0 | 68.05 | 87.45 | 71.41 | 59.18 | 45.94 | 59.71 | 287 | 0 | 399 | 12456b56 | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Section 5.2, form of the answers; Table 2, Spider test |
| `local1` | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; tab_clients_main (not printed), Spider test |
| `local2` | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; tab_clients_main (not printed), Spider test |
| `local3` | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; tab_clients_main (not printed), Spider test |
| `local4` | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; tab_clients_main (not printed), Spider test |
| `local5` | 3 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; tab_clients_main (not printed), Spider test |
| `central` | 3 | 75.03 | 91.06 | 78.30 | 67.17 | 56.30 | 69.07 | 159 | 1 | 377 | 16f82c69 | Fig. 3, Spider test; Table 2, Spider test; Table 7, Spider test; Table S5, Spider test |
| `fedavg` | 1 | 72.43 | 89.15 | 75.26 | 63.71 | 54.90 | 65.11 | 215 | 0 | 377 | d6bfc763 | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Table S4, Spider test |
| `fedavg` | 2 | 74.10 | 89.36 | 78.65 | 65.23 | 54.62 | 67.16 | 183 | 0 | 373 | 0699ac6d | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Table 4, Spider test; Table 7, Spider test; Table S4, Spider test; text |
| `fedavg` | 3 | 74.71 | 90.21 | 78.88 | 67.17 | 54.06 | 68.10 | 164 | 0 | 379 | 6558ebfe | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Table 4, Spider test; Table S4, Spider test; text |
| `fedavg` | 4 | 74.71 | 90.64 | 78.18 | 66.74 | 55.74 | 68.05 | 173 | 0 | 370 | da0871d4 | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Section 5.2, form of the answers; Table 2, Spider test; Table 3; Table 6; Table 7, Spider test; Table S4, Spider test; Table S5, Spider test; Table of the execution filter, Spider test; tab_causes; text |
| `fedavg` | 5 | 73.92 | 90.64 | 79.11 | 64.36 | 51.82 | 67.40 | 188 | 1 | 372 | 1e6c9737 | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Table 6; Table S4, Spider test; text |
| `fedprox` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; Table S5, Spider test |
| `feddpo` | 3 | 73.59 | 88.94 | 75.50 | 68.03 | 56.02 | 65.16 | 167 | 0 | 400 | f8485b4b | Fig. 3, Spider test; Table 4, Spider test |
| `feddpo` | 4 | 73.31 | 88.72 | 75.61 | 66.31 | 56.58 | 64.51 | 163 | 2 | 410 | 9f9aeb37 | Fig. 3, Spider test; Table 2, Spider test; Table 7, Spider test; Table S5, Spider test; tab_causes; text |
| `k2` | 3 | 77.46 | 91.49 | 80.63 | 71.06 | 59.66 | 69.26 | 99 | 0 | 385 | be787676 | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Table 4, Spider test; Table 7, Spider test; Table S4, Spider test; Table of server weights (Supplementary), Spider test; text |
| `k2` | 4 | 78.20 | 91.91 | 81.91 | 71.06 | 60.50 | 70.10 | 84 | 0 | 384 | 5c33e622 | Fig. 3, Spider test; Figure of EX by GPU minutes (extended results), Spider test; Section 5.2, form of the answers; Table 2, Spider test; Table 3; Table 6; Table 7, Spider test; Table S4, Spider test; Table S5, Spider test; Table of the execution filter, Spider test; Table of warm-up schedules (Supplementary), Spider test; tab_causes; text |
| `k0` | 3 | 77.69 | 90.43 | 80.98 | 70.41 | 62.46 | 67.68 | 82 | 0 | 397 | 947ca9d8 | text |
| `k0` | 4 | 78.02 | 88.94 | 81.10 | 72.57 | 63.31 | 68.56 | 69 | 0 | 403 | 4215a7e1 | Section 5.2, form of the answers; Table 7, Spider test; Table of warm-up schedules (Supplementary), Spider test; text |
| `k3` | 4 | 77.97 | 91.28 | 80.86 | 72.35 | 60.78 | 70.33 | 112 | 1 | 361 | b3075597 | Table of warm-up schedules (Supplementary), Spider test; text |
| `fixed` | 4 | 78.02 | 91.70 | 81.56 | 70.41 | 61.34 | 69.12 | 97 | 0 | 375 | aaae06ad | Table 7, Spider test; tab_causes; text |
| `nonll` | 4 | 76.85 | 91.28 | 79.81 | 70.41 | 59.10 | -- | 116 | 0 | 381 | 9723105e | Table 7, Spider test; tab_causes; text |
| `rft` | 3 | 75.87 | 90.43 | 79.35 | 67.60 | 59.10 | -- | 153 | 0 | 365 | 424cd93e | Table 4, Spider test |
| `rft` | 4 | 76.94 | 91.49 | 80.05 | 70.41 | 58.82 | -- | 126 | 1 | 369 | 43c1afe5 | Table 7, Spider test; tab_causes |
| `fedavgp` | 3 | 75.45 | 90.43 | 79.46 | 68.03 | 55.74 | -- | 177 | 0 | 350 | 1d85aa58 | Table 4, Spider test; text |
| `fedavgp` | 4 | 75.08 | 90.43 | 78.76 | 66.52 | 57.14 | -- | 175 | 0 | 360 | 3a4a9a32 | Table 7, Spider test; text |
| `pooled` | 4 | 78.95 | 92.98 | 82.03 | 71.27 | 63.03 | 70.47 | 79 | 1 | 373 | 06b493cb | Table 7, Spider test |
| `reaggq` | 3 | 77.78 | 91.49 | 81.21 | 71.06 | 60.22 | -- | 99 | 0 | 378 | 7196832a | Table 7, Spider test; Table of server weights (Supplementary), Spider test; text |
| `reagge` | 3 | 76.94 | 90.85 | 80.40 | 69.98 | 59.38 | -- | 106 | 0 | 389 | 7196832a | Table 7, Spider test; Table of server weights (Supplementary), Spider test; text |
| `centralk2` | 4 | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | Table 2, Spider test; text |

### Spider dev

| Line | Round | EX | Easy | Medium | Hard | Extra | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 75.15 | 88.71 | 80.72 | 63.22 | 52.41 | 67.99 | 80 | 0 | 177 | 5a8b7c8f | Table 3, Spider dev |
| `k2` | 4 | 77.66 | 90.32 | 79.82 | 68.39 | 62.65 | 70.41 | 52 | 0 | 179 | 5a8b7c8f | Table 3, Spider dev |
| `k0` | 4 | 77.27 | 88.71 | 79.37 | 72.41 | 59.64 | 67.21 | 50 | 0 | 185 | 5a8b7c8f | Table 3, Spider dev |

### Spider-Syn

| Line | Round | EX | Easy | Medium | Hard | Extra | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 59.09 | 72.18 | 60.68 | 55.37 | 39.64 | 51.84 | 178 | 1 | 245 | d246d243 | Table 3, Spider-Syn |
| `k2` | 4 | 62.96 | 74.19 | 62.95 | 61.02 | 48.52 | 55.51 | 132 | 0 | 251 | ca8c3a18 | Table 3, Spider-Syn |
| `k0` | 4 | 62.09 | 72.98 | 62.27 | 64.41 | 43.20 | 51.35 | 103 | 0 | 289 | ca8c3a18 | Table 3, Spider-Syn |

### Spider-Realistic

| Line | Round | EX | Easy | Medium | Hard | Extra | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 67.72 | 88.07 | 75.86 | 53.54 | 42.27 | 58.86 | 54 | 0 | 110 | d246d243 | Table 3, Spider-Realistic |
| `k2` | 4 | 70.47 | 84.40 | 77.83 | 61.62 | 48.45 | 62.20 | 37 | 0 | 113 | ca8c3a18 | Table 3, Spider-Realistic |
| `k0` | 4 | 71.26 | 82.57 | 77.83 | 65.66 | 50.52 | 57.09 | 32 | 0 | 114 | ca8c3a18 | Table 3, Spider-Realistic |

### Spider test, DeepSeek-Coder-1.3B

| Line | Round | EX | Easy | Medium | Hard | Extra | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 70.80 | 85.96 | 74.80 | 60.04 | 55.18 | -- | 244 | 0 | 383 | 04a21ef1 | Table 3; Table S5, Spider test |
| `k2` | 4 | 76.20 | 88.94 | 81.45 | 67.39 | 58.26 | -- | 91 | 0 | 420 | 64187e79 | Table 3; Table S5, Spider test |

### Spider test, Qwen2.5-Coder-0.5B

| Line | Round | EX | Easy | Medium | Hard | Extra | TS | Err | Bị cắt | Wrong | Result | Dùng ở |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `fedavg` | 4 | 64.09 | 84.47 | 69.08 | 50.11 | 43.42 | -- | 365 | 0 | 406 | 7f9a6d77 | Table 3; Table S5, Spider test |
| `k2` | 4 | 66.19 | 84.04 | 70.95 | 55.08 | 45.66 | -- | 268 | 5 | 458 | ef7ad11a | Table 3; Table S5, Spider test |

## 13. Mọi so sánh bài dùng

b so với a, cùng set, model và seed; mọi cặp mà bảng hoặc văn của bài nêu.

### BIRD dev

| Model, seed | a | b | Δ EX | Chỉ b | Chỉ a | p | Δ TS | p TS | Dùng ở |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
|  | fedavg 4 | base 0 | -13.10 | 78 | 279 | 1.2e-27 | -12.25 | 1.0e-27 | Table 2, BIRD dev |
|  | fedavg 4 | central 3 | +0.72 | 110 | 99 | 0.49 |  |  | Table 2, BIRD dev; Table 7, BIRD dev |
|  | fedavg 2 | fedavg 3 | +0.98 | 45 | 30 | 0.11 | +1.11 | 0.057 | text |
|  | fedavg 4 | fedprox 4 | +0.19 | 61 | 58 | 0.85 |  |  | Table 2, BIRD dev |
|  | fedavg 2 | feddpo 3 | +2.28 | 165 | 130 | 0.048 | +2.81 | 0.011 | text |
|  | k2 3 | feddpo 3 | -1.24 | 75 | 94 | 0.17 | -0.13 | 0.94 | Table 4, BIRD dev |
|  | fedavg 4 | feddpo 4 | +2.93 | 157 | 112 | 0.0072 | +0.91 | 0.42 | Table 2, BIRD dev |
|  | feddpo 3 | feddpo 4 | +0.52 | 64 | 56 | 0.52 | -1.31 | 0.08 | text |
|  | k2 4 | feddpo 4 | -3.26 | 59 | 109 | 1.4e-4 | -3.98 | 6.8e-6 | Table 7, BIRD dev; Table S5, BIRD dev |
|  | fedavg 2 | k2 3 | +3.52 | 135 | 81 | 2.9e-4 | +2.94 | 0.0017 | text |
|  | fedavg 3 | k2 3 | +2.54 | 125 | 86 | 0.0087 | +1.83 | 0.05 | Table 4, BIRD dev |
|  | central 3 | k2 4 | +5.47 | 167 | 83 | 1.2e-7 |  |  | Table S5, BIRD dev |
|  | fedavg 1 | k2 4 | +9.91 | 228 | 76 | 8.4e-19 | +8.60 | 3.0e-16 | Table S4, BIRD dev |
|  | fedavg 2 | k2 4 | +6.06 | 157 | 64 | 3.4e-10 | +5.48 | 4.5e-9 | Table S4, BIRD dev |
|  | fedavg 3 | k2 4 | +5.08 | 141 | 63 | 4.9e-8 | +4.37 | 1.2e-6 | Table S4, BIRD dev |
|  | fedavg 4 | k2 4 | +6.19 | 153 | 58 | 4.6e-11 | +4.89 | 4.2e-8 | Table 2, BIRD dev; Table 4; Table S (seeds); Table S4, BIRD dev; Table S5, BIRD dev; Table of the execution filter, BIRD dev; text |
|  | fedavg 5 | k2 4 | +5.80 | 150 | 61 | 7.8e-10 |  |  | Table S4, BIRD dev; text |
|  | fedprox 4 | k2 4 | +6.00 | 155 | 63 | 3.9e-10 |  |  | Table S5, BIRD dev |
|  | k2 3 | k2 4 | +2.54 | 73 | 34 | 2.1e-4 | +2.54 | 2.4e-4 | Table S4, BIRD dev |
|  | k0 4 | k2 4 | +3.06 | 136 | 89 | 0.0021 | +3.72 | 1.5e-4 | text |
|  | rft 4 | k2 4 | +3.52 | 114 | 60 | 5.2e-5 | +3.39 | 9.0e-5 | Table 7, BIRD dev; text |
|  | fedavg 4 | k0 4 | +3.13 | 163 | 115 | 0.0047 | +1.17 | 0.29 | text |
|  | k2 4 | k0 4 | -3.06 | 89 | 136 | 0.0021 | -3.72 | 1.5e-4 | Table 7, BIRD dev |
|  | feddpo 4 | fixed 4 | +0.65 | 83 | 73 | 0.47 | +1.44 | 0.10 | text |
|  | k2 4 | fixed 4 | -2.61 | 45 | 85 | 5.7e-4 | -2.54 | 6.2e-4 | Table 7, BIRD dev |
|  | feddpo 4 | nonll 4 | +2.61 | 109 | 69 | 0.0033 |  |  | text |
|  | k2 4 | nonll 4 | -0.65 | 55 | 65 | 0.41 |  |  | Table 7, BIRD dev |
|  | k2 3 | rft 3 | -1.83 | 87 | 115 | 0.057 | -1.70 | 0.062 | Table 4, BIRD dev |
|  | fedavg 4 | rft 4 | +2.67 | 94 | 53 | 9.1e-4 | +1.50 | 0.069 | text |
|  | fedavgp 4 | rft 4 | +2.15 | 93 | 60 | 0.0095 | +1.37 | 0.12 | Table 7, BIRD dev |
|  | fedavg 3 | fedavgp 3 | -0.52 | 38 | 46 | 0.45 | -0.26 | 0.74 | text |
|  | k2 3 | fedavgp 3 | -3.06 | 81 | 128 | 0.0014 | -2.09 | 0.023 | Table 4, BIRD dev |
|  | fedavg 4 | fedavgp 4 | +0.52 | 57 | 49 | 0.50 | +0.13 | 0.92 | text |
|  | k2 4 | pooled 4 | -0.65 | 101 | 111 | 0.54 |  |  | Table 7, BIRD dev |
|  | k2 3 | reaggq 3 | +0.00 | 10 | 10 | 1.00 | +0.26 | 0.48 | Table 7, BIRD dev; Table of server weights (Supplementary), BIRD dev |
|  | k2 3 | reagge 3 | -0.20 | 27 | 30 | 0.79 | -0.13 | 0.89 | Table 7, BIRD dev; Table of server weights (Supplementary), BIRD dev |
|  | fedavg_iid 4 | k2_iid 4 | +5.87 | 160 | 70 | 2.8e-9 |  |  | Table 4 |
|  | fedavg_a05 4 | k2_a05 4 | +4.57 | 141 | 71 | 1.7e-6 |  |  | Table 4 |
|  | fedavg_a05k10 4 | k2_a05k10 4 | +5.28 | 159 | 78 | 1.6e-7 |  |  | Table 4 |
|  | k0 1 | k0gold 1 | -2.61 | 86 | 126 | 0.0073 | -2.15 | 0.024 | text |
| seed 1 | fedavg 4 | k2 4 | +4.18 | 136 | 72 | 1.1e-5 |  |  | Table 2, BIRD dev; Table S (seeds); Table S5, BIRD dev; text |
| seed 2 | fedavg 4 | k2 4 | +4.69 | 151 | 79 | 2.4e-6 |  |  | Table 2, BIRD dev; Table S (seeds); Table S5, BIRD dev; text |

### Spider test

| Model, seed | a | b | Δ EX | Chỉ b | Chỉ a | p | Δ TS | p TS | Dùng ở |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
|  | fedavg 4 | base 0 | -6.66 | 92 | 235 | 1.4e-15 | -8.34 | 2.4e-22 | Table 2, Spider test |
|  | fedavg 4 | central 3 | +0.32 | 113 | 106 | 0.69 | +1.02 | 0.17 | Table 2, Spider test; Table 7, Spider test |
|  | fedavg 2 | fedavg 3 | +0.61 | 61 | 48 | 0.25 | +0.94 | 0.082 | text |
|  | k2 3 | feddpo 3 | -3.87 | 62 | 145 | 7.6e-9 | -4.10 | 2.3e-9 | Table 4, Spider test |
|  | fedavg 4 | feddpo 4 | -1.40 | 146 | 176 | 0.11 | -3.54 | 3.6e-5 | Table 2, Spider test |
|  | k2 4 | feddpo 4 | -4.89 | 61 | 166 | 2.1e-12 | -5.59 | 1.7e-15 | Table 7, Spider test; Table S5, Spider test |
|  | fedavg 2 | k2 3 | +3.36 | 146 | 74 | 1.4e-6 | +2.10 | 0.0025 | text |
|  | fedavg 3 | k2 3 | +2.75 | 134 | 75 | 5.4e-5 | +1.16 | 0.085 | Table 4, Spider test |
|  | k0 3 | k2 3 | -0.23 | 119 | 124 | 0.80 | +1.58 | 0.047 | text |
|  | central 3 | k2 4 | +3.17 | 161 | 93 | 2.4e-5 | +1.03 | 0.20 | Table S5, Spider test |
|  | fedavg 1 | k2 4 | +5.77 | 196 | 72 | 1.9e-14 | +4.99 | 1.9e-11 | Table S4, Spider test |
|  | fedavg 2 | k2 4 | +4.10 | 152 | 64 | 1.9e-9 | +2.94 | 7.6e-6 | Table S4, Spider test |
|  | fedavg 3 | k2 4 | +3.49 | 142 | 67 | 2.3e-7 | +2.00 | 0.0019 | Table S4, Spider test |
|  | fedavg 4 | k2 4 | +3.49 | 150 | 75 | 6.4e-7 | +2.05 | 0.0022 | Table 2, Spider test; Table 3; Table S4, Spider test; Table S5, Spider test; Table of the execution filter, Spider test |
|  | fedavg 5 | k2 4 | +4.28 | 165 | 73 | 2.3e-9 | +2.70 | 1.2e-4 | Table S4, Spider test; text |
|  | k2 3 | k2 4 | +0.74 | 48 | 32 | 0.093 | +0.84 | 0.079 | Table S4, Spider test |
|  | rft 4 | k2 4 | +1.26 | 94 | 67 | 0.04 |  |  | Table 7, Spider test |
|  | fedavg 4 | k0 4 | +3.31 | 178 | 107 | 3.1e-5 | +0.51 | 0.56 | text |
|  | k2 4 | k0 4 | -0.18 | 116 | 120 | 0.85 | -1.54 | 0.052 | Table 7, Spider test |
|  | fedavg 4 | k3 4 | +3.26 | 146 | 76 | 3.0e-6 | +2.28 | 0.0011 | text |
|  | feddpo 4 | fixed 4 | +4.71 | 154 | 53 | 1.3e-12 | +4.61 | 4.8e-12 | text |
|  | k2 4 | fixed 4 | -0.18 | 54 | 58 | 0.78 | -0.98 | 0.064 | Table 7, Spider test |
|  | feddpo 4 | nonll 4 | +3.54 | 162 | 86 | 1.6e-6 |  |  | text |
|  | k2 4 | nonll 4 | -1.35 | 51 | 80 | 0.014 |  |  | Table 7, Spider test |
|  | k2 3 | rft 3 | -1.59 | 76 | 110 | 0.015 |  |  | Table 4, Spider test |
|  | fedavgp 4 | rft 4 | +1.86 | 109 | 69 | 0.0033 |  |  | Table 7, Spider test |
|  | fedavg 3 | fedavgp 3 | +0.74 | 51 | 35 | 0.11 |  |  | text |
|  | k2 3 | fedavgp 3 | -2.01 | 83 | 126 | 0.0036 |  |  | Table 4, Spider test |
|  | fedavg 4 | fedavgp 4 | +0.37 | 66 | 58 | 0.53 |  |  | text |
|  | k2 4 | pooled 4 | +0.75 | 97 | 81 | 0.26 | +0.37 | 0.62 | Table 7, Spider test |
|  | k2 3 | reaggq 3 | +0.32 | 18 | 11 | 0.26 |  |  | Table 7, Spider test; Table of server weights (Supplementary), Spider test |
|  | k2 3 | reagge 3 | -0.52 | 12 | 23 | 0.09 |  |  | Table 7, Spider test; Table of server weights (Supplementary), Spider test |
| DeepSeek-Coder-1.3B | fedavg 4 | k2 4 | +5.40 | 184 | 68 | 1.6e-13 |  |  | Table 3; Table S5, Spider test |
| Qwen2.5-Coder-0.5B | fedavg 4 | k2 4 | +2.10 | 149 | 104 | 0.0056 |  |  | Table 3; Table S5, Spider test |

### Spider dev

| Model, seed | a | b | Δ EX | Chỉ b | Chỉ a | p | Δ TS | p TS | Dùng ở |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
|  | fedavg 4 | k2 4 | +2.51 | 72 | 46 | 0.021 | +2.42 | 0.027 | Table 3, Spider dev |
|  | k0 4 | k2 4 | +0.39 | 69 | 65 | 0.80 | +3.20 | 0.01 | Table 3, Spider dev |

### Spider-Syn

| Model, seed | a | b | Δ EX | Chỉ b | Chỉ a | p | Δ TS | p TS | Dùng ở |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
|  | fedavg 4 | k2 4 | +3.87 | 86 | 46 | 6.3e-4 | +3.67 | 4.2e-4 | Table 3, Spider-Syn |
|  | k0 4 | k2 4 | +0.87 | 90 | 81 | 0.54 | +4.16 | 0.0014 | Table 3, Spider-Syn |

### Spider-Realistic

| Model, seed | a | b | Δ EX | Chỉ b | Chỉ a | p | Δ TS | p TS | Dùng ở |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
|  | fedavg 4 | k2 4 | +2.75 | 39 | 25 | 0.10 | +3.34 | 0.036 | Table 3, Spider-Realistic |
|  | k0 4 | k2 4 | -0.79 | 32 | 36 | 0.72 | +5.11 | 0.0067 | Table 3, Spider-Realistic |

## 14. Execution filter lúc inference

Sau 4 round, seed 0. Prediction greedy không chạy được (execution error hoặc output bị cắt) thì thay bằng sample đầu tiên chạy được trong các sample của câu hỏi, theo thứ tự sinh; không dùng gold SQL. Chỉ b, Chỉ a, p: method (b) so với FedAvg SFT (a) cùng cách decode; p chưa hiệu chỉnh Holm.

| Set | Row | EX greedy | EX filter | Err greedy | Err filter | Result filter |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| BIRD dev | FedAvg SFT | 42.57 | 46.74 | 268 | 29 | de8d4bdc |
| BIRD dev | FedExec-SQL | 48.76 | 50.59 | 128 | 18 | cfb90638 |
| Spider test | FedAvg SFT | 74.71 | 78.25 | 173 | 26 | 77a936f1 |
| Spider test | FedExec-SQL | 78.20 | 79.69 | 84 | 21 | 4d4f9d37 |

| Set | Decode | Δ | Chỉ b | Chỉ a | p |
| --- | --- | ---: | ---: | ---: | ---: |
| BIRD dev | Greedy | +6.19 | 153 | 58 | 4.6e-11 |
| BIRD dev | Filter | +3.85 | 127 | 68 | 2.9e-5 |
| Spider test | Greedy | +3.49 | 150 | 75 | 6.4e-7 |
| Spider test | Filter | +1.44 | 116 | 85 | 0.034 |
