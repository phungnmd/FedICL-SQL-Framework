# Feedback của mentor cho bản v1 và cách xử lý

Bản v1: `paper/manuscript/build/main.pdf` (19 trang, 2026-12-02).
Tài liệu mentor gửi: `mentor-guideline-feedback/` (1-Outline,
2-Illustration, 3-Problem Formulation, 4-bài IEEE Access làm mẫu văn
phong).

## Đọc feedback này thế nào

Mentor góp ý chủ yếu về **cách trình bày**: bố cục, cách dẫn dắt, mức độ
hình thức. Những phần này nên theo phần lớn.

Mentor **không nắm chi tiết method**. Outline và hình minh họa là khung
chung cho một bài "federated DPO cho Text-to-SQL", nên ở chỗ nào chúng
mô tả method thì cần đối chiếu với method thật trước khi dùng. Những
điểm mentor bỏ sót hoặc mô tả khác:

- Có **warm-up rounds** FedAvg SFT trước các preference rounds. Đây là
  phát hiện thứ hai của bài: bỏ warm-up thì thấp hơn 3.06 EX trên BIRD
  dev và 3.20 TS trên Spider dev.
- Gold SQL **bắt buộc phải có**: label của một sample là so kết quả thực
  thi của nó với kết quả của gold SQL.
- NLL term nằm trên **sample đúng do model tự sinh**, không phải trên
  gold SQL. Gọi là "SFT" sẽ gây hiểu nhầm.
- Reference model là **global model của round** (θ^{t-1}), đổi mỗi
  round. Pairs cũng được xây lại mỗi round.
- Server aggregate theo **số pair** trong preference round, theo số câu
  hỏi trong warm-up round.
- Method **tăng** GPU time ở client (+27% BIRD, +12% Spider), còn
  communication thì không đổi. Method không giảm overhead.

## Phần nên làm

| # | Feedback | Hiện trạng v1 | Việc cần làm |
|---|---|---|---|
| 1 | Intro có Motivation, Challenges, Gaps, Objectives, Contributions | Intro ~850 từ, đi thẳng vào "neither federated SFT nor FedDPO executes..."; chưa nêu gap thành một đoạn rõ | Thêm một đoạn challenges/gap. Gộp 4 challenges + 4 gaps + 5 objectives thành 1 đến 2 đoạn văn rồi đến contributions. Không viết bốn list lặp ý nhau |
| 2 | Related work có 5 mục (2.1 đến 2.5) | 3 mục, ~850 từ; thiếu execution-guided decoding (Wang et al. 2018), RLHF (Ouyang et al. 2022), các parser kinh điển (RAT-SQL, PICARD), non-IID FL | Mở rộng thành 2.1 Text-to-SQL, 2.2 Execution-guided learning, 2.3 Federated LLM fine-tuning, 2.4 Preference optimization, 2.5 Positioning (dùng lại Table 1) |
| 3 | Method chia 3.1 đến 3.9 theo từng bước | 4 mục gộp | Tách theo pipeline, khớp với Fig. 2: initialization (warm-up), sampling, execution labeling, pair construction, local objective, aggregation, algorithm |
| 4 | 3.9 Training Algorithm trong bài chính | Algorithm nằm ở Supplementary (S1) | Đưa vào bài chính |
| 5 | Problem formulation có objective toàn cục θ* = argmin Σ p_k L_k(θ) | Formulation trộn với FedAvg SFT, chưa có objective chung | Viết lại theo khung của mentor, đã sửa ở mục "Problem formulation" dưới đây |
| 6 | Results theo 4 RQ | Results theo chủ đề; nội dung đã trả lời đủ 4 RQ | Gắn nhãn RQ; RQ3 viết lại (xem phần không nên làm); trong v2, đo chi phí là RQ4. Không cần chạy thêm |
| 7 | Abstract 150 đến 250 từ | ~290 từ, hơn 10 con số | CMC yêu cầu 200 đến 400 từ cho research article, nên giữ trong khoảng 200 đến 300 từ, không xuống dưới 200. Rút còn 2 đến 3 số chính (gain trên BIRD dev và Spider test so với FedAvg SFT), đặt cuối abstract như các bài CMC |
| 8 | Conclusion có limitations và extensions | Discussion đã có một đoạn về phạm vi (gold SQL, số client, không có DP) | Một đoạn ngắn về phạm vi và future work trong Discussion: cần gold SQL và database chạy được; benchmark SQLite, label so kết quả trên một database như EX; tối đa 10 client tham gia mọi round; data isolation, chưa có DP (`CLAIMS.md`, mục 5) |
| 9 | Văn phong bài 4: Preliminaries trước Method, hình overview, từng bước có phương trình, roadmap cuối Intro | Không có Preliminaries, không có roadmap; văn dồn nhiều số | Thêm mục Preliminaries (FedAvg + LoRA, DPO), thêm đoạn roadmap, viết giải thích hơn |

## Phần không nên làm hoặc phải sửa trước khi dùng

| Feedback | Vì sao không dùng nguyên văn | Thay bằng |
|---|---|---|
| Formulation: y là gold SQL "if available" | Không có gold SQL thì không label được | Gold SQL là bắt buộc |
| E_k = Execute(·, DB_k), mỗi client một database | Mỗi client giữ nhiều database (client BIRD có nhiều DB) | Execute(·, d) với d thuộc tập database của client k |
| θ* = argmin Σ p_k L_k với p_k và L_k cố định | p_k đổi giữa warm-up và preference round; L_k phụ thuộc θ^{t-1} và các sample của round. Viết như một objective cố định là sai với method | Giữ objective chung làm khung, rồi định nghĩa L_k^t và p_k^t theo từng loại round |
| RQ3: "overhead **giảm** bao nhiêu nhờ LoRA" | Method tăng GPU time; LoRA thì mọi baseline cũng dùng, không phải đóng góp của bài | RQ3: "Method tốn thêm bao nhiêu so với FedAvg SFT về tính toán và communication?" Kèm kích thước adapter so với full model (tính được, không cần chạy) |
| Objective: "Reduce communication and computational overhead through PEFT" | Như trên | Bỏ khỏi objectives; LoRA để ở setup |
| Gap: "naive aggregation không xử lý preference distribution khác nhau giữa client" | Method chỉ dùng FedAvg theo số pair, không giải vấn đề này. Nêu gap mà không giải thì reviewer sẽ hỏi ngay | Bỏ khỏi gaps; đưa vào future work |
| Contribution 4: "communication efficiency" | Communication không đổi so với FedAvg SFT, không phải hiệu quả hơn | "Evaluation of accuracy, robustness across client partitions and models, and cost" |
| Hình minh họa của mentor | Thiếu warm-up rounds; ghi "DPO + SFT"; một ô dùng dấu tick cho kết quả sai | Giữ Fig. 1 và Fig. 2 của v1, vì chúng đúng với method và đã có ví dụ end-to-end |
| 5 limitations + 6 extensions | Vài mục không liên quan (multi-agent, federated RL); list dài làm loãng phần kết | Chọn như ở mục 8 bên trên |
| Bài 4: giải thích ReLU, MLP | Kiến thức nền, reviewer sẽ thấy thừa | Preliminaries chỉ gồm phần bài thật sự dùng: FedAvg + LoRA, DPO |

## Đối chiếu với yêu cầu của CMC

Nguồn: trang hướng dẫn tác giả của CMC
(<https://www.techscience.com/cmc/info/auth_instru>, đọc 2026-12-03) và
7 bài CMC trong `JOURNAL_BAR.md`.

| Góp ý của mentor | CMC | Kết luận |
|---|---|---|
| Abstract 150 đến 250 từ | Research article: 200 đến 400 từ, một đoạn, không trích dẫn | Lệch một phần: chỉ 200 đến 250 là hợp cả hai |
| Bố cục Intro, Related, Method, Setup and Results, Conclusion | Cấu trúc IMRaD là khuyến nghị, không bắt buộc | Phù hợp |
| 4 contributions cuối Intro | Bài CMC có 3 đến 5 bullet | Phù hợp |
| Related work 5 mục, khoảng 25 ý | Bài CMC có 400 đến 1,200 từ related work; trang hướng dẫn yêu cầu "as concise as possible" | Dùng khung 5 mục nhưng giữ dưới khoảng 1,200 từ; không viết đủ cả 25 ý |
| RQ2 heterogeneity, RQ3 chi phí | Mọi bài federated trên CMC đều đổi số client hoặc α và báo chi phí hoặc communication | Phù hợp về chủ đề (RQ3 vẫn phải đổi chữ "giảm") |
| Research questions, Preliminaries, algorithm trong bài chính | Không quy định; algorithm phải editable, LaTeX đáp ứng | Tự chọn, không vướng |
| Limitations trong Conclusion | Không yêu cầu mục limitations; bài CMC đặt limitations trong discussion hoặc future work | Phù hợp, giữ ngắn |
| Outline không có phần cuối bài | Bắt buộc 6 mục: Acknowledgement, Funding, Author Contributions, Availability of Data and Materials, Ethics Approval, Conflicts of Interest; cộng khai báo dùng công cụ AI nếu có | Outline thiếu; giữ `90_statements_cmc.tex` của v1 |
| Hình minh họa của mentor | Hình giải thích làm bằng công cụ AI phải ghi tên công cụ và version trong caption và khai báo ở Acknowledgement | Nếu hình được tạo bằng công cụ sinh ảnh thì đây thêm một lý do để giữ hình của v1 (vẽ bằng SVG) |
| Bài mẫu số 4 (IEEE Access) | Tham khảo văn phong; định dạng theo template TSP, trích dẫn Vancouver | Chỉ mượn cách dẫn dắt, không mượn định dạng |
| Bài dài thêm khoảng 4 đến 6 trang | Không giới hạn trang; phí gồm 15 trang, 100 USD mỗi trang thêm; bài federated trên CMC dài 18 đến 23 trang | Chấp nhận được, nhưng mỗi phần thêm phải có lý do |

## Problem formulation (bản sửa)

- K clients. Client k giữ D_k = {(q_i, d_i, y_i*)}, i = 1..n_k: q là câu
  hỏi, d là database (schema và dữ liệu) thuộc tập database của client
  k, y* là gold SQL. Không phần nào rời client.
- Môi trường thực thi: exec(y, d) chỉ chạy được tại client giữ d.
- Execution label của sample y: c(y) = 1 nếu exec(y, d) = exec(y*, d),
  bằng 0 nếu ngược lại (kể cả lỗi thực thi và timeout).
- Model π_θ: base model frozen cộng LoRA adapter θ. Chỉ θ được train,
  gửi đi và aggregate.
- Objective chung: θ* = argmin_θ Σ_k p_k L_k(θ).
  - Warm-up round: L_k = NLL trên gold SQL, p_k = n_k / Σ n_j.
  - Preference round t: L_k^t(θ; θ^{t-1}) = DPO + λ NLL trên các pair
    P_k^t xây từ sample của θ^{t-1}, p_k^t = |P_k^t| / Σ |P_j^t|.

Ký hiệu giữ như v1 (q là câu hỏi, x là prompt) để khớp Eq. (1) đến (4).

## RQ cho v2

Thứ tự RQ đổi so với outline của mentor: components (RQ3) đứng ngay sau breadth, cost (RQ4) đứng cuối. Bản chính thức nằm ở `paper/manuscript/OUTLINE.md`.

| RQ | Câu hỏi | Trả lời bằng |
|---|---|---|
| RQ1 | Train trên execution label tại client có tăng EX so với FedAvg SFT và FedDPO ở cùng số round không? | Table 2, Fig. 3, Fig. 4; TS trên Spider dev (Table 5) |
| RQ2 | Gain có giữ được khi đổi client partition (IID, α = 0.5 với 5 và 10 client) và đổi model không? | Table 4 |
| RQ3 | Mỗi thành phần đóng góp gì: warm-up, DPO term, NLL term, renewed pairs và reference, trọng số aggregation, aggregation so với chạy ở một site? | Table 3; TS khi bỏ warm-up (Table 5) |
| RQ4 | Method tốn thêm bao nhiêu so với FedAvg SFT về tính toán và communication? | Table 6 (cost, đưa lại vào bài chính) |

## Cấu trúc v2

Bản chính thức, kèm floats và claims của từng section: `paper/manuscript/OUTLINE.md`.

1. Introduction: motivation, challenges/gap, method, kết quả chính, 3
   đến 4 contributions, roadmap
2. Related Work: 2.1 đến 2.5 như trên
3. Preliminaries: problem formulation, FedAvg + LoRA, DPO
4. Method: overview (Fig. 2), initialization (warm-up), sampling,
   execution labeling, pair construction, local objective, aggregation,
   algorithm
5. Experimental Setup: RQ1 đến RQ4, datasets và partition, baselines,
   metrics, implementation
6. Results theo RQ
7. Discussion (có limitations ngắn)
8. Conclusion

Bài sẽ dài khoảng 23 đến 25 trang, so với 19 trang của v1. Phí CMC đã
gồm 15 trang, mỗi trang thêm 100 USD. Các bài federated đăng trên CMC
dài 18 đến 23 trang.

## Nên phản hồi mentor

Gửi mentor ngắn gọn ba điểm sau trước khi viết lại, vì đó là chỗ outline
mô tả method khác với method thật:

1. Gold SQL bắt buộc, vì label dựa vào kết quả của gold SQL.
2. Method tăng chi phí tính toán ở client, không giảm overhead; RQ3 đổi
   thành đo chi phí thêm.
3. Method có warm-up rounds trước preference rounds, và warm-up là một
   kết quả chính, nên hình minh họa cần có bước này.
