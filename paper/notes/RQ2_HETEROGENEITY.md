# RQ2: các bài federated dựng và viết phần heterogeneity thế nào

Note cho 4.6.2. RQ2, lời hiện dùng (owner, 2026-12-11): "How effective
is the proposed framework when clients hold heterogeneous, non-IID
database distributions?" Lời gốc của thầy: "... in handling
heterogeneous clients with non-IID database distributions?" (mục 2a).
Nguồn: bốn note trong
`research_notes/Non IID trong federated LLM/` và report
`reports/Non IID trong federated LLM.md` (scan 2026-12-11, bốn subagent
Opus, khoảng 45 bài), cộng `LITERATURE.md` mục 1.24 (scan 2026-12-10).
Số của mình lấy từ `paper/manuscript/generated/results.md` (mục 3, 6, 9).

## 1. Mình đang đứng ở đâu

BIRD dev, sau 4 round:

| Partition | FedAvg SFT | Method | Δ |
|---|---:|---:|---:|
| IID, 5 client | 42.50 | 48.37 | +5.87 |
| α 0.5, 5 client | 44.65 | 49.22 | +4.57 |
| α 0.1, 5 client (3 seed) | 42.57 / 44.65 / 43.68 | 48.76 / 48.83 / 48.37 | +6.19 / +4.18 / +4.69 |
| α 0.5, 10 client | 41.46 | 46.74 | +5.28 |

- Skew theo độ khó database không làm FedAvg SFT giảm: IID 42.50 nằm
  dưới cả ba seed của α 0.1.
- Thứ làm giảm là số client: từ 5 lên 10 client, FedAvg SFT -3.19,
  method -2.48. Mức giảm của FedAvg SFT chỉ khoảng 1.5 lần biên độ seed
  (2.08); của method khoảng 5 lần (biên độ 0.46).
- McNemar (2026-12-11, tính trong session từ prediction đã commit, chưa
  là số generated): FedAvg SFT IID so với α 0.1 +0.07, p 1; method cùng
  cặp +0.39, p 0.67. FedAvg SFT 5 so với 10 client -3.19, p 4.5e-5;
  method -2.48, p 0.004. Lưu ý khi đọc: FedAvg SFT IID so với α 0.5
  (5 client) là +2.15 với p 0.008, nên một test giữa hai line train
  riêng cũng qua ở cỡ chênh lệch giữa các lần chạy.
- Server learning rate 1.5 và 2 làm EX của method giảm ở cả sáu hàng,
  và làm FedAvg SFT 10 client tăng (41.46 lên 42.24 và 43.22, p 0.081
  và 0.0011). Với server step 2, FedAvg SFT 10 client chỉ còn thấp hơn
  5 client 1.43 (p 0.076); method so với hàng đó hơn 3.52 (p 0.0006).
  Average trong product space không đổi hàng nào (`LAB_LOG.md`,
  2026-12-11).

## 2. Họ có RQ không

Đa số không. Trong khoảng 45 bài đọc, heterogeneity hầu như là một
subsection trong phần thực nghiệm, không phải một RQ có đánh số. Các
bài có câu hỏi:

| Bài | Câu hỏi về heterogeneity | Trả lời ở đâu |
|---|---|---|
| Program repair (arXiv 2412.01072; ACM TOSEM 35(3), 2026, DOI 10.1145/3733599) | RQ2 "How do data distributions in federated learning environments affect the repairing capabilities of LLMs?" (RQ1: FL có giúp không; RQ3: so các thuật toán FL) | 5.2 "RQ2: Impact of data heterogeneity", Tables 4 đến 7, Findings 4 đến 6 |
| FedAgent (NeurIPS 2026, poster; trang `neurips.cc/virtual/2026/poster/152469` đọc lại trực tiếp 2026-12-11; PDF không ghi venue và BibTeX trên project page vẫn ghi arXiv preprint) | Câu ở Introduction: "(Q2) Is FedAgent robust when clients are heterogeneous?" (Q1: uniform split có bằng centralized không) | 5.2 "Impact of Task-Level Heterogeneity", 5.3 "Impact of Environment-Level Heterogeneity" |
| FedSTIP-Tuning (Applied Sciences 2026, đọc qua tóm tắt) | RQ đánh số trong tiêu đề subsection, ví dụ "6.2.5 Client-Scale System Behavior (RQ4)" | mỗi RQ một subsection |
| Code translation (arXiv 2501.05724) | RQ1 đến RQ3 so local, federated, centralized; không có RQ riêng về skew | |

Các bài còn lại (FedSA-LoRA, FedPETuning, FedKSeed, FFA-LoRA, FedDPA,
FS-LLM, FedLLM-Bench, FL4SP...) đặt phần này thành "Impact/Effect of
Data Heterogeneity" hoặc "Effect of Number of Clients". Bài các CMC đã
biết (FedCO, FedCW, UDAP) cũng vậy, không có RQ.

Với mình: câu hỏi nêu ở Introduction (4.1), section 4.6.2 trả lời,
như program repair và FedAgent.

## 2a. RQ2 đổi lời (tiền lệ: bài program repair trên ACM TOSEM; FedAgent ở NeurIPS 2026)

So câu hỏi:

| | Câu hỏi | Hỏi về |
|---|---|---|
| Lời gốc của thầy | "How effective is the proposed framework in handling heterogeneous clients with non-IID database distributions?" | framework, và ngụ ý nó có phần xử lý non-IID |
| FedAgent, Q2 | "Is FedAgent robust when clients are heterogeneous?" | framework có còn hiệu quả khi client khác nhau |
| Program repair, RQ2 | "How do data distributions in federated learning environments affect the repairing capabilities of LLMs?" | FL nói chung, không gắn một method (bài là empirical study) |
| Lời mới | "How effective is the proposed framework when clients hold heterogeneous, non-IID database distributions?" | như FedAgent: framework có còn hiệu quả khi client giữ database khác nhau |

Vì sao đổi: "handling" ngụ ý method có một thành phần xử lý
heterogeneity. Method không có; skew đã dựng không làm FedAvg SFT giảm,
và số client làm cả hai method giảm. Lời mới giữ ý của thầy (framework
hiệu quả tới đâu với client non-IID về database) và bỏ phần ngụ ý đó.
Quyết định của owner, 2026-12-11; cần báo thầy.

Câu trả lời theo dạng FedAgent:

1. Mốc: method so với FedAvg SFT, centralized SFT và local SFT ở
   partition IID (FedAgent 5.1: uniform split so với centralized và
   local).
2. Đổi một trục mỗi lần: skew độ khó (IID, α 0.5, α 0.1, cùng 5 client),
   rồi số client (5 và 10, cùng α 0.5). Gain giữ ở mọi hàng (4.57 đến
   6.19).
3. Vì sao skew độ khó không làm hại: schema, câu hỏi, evidence nằm
   trong prompt, executor và label chung cho mọi client (lập luận
   mixture của FedAgent, Theorem 1), và start pre-trained (Nguyen,
   Chen, Weller).
4. Số client: gain giữ ở 10 client (5.28). Cả hai method thấp hơn ở 10
   client; bài nêu số của Table 4 và không nêu nguyên nhân (một seed;
   server step 2 lấy lại khoảng một nửa mức giảm của FedAvg SFT, nên
   "ít data hơn mỗi client" không phải lời giải thích duy nhất).
5. Theo client và client update: local SFT dưới model chung ở mọi
   client; ở preference round đầu cosine giữa client update gần như
   nhau ở mọi partition (0.27 đến 0.35 qua chín setup, kể cả IID; FedAvg
   SFT cùng round 0.01). Đây là số đo, không gọi là cơ chế (limit của
   D5).

Câu trả lời không nói method "handles", "overcomes" hay "is robust to"
non-IID; nó nêu số.

## 3. Họ setup thế nào

| Cách dựng | Bài | Baseline có giảm không |
|---|---|---|
| Dirichlet theo label hoặc topic, cột IID rồi α nhẹ đến nặng | FedSA-LoRA (IID, Dir 1, Dir 0.5), FedPETuning (α 0.1, 1, 10), FedKSeed (α 0.5, 5) | Phẳng với LoRA generative; chỉ giảm khi label skew mạnh trên classifier nhỏ |
| Dirichlet theo đặc trưng của task, giữ mixture toàn cục cố định | Program repair (coding style, complexity, embedding; IID, 0.1, 0.01, extreme), FedAgent (task type, pool size, hardness) | Phẳng: "negligible", "within this training-noise floor" |
| Mỗi client một dataset, task hoặc ngôn ngữ | FL4SP (8 dataset Text-to-SQL), FS-LLM (ngôn ngữ lập trình), FedDPA (task Flan), Weller (ngôn ngữ) | Ít, trừ FL4SP: client 78 đến 120 row trên T5-base thì sụp (MacroAvg 40.03 so với centralized 70.32) |
| Số client, tổng data cố định | RoLoRA (3, 20, 50), FedSA-LoRA, FedVPA-GP (10, 50, 100) | Có, rõ: RoLoRA 88.20 / 78.90 / 70.72 |
| Môi trường trả lời khác nhau cho cùng input | FedAgent environment-level | Có, sụp ở một biến thể |

Mốc so sánh hay dùng: IID (bài sweep α), centralized và local (bài có
split tự nhiên). Partition của mình đã có cả ba.

Trình tự trong bài dựng kỹ nhất (FedAgent): kết quả ở split đều so với
centralized và local, rồi hình thành phần client ở hai đầu skew, rồi
đổi một trục mỗi lần, rồi số đo cơ chế. FL4SP và FedPETuning cũng mô tả
client (bảng thống kê, hình phân phối) trước khi đưa kết quả.

## 4. Có hướng nào từ họ cho mình không

Không có hướng nào hứa hẹn thêm một hiệu ứng mới cho method.

- Aggregator: không. Với LLM cộng LoRA, FedAdam, FedYogi, FedAvgM không
  hơn FedAvg (FRLoRA Tables 10 và 11; FedLLM-Bench Table 5). Probe server
  learning rate của mình cùng chiều cho method (cả sáu hàng giảm);
  `product_avg` (R11) đã đọc: 45.70, 46.68, 48.63, 41.20 so với 45.76,
  46.74, 49.22, 41.46. Hướng R8, R9, R11 dừng (owner, 2026-12-11). Một
  điểm lệch: server step 2 nâng FedAvg SFT ở 10 client 1.76 điểm (một
  round average lại, step đọc trên BIRD dev); giữ ở notes, không train
  thành line (owner, 2026-12-11).
- Skew mạnh hơn trên cùng partition: không. Mọi bài dùng model
  pre-trained cộng LoRA đều thấy phẳng; lời giải thích chung là
  pre-trained init (Nguyen et al. và Chen et al., ICLR 2023; Weller et
  al., NAACL 2022), PEFT với ít local step (FedLLM-Bench), và "task nằm
  trong prompt" (FedAgent, Theorem 1). Ở Text-to-SQL, schema, câu hỏi và
  evidence nằm trong prompt, executor và cách label chung cho mọi
  client, nên skew theo database là loại task-level.
- Loại heterogeneity làm hại thật là môi trường khác nhau (ở SQL: khác
  dialect hay engine). Bài chỉ chạy SQLite; outline đã xếp điểm này vào
  Limitations.
- Federation trộn 5 client BIRD cộng 5 client Spider: có tiền lệ dạng
  "mỗi client một dataset" (FL4SP), chưa bài nào trộn hai benchmark này.
  Dự đoán: FedAvg giảm ít, vì client lớn (ít nhất 683 câu hỏi), backbone
  pre-trained, benchmark nhận ra được từ prompt. Thứ nó thêm được: một
  partition tự nhiên, và lần đầu tăng số client mà giữ data mỗi client.
  Rủi ro: tổng data tăng, nên một mức tăng sẽ đọc thành "thêm data".
  Khoảng 1.5 đến 2 ngày GPU (ước tính). Vượt bar của CMC; không đề xuất.
- Cặp 20 client: chỉ kéo dài trục số client đã thấy ở 10 client; không
  đề xuất.

## 5. Họ trình bày thế nào khi baseline không giảm

Câu claim của họ nói về margin của method ở mọi mức skew, không nói
baseline giảm bao nhiêu. Khi baseline phẳng, có bốn cách:

1. Im lặng, chỉ báo margin (FedSA-LoRA, FedKSeed, FFA-LoRA ở mức mild).
2. Nêu ra và giải thích bằng citation: "FedAvg is a robust method in
   this scenario", vì "training from pre-trained model itself benefits
   tackling the issue of data heterogeneity" và PEFT "with a small
   number of local steps" (FedLLM-Bench, cite Nguyen và Chen).
3. Cho thấy partition thật sự khác nhau: FedPETuning vẽ phân phối của
   từng α (Fig. 6); FL4SP Table 1 thống kê từng client.
4. Viết thành một phát hiện, có test: program repair dùng Wilcoxon và
   Cliff's delta, Finding "negligible", "contrary to most previous
   studies regarding federated learning on traditional DL tasks";
   FedAgent dùng noise floor ("within this training-noise floor rather
   than reflecting a systematic penalty").

Cách hợp với mình là 2 cộng 3: nêu quan sát bằng số, đặt seed spread
cạnh hàng IID, cite lời giải thích, và đưa thành phần client vào bảng.
Không dùng "robust", "overcomes" hay lời tự đánh giá kiểu FedSA-LoRA.

## 6. Setup và khung cho 4.6.2

Khung trong `OUTLINE.md` (4.6.2.1 đến 4.6.2.4) đã khớp với cách các bài
làm. Sửa:

| Phần | Việc | Cần run? |
|---|---|---|
| Table 4 | Hàng theo thứ tự IID, α 0.5, α 0.1, rồi đường kẻ, α 0.5 với 10 client; giữ hàng centralized SFT làm mốc. Thêm hai cột thành phần client: số câu hỏi mỗi client (IID 1,432 đến 2,712; α 0.5 k5 1,273 đến 2,830; α 0.1 683 đến 3,059; α 0.5 k10 255 đến 1,541) và % câu hard mỗi client (40 đến 43; 34 đến 55; 25 đến 58; 26 đến 53) | Không, `tools/paper_numbers.py` đã sinh |
| 4.6.2.2, vế skew | FedAvg SFT IID đặt cạnh ba seed của α 0.1. Phần literature (Nguyen, Weller, Luo, FedAgent) không vào bài, giữ ở `REBUTTAL_NOTES.md` (owner, 2026-12-11); xét lại khi R14, R16 và pilot 69 client đã đọc (`OUTLINE.md`, mục 6, Open 3) | Không |
| 4.6.2.2, vế số client | McNemar FedAvg SFT α 0.5 k5 so với k10 significant (p 4.5e-5), nhưng chỉ một seed và khoảng một nửa mức giảm lấy lại được bằng server step 2. Câu đặt trọng tâm vào gain giữ (5.28); mức giảm nêu như số của Table 4, không kèm nguyên nhân (đã vào `OUTLINE.md`, 4.6.2.2) | Không |
| 4.6.2.3, 4.6.2.4 | Giữ như outline. Precedent cho Table 6: cosine giữa client của FedSA-LoRA Fig. 2 | Không |

Việc mở:

- McNemar: đã tính (mục 1). Nếu cần trong `results.md` thì thêm hai
  cặp vào `tools/paper_numbers.py`.
- Bước 5 của câu trả lời ở mục 2a: độ đồng hướng nêu như số đo, không
  gọi là cơ chế (limit của D5: nó không giải thích gain và không phải
  hệ quả của non-IID). Thứ hợp với RQ2 là giá trị gần như nhau ở mọi
  partition (0.27 đến 0.35 qua chín setup, kể cả IID).
- Nguồn đã kiểm trên bản gốc (2026-12-11; fact row AW đến AZ và AH
  trong `paper/manuscript/checks/02_related_rows.md`):
  - Nguyen et al.: bài ICLR 2023 là arXiv 2206.15387 (v3); 2210.08090
    là bản sớm của cùng bài, không cite. Contribution 2 và Table 9
    khớp. Caption Fig. 6 lệch với text thật, nên không câu nào của
    mình dựa vào hình đó.
  - Weller et al. (NAACL 2022, DOI 10.18653/v1/2022.naacl-main.101):
    Table 3 khớp (pretrained 88.1 / 88.3 / 86.7).
  - Luo et al. (program repair): bản tạp chí là ACM TOSEM 35(3), 2026;
    Finding 5 và câu abstract khớp; abstract bản tạp chí giữ finding.
  - FedAgent: NeurIPS 2026 poster. Appendix K.3 chỉ là hình phân phối
    theo client, không có gì bài cần.
  - FedLLM-Bench (NeurIPS 2024 D&B, DOI khớp Crossref): câu trích
    khớp, nhưng nó xếp hạng thuật toán trên một dataset, không có
    partition IID, và hai lý do là phỏng đoán của tác giả. Không dùng.
  - Chen et al. (ICLR 2023): abstract giới hạn ở "visual recognition
    benchmarks". Không dùng.
  - FedSTIP-Tuning (MDPI): câu trích khớp trên trang bài; kết quả
    không đổi theo α là do objective của method, không phải bằng
    chứng về LoRA fine-tuning. Không dùng.
- Đã quyết (owner, 2026-12-11): dừng R8, R9, R11; không chạy line 10
  client với server step, cặp 20 client, hay federation trộn BIRD và
  Spider.
