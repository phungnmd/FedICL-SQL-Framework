# FedExec-SQL v2: dàn ý bài

Bản thảo ngày 9/12/2026, 23 trang, kèm Supplementary Materials. Số liệu: Qwen2.5-Coder-1.5B-Instruct, 4 round, EX (%).

## Abstract (khoảng 250 từ)

- Bối cảnh: các tổ chức không chia sẻ được database và câu hỏi đã gán nhãn vẫn train chung được một model Text-to-SQL nhỏ bằng federated fine-tuning.
- Federated SFT chỉ học từ gold SQL, không dùng kết quả thực thi; trong khi client tự kiểm tra được query của model trên database của mình.
- Method: warm-up bằng FedAvg SFT, sau đó mỗi preference round client sample query từ global model, label theo kết quả thực thi so với gold result, ghép pair đúng/sai, train DPO + NLL term. Upload như FedAvg SFT.
- Kết quả: +5.02 EX trên BIRD dev (trung bình 3 seed) và +3.49 trên Spider test so với FedAvg SFT; execution error giảm khoảng một nửa; cao hơn FedDPO; cao hơn cả centralized SFT trên gold SQL gộp.

## 1. Introduction

- Motivation: tổ chức (bệnh viện, ngân hàng) cần model Text-to-SQL chạy tại chỗ; model nhỏ 0.5B đến 1.5B cần fine-tune, nhưng mỗi nơi ít câu hỏi gán nhãn và không gộp được, nên dùng federated Text-to-SQL.
- Hạn chế của FedAvg SFT: loss chỉ dùng gold SQL, model không sinh query, không thực thi gì. Sau 4 round vẫn còn 268/1,534 dự đoán trên BIRD dev không chạy được; gộp gold SQL để train tập trung chỉ thêm chưa tới 1 điểm EX.
- Gap: execution đã được dùng ở centralized (rerank, reward, label pair cho DPO); federated Text-to-SQL mới chỉ có SFT; FedDPO giả định client có sẵn preference dataset và dùng một reference cố định. Chưa có method federated nào train Text-to-SQL bằng execution label tính ở client.
- Ba khó khăn: client không có pair sẵn, phải tự tạo tại chỗ; đầu training nhiều câu hỏi không có sample đúng nên không có pair; giữ pair và reference cố định như FedDPO thì training bám vào một global model cũ.
- Hypothesis: thực thi query của shared model trên database của client cho supervision giúp vượt FedAvg SFT, trong khi client chỉ trao đổi model update.
- Ví dụ minh họa (Fig. 1): câu hỏi BIRD về số trang Wikipedia tiếng Catalan; 10 sample: 8 đúng, 1 lỗi column, 1 dùng COUNT(*) chạy được nhưng trả về 1. Chỉ so kết quả với gold result mới phân biệt được.
- Ý tưởng FedExec-SQL: label tính ở client; warm-up để nhiều câu hỏi có sample đúng; mỗi round client tạo lại pair từ global model vừa nhận và dùng chính model đó làm reference chung. Không tăng upload.
- Ba contributions:
  1. Client-side execution supervision: label chỉ client giữ database mới tính được.
  2. Federated preference rounds: warm-up, rồi mỗi communication round tạo lại pair và reference chung từ global model.
  3. Accuracy và cost: gain so với FedAvg SFT, FedDPO, centralized SFT; giữ được qua cách chia client, base model, tập Spider; upload không đổi, tính toán ở client tăng.
- Roadmap các section.

## 2. Related work

- 2.1 Text-to-SQL: Spider, BIRD; các parser (RAT-SQL, PICARD, RESDSQL), prompting LLM (DIN-SQL), fine-tune model mở (CodeS, OmniSQL, SLM-SQL). Tất cả giả định dữ liệu ở một nơi.
- 2.2 Execution-guided Text-to-SQL: dùng execution lúc inference để chọn query (execution-guided decoding, MBR-EXEC, verifier, reward model); dùng execution làm reward khi train (GRPO, ExeSQL). Đều train tập trung.
- 2.3 Federated fine-tuning: FedAvg, non-IID và Dirichlet partition, FedProx, FedCO; LoRA cho federated LLM (OpenFedLLM, LESFT). Federated Text-to-SQL (Zhang et al.): T5-base, SFT trên gold SQL, đánh giá exact match, không thực thi query.
- 2.4 Preference optimization: RLHF, DPO; tạo lại pair từ model hiện tại tốt hơn offline DPO; iterative RPO thêm NLL term. Ở centralized code/Text-to-SQL: PLUM, CodeLutra (gần nhất với bước local), ExCoT, Liu et al. Ở federated: FedDPO (pair có sẵn, reference cố định, không NLL), các bản personalized, FedBiscuit, federated GRPO (PubSwap, Fed-GRPO), agent (FedAgent, Fed-SE). Không bài nào làm Text-to-SQL với execution ở client.
- 2.5 Positioning: Table 1 so sánh với các method federated gần nhất theo task, supervision, pair, objective, reference model. Bước local giống centralized work; phần mới là federated.

## 3. Preliminaries

- 3.1 Problem formulation: K client, mỗi client giữ tập (câu hỏi, database, gold SQL), có thể nhiều database. Mục tiêu: adapter θ* tối đa EX trên database chưa thấy (Eq. 1). Vì EX không khả vi, mỗi round t train objective F^t = Σ p_k^t L_k^t (Eq. 2), weight và loss định nghĩa theo loại round.
- 3.2 FedAvg với LoRA: server broadcast adapter, client train và upload, server lấy trung bình theo số mẫu; loss SFT là NLL của gold SQL chuẩn hóa theo độ dài.
- 3.3 DPO: loss so likelihood của y+ và y- giữa model đang train và reference model.

## 4. Method

- 4.1 Overview: T = 4 round, Tw = 2 warm-up round; preference round gồm 4 bước Sample, Execute, Pair, Train (Fig. 2). Pair tạo một lần đầu round rồi train, khác GRPO sample liên tục trong lúc train.
- 4.2 Warm-up rounds: FedAvg SFT trên gold SQL để có điểm xuất phát tốt cho sampling. Trên BIRD train, số câu hỏi không có sample đúng giảm từ 4,035 (pretrained) xuống 2,698 sau 2 warm-up round.
- 4.3 Sampling: N = 10 sample mỗi câu hỏi từ global model của round, temperature 1, giữ cả sample trùng.
- 4.4 Execution labeling: thực thi trên database read-only, so với gold result theo rule EX của benchmark; sai gồm execution error và kết quả sai; sample bị cắt và câu hỏi có gold SQL lỗi không được label; loại database Spider chỉ có schema.
- 4.5 Pair construction: câu hỏi đủ điều kiện khi có cả sample đúng và sai; lấy M = 2 pair mỗi câu hỏi; cả hai phía của pair đều do model sinh, gold SQL không làm target. Round đầu: 62.3% câu hỏi BIRD có pair. Tạo lại pair mỗi round, nên câu hỏi trước đó không có pair có thể vào training.
- 4.6 Local objective: reference = global model của round, chung cho mọi client; loss = DPO + λ·NLL trên sample đúng, chuẩn hóa độ dài (β = 0.1, λ = 1). DPO term học tránh lỗi; NLL term giữ likelihood của sample đúng không giảm. Algorithm 1.
- 4.7 Aggregation và communication: FedAvg theo số pair (preference round), theo số câu hỏi (warm-up). Upload một adapter và một số nguyên như FedAvg SFT; mọi dữ liệu, sample, label, pair ở lại client.

## 5. Experimental setup

- 5.1 Bốn research question: RQ1 so với FedAvg SFT và FedDPO, loại lỗi; RQ2 heterogeneity và độ rộng của gain; RQ3 ablation thành phần; RQ4 chi phí.
- 5.2 Dữ liệu và partition: BIRD train (9,428 câu, 69 DB), đánh giá BIRD dev; Spider train (8,659 câu, 146 DB), đánh giá Spider test, thêm Spider dev, Spider-Syn, Spider-Realistic, Spider-DK. Mỗi database thuộc một client; chia non-IID theo độ khó bằng Dirichlet (α = 0.1, 5 client); thêm IID, α = 0.5 với 5 và 10 client.
- 5.3 Baselines: no training, local SFT, centralized SFT, FedAvg SFT, FedProx SFT, FedDPO (dùng đúng pair của preference round đầu, reference cố định, không NLL).
- 5.4 Metrics: EX là chính; test-suite accuracy (TS) trên các tập Spider có suite chính thức; McNemar test với Holm correction.
- 5.5 Implementation: Qwen2.5-Coder-1.5B-Instruct (thêm 0.5B và DeepSeek-Coder-1.3B); prompt theo Qwen2.5-Coder; LoRA rank 16; hyperparameter preference round theo CodeLutra; greedy decoding, không repetition penalty; 3 seed cho so sánh chính trên BIRD; một GPU RTX A5000.

## 6. Results

- 6.1 RQ1, hiệu quả và loại lỗi (Table 2, Fig. 3):
  - Seed 0: 48.76 so với 42.57 (+6.19) trên BIRD dev, 78.20 so với 74.71 (+3.49) trên Spider test; gain ở mọi mức độ khó. Qua 3 seed gain 4.18 đến 6.19, có ý nghĩa ở từng seed; độ lệch chuẩn của FedExec-SQL 0.25 so với 1.04 của FedAvg SFT.
  - Hơn FedDPO 3.26 (BIRD) và 4.89 (Spider); FedProx SFT gần bằng FedAvg SFT.
  - Gộp gold SQL (centralized SFT) chỉ thêm dưới 1 điểm; FedExec-SQL hơn centralized SFT 5.47 và 3.17.
  - Một preference round tăng EX nhiều hơn một round SFT nữa (BIRD: 3.52 so với 0.98).
  - Execution error giảm khoảng một nửa (268 xuống 128; 173 xuống 84; cột cuối của Table 2), chủ yếu là schema-binding error (column gắn sai table/alias): 220 xuống 91, 153 xuống 46.
- 6.2 RQ2, heterogeneity và độ rộng (Table 3, Table 4):
  - Gain giữ trên cả 4 partition BIRD: +4.57 đến +6.19.
  - Mọi client có tỉ lệ sample đúng tăng ở preference round thứ hai; database không có row giới hạn số pair của client.
  - Sau warm-up, update của các client gần như không cùng hướng (cosine ~0.01); preference term nâng lên 0.31 (BIRD) và 0.27 (Spider), NLL riêng chỉ 0.08 và 0.04.
  - Cách đặt weight khi aggregate gần như không ảnh hưởng (tối đa 0.52 điểm).
  - Gain giữ với Qwen 0.5B (+2.10) và DeepSeek-Coder 1.3B (+5.40); trên Spider dev và 3 biến thể, EX +2.51 đến +3.92, TS +2.42 đến +3.67.
- 6.3 RQ3, ablation (Table 5):
  - So với SFT cùng setting của preference round: vẫn +5.67 (BIRD) và +3.12 (Spider).
  - Warm-up: +3.06 EX trên BIRD dev; trên Spider tăng TS 3.20 đến 5.11 dù EX tương đương (không warm-up thì nhiều query chỉ đúng trên đúng database đó).
  - Preference term: +3.52 (BIRD) và +1.26 (Spider) so với chỉ NLL trên sample đúng; giảm execution error.
  - Tạo lại pair và reference mỗi round: +2.61 trên BIRD; NLL term: +0.65; cộng lại đúng khoảng cách 3.26 với FedDPO. Trên Spider, mỗi phần riêng đã lấy lại phần lớn khoảng cách. FedDPO còn nhiều syntax error.
  - Federated so với cùng preference training tập trung trên Spider: chênh dưới 0.75 điểm.
- 6.4 RQ4, chi phí (Table 6): upload không đổi (adapter 73.9 MB so với model 3,087 MB); GPU time ở client tăng 27% (BIRD) và 12% (Spider); thêm thời gian thực thi SQL trên CPU (65.6 phút/client trên BIRD). Trên Spider, FedAvg SFT thêm round thứ 5 tốn GPU hơn mà vẫn thấp hơn 4.28 điểm.

## 7. Discussion

- Kết quả ủng hộ hypothesis; preference term giảm execution error, và sự đồng thuận giữa update của các client gợi ý các sửa lỗi schema-binding học từ database khác nhau cùng hướng nên không bị triệt tiêu khi lấy trung bình.
- Vai trò của gold SQL theo từng giai đoạn: warm-up học cấu trúc query tổng quát; execution label kiểm tra trên dữ liệu thật của client; tạo lại pair giữ training bám lỗi hiện tại của model.
- Nối với kết quả centralized (Zhai et al.); vượt centralized SFT, gần bằng preference training tập trung.
- Phạm vi và future work (một đoạn): cần gold SQL và database chạy được; label so trên một database; tiếng Anh, SQLite, tối đa 10 client tham gia mọi round; privacy là data isolation. Hướng tiếp: partial participation, differential privacy, aggregation thích nghi, so với federated GRPO.

## 8. Conclusion

- Client train shared model bằng kết quả thực thi query trên database của mình: +5.02 (BIRD dev, 3 seed) và +3.49 (Spider test), execution error giảm khoảng một nửa, upload không đổi.
- Bước tiếp theo: label theo nhiều phiên bản database (như test-suite).

## Supplementary Materials

- S1 prompt và chat template; S2 partition; S3 setting training; S4 chi tiết execution labeling và chi phí theo round; S5 kết quả theo round, phân loại lỗi; S6 kiểm định thống kê và bảng theo seed; S7 label tại từng client.
