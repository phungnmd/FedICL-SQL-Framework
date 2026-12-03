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
| 5 | Problem formulation có objective toàn cục θ* = argmin Σ p_k L_k(θ) | Formulation trộn với FedAvg SFT, chưa có objective chung | Viết lại theo khung của mentor, bản đã sửa ở `OUTLINE.md`, mục Problem formulation |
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

## Bản v2

Cấu trúc, problem formulation đã sửa, bốn RQ và danh sách floats nằm ở
`paper/manuscript/OUTLINE.md`. Thứ tự RQ khác outline của mentor:
components là RQ3, cost là RQ4.

## Nên phản hồi mentor

Gửi mentor ngắn gọn ba điểm sau trước khi viết lại, vì đó là chỗ outline
mô tả method khác với method thật:

1. Gold SQL bắt buộc, vì label dựa vào kết quả của gold SQL.
2. Method tăng chi phí tính toán ở client, không giảm overhead; RQ3 đổi
   thành đo chi phí thêm.
3. Method có warm-up rounds trước preference rounds, và warm-up là một
   kết quả chính, nên hình minh họa cần có bước này.

## Cho email report tới thầy

Trạng thái (2026-12-04): chưa gửi. Gửi cùng email report tới, trước khi
viết v2. Ba điểm ở mục trên, cộng những chỗ outline v2 khác outline của
thầy và lý do:

| Outline của thầy | Outline v2 | Lý do, một câu cho email |
|---|---|---|
| 4 contributions | 3: nguồn supervision (execution ở client), framework FedExec-SQL, bằng chứng thực nghiệm | Contribution 2 và 3 của thầy (pair construction, local DPO cộng aggregation) là các bước của một framework; communication không đổi so với FedAvg SFT nên không thành contribution |
| θ* = argmin Σ p_k L_k | θ* = argmax EX trên database chưa dùng để train; training objective F^t viết theo round | p_k và L_k đổi giữa warm-up và preference round, và phụ thuộc global model của round; label của một sample chính là EX của nó trên database train |
| y là gold SQL "if available"; một database mỗi client | Gold SQL bắt buộc; mỗi client giữ nhiều database | Không có gold SQL thì không label được |
| Problem formulation trong Methodology | Section Preliminaries riêng: formulation, FedAvg với LoRA, DPO | Theo văn phong bài mẫu số 4; Method chỉ còn các bước của framework |
| RQ3 cost "giảm bao nhiêu", RQ4 components | RQ3 components, RQ4 chi phí thêm | GPU time ở client tăng 27% (BIRD) và 12% (Spider); communication bằng FedAvg SFT |
| RQ2 heterogeneity | RQ2 gồm partition (IID, alpha 0.1, alpha 0.5 với 5 và 10 client), khác biệt giữa client về phần execution label được, đổi trọng số average; thêm model và tập Spider khác | Method không có cơ chế riêng cho heterogeneity; bài cho thấy gain giữ dưới non-IID và FedAvg theo số pair là đủ |
| Gap "naive aggregation" | Bỏ khỏi gap; thành future work | Method không giải vấn đề này |
| Hình minh họa của thầy | Giữ Fig. 1 và Fig. 2 của v1 | Hình của thầy thiếu warm-up, ghi "DPO + SFT", và đánh dấu tick cho kết quả sai |
| 5 limitations, 6 extensions | Một đoạn phạm vi và future work trong Discussion | Chỉ giữ những mục liên quan đến bài |
