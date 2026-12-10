# FedExec-SQL v2: Dàn ý bài báo

Bản thảo ngày 9/12/2026: 21 trang, 45 tài liệu tham khảo, 6 bảng, 3 hình, Algorithm 1. Không có Supplementary Materials (code, prompt, partition và cấu hình nằm ở repository). Mô hình chính: Qwen2.5-Coder-1.5B-Instruct, $T = 4$ round, chỉ số chính là EX (%).

## Abstract (~250 từ)
- Bài toán và phương pháp: huấn luyện chung small language model cho Text-to-SQL theo federated learning bằng kết quả thực thi trên database cục bộ của từng client (warm-up bằng FedAvg SFT, sau đó chạy preference round với DPO + NLL, giữ nguyên dung lượng upload).
- Kết quả chính: tăng +5.02 EX trên BIRD dev (trung bình 3 seed) và +3.49 EX trên Spider test so với FedAvg SFT, giảm khoảng một nửa lỗi thực thi, vượt FedDPO và Centralized SFT.

## 1. Introduction
- **Bối cảnh và thách thức:** tổ chức cần chạy Text-to-SQL cục bộ trên mô hình nhỏ (0.5B đến 1.5B), không thể gộp dữ liệu và khác biệt về schema lẫn độ khó câu hỏi giữa các client (client heterogeneity).
- **Hạn chế của FedAvg SFT:** chỉ học từ gold SQL mà không thực thi; gộp gold SQL cho centralized SFT chỉ tăng dưới 1 điểm EX và còn 268/1,534 lỗi thực thi trên BIRD dev.
- **Khoảng trống và ý tưởng (Fig. 1):** các phương pháp execution-guided hiện tập trung ở một site, còn FedDPO dùng tập cặp cố định có sẵn; bài đề xuất tận dụng database cục bộ để gán nhãn và ghép cặp preference trực tiếp tại client.
- **3 đóng góp chính:** (1) nguồn supervision từ kết quả thực thi tại client, (2) lịch huấn luyện federated (warm-up + tạo lại cặp và reference chung mỗi round), (3) đánh giá thực nghiệm trên BIRD và Spider. Cuối mục có đoạn roadmap.

## 2. Related work
- **2.1 Text-to-SQL:** Spider, BIRD; schema linking (RAT-SQL, RESDSQL); fine-tune mô hình mở (CodeS, OmniSQL) và SLM-SQL (tất cả ở một site).
- **2.2 Execution-guided Text-to-SQL:** reranking/verifier lúc inference (LEVER, GradeSQL); tối ưu trực tiếp generator bằng GRPO/execution reward và ExeSQL (tập trung tại một site).
- **2.3 Federated fine-tuning:** FedAvg, non-IID/Dirichlet, FedProx, FedCO; PEFT/LoRA trong FL (OpenFedLLM, LESFT); federated Text-to-SQL bằng SFT trên gold SQL (Zhang et al.).
- **2.4 Preference optimization:** DPO và tạo lại cặp theo vòng lặp (Lanchantin et al., IRPO); execution-labeled preference tại một site (PLUM, CodeLutra, ExCoT, Liu et al.); federated alignment và verifiable RL (FedDPO, FedPDPO, FedBiscuit, PubSwap, Fed-GRPO, FedAgent, Fed-SE).
- **2.5 Positioning (Table 1):** đối chiếu các phương pháp federated theo task, nguồn supervision, cặp preference, hàm mục tiêu và reference model.

## 3. Preliminaries
- **3.1 Problem formulation:** $K$ client giữ bộ $(q, d, y^\star)$ cục bộ; mục tiêu tìm adapter $\theta^\star$ tối đa EX trên database chưa thấy (Eq. 1), tối ưu theo vòng bằng $F^t(\theta) = \sum p_k^t \mathcal{L}_k^t(\theta)$ (Eq. 2).
- **3.2 FedAvg với LoRA:** tổng hợp adapter theo trọng số số mẫu (Eq. 3) và hàm mất mát SFT chuẩn hóa theo độ dài (Eq. 4).
- **3.3 DPO:** hàm mất mát preference đối chiếu với reference model $\pi_{\text{ref}}$ (Eq. 5).

## 4. Method (Fig. 2, Algorithm 1)
- **4.1 Overview & 4.2 Warm-up:** $T = 4$ round gồm $T_w = 2$ round FedAvg SFT để mô hình tạo được sample đúng cho nhiều câu hỏi hơn (trên BIRD train, số câu không có sample đúng giảm từ 4,035 xuống 2,698).
- **4.3 Sampling & 4.4 Execution labeling:** mỗi preference round sinh $N = 10$ sample từ global model $\pi_{\theta^{t-1}}$ (Eq. 6), chạy trên database read-only so với gold result để gán nhãn đúng/sai (Eq. 7–8); bỏ mẫu bị cắt, câu có gold SQL lỗi và database rỗng của Spider.
- **4.5 Pair construction:** với câu hỏi có cả sample đúng và sai, rút $M = 2$ cặp $(y^+, y^-)$ (Eq. 9–10); tạo lại cặp ở mỗi preference round.
- **4.6 Local objective:** cố định reference $\pi_{\text{ref}} = \pi_{\theta^{t-1}}$ chung cho mọi client, tối ưu $L_{\text{DPO}} + \lambda L_{\text{NLL}}$ trên sample đúng ($\beta = 0.1, \lambda = 1$; Eq. 11–12).
- **4.7 Aggregation và communication:** FedAvg theo số câu hỏi (warm-up) hoặc số cặp (preference); mỗi client chỉ upload một LoRA adapter và một số nguyên như FedAvg SFT.

## 5. Experimental setup
- **5.1 Research questions:** RQ1 (EX và lỗi thực thi so với FedAvg SFT, FedDPO), RQ2 (client heterogeneity, base model và các biến thể Spider), RQ3 (ablation từng thành phần), RQ4 (chi phí tính toán và truyền thông).
- **5.2 Datasets và partitions:** BIRD (train/dev) và Spider (train/test, dev, Spider-Syn, Spider-Realistic); chia mỗi database về một client theo Dirichlet độ khó ($\alpha = 0.1, 0.5$; $5$ và $10$ client) và IID.
- **5.3 Baselines:** No training, Local SFT, Centralized SFT, FedAvg SFT (thêm round 5 trên Spider), FedProx SFT, FedDPO (dùng chung cặp và reference từ preference round đầu).
- **5.4 Metrics & 5.5 Implementation:** EX (greedy, timeout 30 s BIRD / 60 s Spider), TS trên ba tập Spider có suite chính thức, exact McNemar test có hiệu chỉnh Holm; Qwen2.5-Coder-1.5B (thêm 0.5B và DeepSeek-Coder-1.3B), LoRA rank 16, 3 seed trên BIRD dev, chạy trên 1 GPU RTX A5000.

## 6. Results
- **6.1 RQ1 (Table 2, Fig. 3):** vượt FedAvg SFT +5.02 EX trung bình 3 seed trên BIRD dev (seed 0: +6.19) và +3.49 trên Spider test; vượt FedDPO (+3.26 và +4.89) và Centralized SFT (+5.47 và +3.17); giảm khoảng một nửa lỗi thực thi (268 xuống 128; 173 xuống 84).
- **6.2 RQ2 (Table 3, Table 4):** giữ mức tăng trên cả 4 partition BIRD (+4.57 đến +6.19), hai mô hình khác (+2.10 với Qwen 0.5B; +5.40 với DeepSeek-Coder 1.3B) và các tập Spider dev/Syn/Realistic (+2.51 đến +3.87 EX; +2.42 đến +3.67 TS).
- **6.3 RQ3 (Table 5):** vẫn vượt SFT khi dùng chung cấu hình preference round (+5.67 BIRD, +3.12 Spider); xác nhận vai trò của warm-up (+3.06 EX trên BIRD; +3.20 đến +5.11 TS trên Spider), preference term (+3.52 BIRD, +1.26 Spider), làm mới cặp/reference (+2.61 BIRD) và NLL term (+0.65 BIRD, +4.71 Spider so với FedDPO cố định); chênh 0.75 điểm so với preference tập trung trên Spider.
- **6.4 RQ4 (Table 6):** giữ nguyên upload 73.9 MB/client/round (so với full model 3,087.4 MB); GPU time tăng 27% trên BIRD và 12% trên Spider, thêm CPU labeling (65.6 phút/client trên BIRD, 1.1 phút trên Spider).

## 7. Discussion
- Giải thích hai vai trò của gold SQL (target ở warm-up, nguồn nhãn ở preference round), lý do warm-up cải thiện TS và tác động giảm lỗi thực thi của preference term.
- Phạm vi và hướng phát triển: cần gold SQL và database chạy được; chỉ đánh giá tiếng Anh/SQLite, tối đa 10 client tham gia mọi round; hướng tiếp gồm partial participation, differential privacy cho adapter upload và aggregation có xét khác biệt giữa cặp của các client.

## 8. Conclusion
- Tóm tắt hiệu quả của FedExec-SQL (vượt FedAvg SFT và Centralized SFT mà không tăng dung lượng upload) và đề xuất kiểm tra truy vấn trên nhiều phiên bản database cục bộ theo nguyên lý test-suite.
