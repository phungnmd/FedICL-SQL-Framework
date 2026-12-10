# Feedback của mentor cho bản v1 và cách xử lý

> **Bản ghi của một phiên bản cũ.** File này mô tả feedback của advisor cho bản v1 (19 trang, 2026-12-02) và cách xử lý đã chọn lúc đó. Đây là bản ghi, không cập nhật theo bài: các nhận định về bài trong file (số trang, section, bảng, Supplementary, câu trích) có thể không còn đúng. Trạng thái hiện tại của bài: `paper/manuscript/OUTLINE.md`, mục 1.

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

Trạng thái (2026-12-09, cập nhật buổi chiều): bản nháp, chưa gửi. Gửi kèm
`main.pdf` (bài chính, 24 trang) và `supplement.pdf` (11
trang) trong `paper/manuscript/build/`. Số lấy từ
`paper/manuscript/generated/results.md`, `CLAIMS.md` và
`REBUTTAL_NOTES.md` (C28). Trước khi gửi: điền tên; cập nhật mục 2 của
phần "xin ý kiến" khi seed 2 về, và mục 3 khi round 5 trên BIRD về.

Tiêu đề: FedExec-SQL v2: bản thảo đầy đủ và những chỗ khác outline của thầy

> Kính gửi thầy,
>
> Em gửi thầy bản v2 đầy đủ của bài FedExec-SQL: bài chính 24
> trang và Supplementary Materials 11 trang (hai file PDF đính
> kèm). So với bản v1, em đã viết lại toàn bộ theo outline và ba tài
> liệu hướng dẫn viết thầy gửi.
>
> Kết quả chính, với Qwen2.5-Coder-1.5B-Instruct sau 4 round (EX, %):
>
> | | FedAvg SFT | Centralized SFT | FedDPO | FedExec-SQL | So với FedAvg SFT |
> |---|---|---|---|---|---|
> | BIRD dev | 42.57 | 43.29 | 45.50 | **48.76** | +6.19 |
> | Spider test | 74.71 | 75.03 | 73.31 | **78.20** | +3.49 |
> | BIRD dev, số execution error | 268 | 209 | 139 | **128** | |
> | Spider test, số execution error | 173 | 159 | 163 | **84** | |
>
> FedExec-SQL cao hơn cả centralized SFT trên dữ liệu gộp của các
> client: gộp gold SQL về một nơi chỉ thêm chưa tới một điểm EX so với
> FedAvg SFT, còn label từ execution ở client thêm 6.19 và 3.49 điểm.
> Gain so với FedAvg SFT giữ được trên bốn cách chia client của BIRD,
> hai base model khác và bốn tập đánh giá của Spider.
>
> Ba phân tích em thêm để làm rõ method làm được gì:
>
> - Loại lỗi. Phần lớn execution error của FedAvg SFT là query gắn một
>   column có trong schema vào sai table hoặc alias: 220 trên 268 ở BIRD
>   dev, 153 trên 173 ở Spider test. FedExec-SQL hạ xuống 91 và 46.
> - So với FedDPO. FedDPO thiếu hai thứ so với FedExec-SQL: NLL term và
>   việc tạo lại pair cùng reference mỗi round. Bảng dưới là EX khi có
>   từng thứ. Trên BIRD dev hai phần cộng lại (2.61 + 0.65 = 3.26);
>   trên Spider test riêng mỗi phần đã lấy lại phần lớn khoảng cách.
>
>   | NLL term | Tạo lại pair và reference | BIRD dev | Spider test |
>   |---|---|---|---|
>   | không | không (FedDPO) | 45.50 | 73.31 |
>   | có | không | 46.15 | 78.02 |
>   | không | có | 48.11 | 76.85 |
>   | có | có (FedExec-SQL) | **48.76** | **78.20** |
>
> - Update của các client. Sau hai round FedAvg SFT, update của các
>   client gần như không còn hướng chung (cosine trung bình từng cặp
>   khoảng 0.01). Ở preference round đầu, preference term đưa nó lên
>   0.31 trên BIRD và 0.27 trên Spider; chỉ train NLL trên sample đúng
>   thì vẫn ở 0.08 và 0.04.
>
> Bản v2 theo outline của thầy ở các điểm sau:
>
> - Introduction đi theo thứ tự motivation, gap, challenges, hypothesis,
>   method và contributions; có hình minh họa ý tưởng trên một câu hỏi
>   BIRD và đoạn roadmap ở cuối.
> - Related work gồm 5 mục như outline: Text-to-SQL, execution-guided
>   Text-to-SQL, federated fine-tuning, preference optimization,
>   positioning (kèm một bảng so sánh với các method federated gần nhất).
> - Có section Preliminaries (problem formulation, FedAvg với LoRA, DPO)
>   trước Method, theo văn phong bài mẫu thầy gửi.
> - Method chia theo từng bước như mục 3.2 đến 3.9 của outline: overview,
>   warm-up, sampling, execution labeling, pair construction, local
>   objective, aggregation. Mỗi bước có lý do và phương trình; Algorithm
>   nằm trong bài chính; tên bước khớp với hình overview.
> - Results trình bày theo bốn research question.
> - Abstract 243 từ, hai con số chính đặt ở cuối.
> - Phạm vi và hướng phát triển viết thành một đoạn ở cuối Discussion;
>   Conclusion nêu bài học và một bước tiếp theo.
>
> Những chỗ em làm khác outline, vì phương pháp của bài có vài điểm
> riêng so với khung federated DPO chung. Em xin trình bày để thầy cho ý
> kiến:
>
> 1. Phương pháp. Trước các preference round có các warm-up round chạy
>    FedAvg SFT; warm-up là một phần của phương pháp và có kết quả riêng
>    trong phần ablation. Gold SQL là bắt buộc, vì một sample được gán
>    đúng hay sai bằng cách so kết quả thực thi của nó với kết quả của
>    gold SQL. NLL term tính trên sample đúng do model tự sinh, không
>    phải trên gold SQL, nên em không gọi là "DPO + SFT". Reference model
>    của DPO là global model của round, và pair được tạo lại mỗi round.
>    Server lấy trung bình adapter theo số pair của mỗi client.
> 2. Problem formulation. Em giữ khung của thầy nhưng viết mục tiêu là
>    θ* = argmax EX trên các database không dùng để train, còn objective
>    huấn luyện F^t = Σ p_k^t L_k^t viết theo từng round. Lý do: p_k và
>    L_k thay đổi giữa warm-up round và preference round và phụ thuộc
>    vào global model của round, nên không viết được thành một objective
>    cố định. Mỗi client giữ nhiều database chứ không phải một.
> 3. Contributions. Em gộp thành ba: (1) nguồn supervision mới là label
>    từ kết quả thực thi mà chỉ client tính được, (2) lịch train
>    federated: warm-up, rồi mỗi communication round mọi client tạo lại
>    pair từ global model server vừa gửi và lấy chính model đó làm
>    reference chung, (3) đánh giá thực nghiệm. Communication không đổi
>    so với FedAvg SFT nên em không nêu "communication efficiency" là
>    một đóng góp.
> 4. Research gap về "naive aggregation" và challenge về client
>    heterogeneity em không nêu ở Introduction, vì phương pháp dùng
>    FedAvg theo số pair và không giải riêng hai vấn đề này. Em đo ảnh
>    hưởng của cách chia client ở RQ2 và đưa aggregation thích nghi vào
>    hướng phát triển.
> 5. Chi phí. Phương pháp không giảm overhead mà tăng phần tính toán ở
>    client: tổng GPU time của 4 round tăng 27% trên BIRD và 12% trên
>    Spider so với FedAvg SFT, còn communication giữ nguyên (cùng một
>    adapter 73.9 MB mỗi client mỗi round). Vì vậy em bỏ mục tiêu
>    "reduce overhead", và research question về chi phí đổi thành đo
>    phần chi phí tăng thêm. LoRA dùng cho mọi baseline nên em đặt ở
>    phần setup.
> 6. Thứ tự research question. RQ1 so sánh với FedAvg SFT và FedDPO; RQ2
>    về client heterogeneity và độ rộng của gain (IID, non-IID với
>    α = 0.1 và 0.5, 5 và 10 client, hai base model khác, bốn tập
>    Spider); RQ3 là ablation các thành phần (warm-up, hai loss term,
>    việc tạo lại pair và reference mỗi round); RQ4 là chi phí.
> 7. Bố cục phần cuối. Em tách Experimental Setup và Results thành hai
>    section và thêm một section Discussion ngắn, theo cách các bài trên
>    CMC thường làm.
> 8. Hình minh họa. Em giữ hai hình tự vẽ (Fig. 1 là ví dụ trên một câu
>    hỏi BIRD, Fig. 2 là tổng quan phương pháp) thay cho hình thầy gửi,
>    vì hình đó chưa có warm-up round, ghi "DPO + SFT", và có một ô đánh
>    dấu đúng ở một kết quả sai.
>
> Bốn điểm em muốn xin ý kiến thầy trước khi nộp:
>
> 1. Tính mới. Bước local của một preference round (sample từ model,
>    label bằng execution, train với DPO cộng NLL trên sample đúng) trùng
>    với bài CodeLutra (Tao et al., arXiv 2411.05199), bài đó làm ở một
>    site. Việc tạo lại pair từ model hiện tại ở mỗi vòng lặp cũng đã có
>    ở các bài centralized. Bài ghi nhận các công trình đó ở Related
>    work và đặt đóng góp ở phần federated: label tính tại client trên
>    database mà server không thấy; warm-up bằng FedAvg SFT; communication
>    round là đơn vị tạo lại pair, và global model của round là reference
>    chung của mọi client, trong khi federated DPO đã công bố giữ một
>    preference dataset và một reference cho mọi round. Em đã cite thêm
>    ba bài gần: FedAgent và Fed-SE (federated, client tự sinh và tự
>    đánh giá trên agent task, không phải Text-to-SQL, không dùng
>    preference pair) và PLUM (preference pair từ execution cho code, ở
>    một site). Em chưa tìm thấy method federated nào train Text-to-SQL
>    bằng execution ở client. Thầy thấy định vị và mức ghi nhận như vậy
>    đã đủ chưa, hay nên nhấn điểm khác?
> 2. Training seed. Mọi số trong bài là của seed 0. Em đã chạy thêm
>    seed 1 cho hai hàng chính trên BIRD: FedAvg SFT 44.65, FedExec-SQL
>    48.83, chênh +4.18 (seed 0 là 42.57 và 48.76, chênh +6.19). Kết quả
>    của FedExec-SQL gần như không đổi, còn baseline lệch khoảng 2 điểm.
>    Seed 2 đang chạy (FedAvg SFT 43.68; FedExec-SQL còn một round). Em
>    xin ý kiến thầy: nên báo trung bình ba seed cho hai hàng chính, hay
>    giữ seed 0 ở các bảng và in thêm bảng theo seed ở Supplementary?
> 3. Execution filter lúc inference. Vì phần lớn gain là bớt execution
>    error, em đã thử cho cả hai model một bộ lọc không cần train: câu
>    nào query greedy không chạy được thì lấy sample đầu tiên chạy được
>    trong 10 sample (không dùng gold SQL). Kết quả (EX, %):
>
>    | | FedAvg SFT | FedExec-SQL | Chênh lệch |
>    |---|---|---|---|
>    | BIRD dev, greedy | 42.57 | **48.76** | +6.19 |
>    | BIRD dev, có filter | 46.74 | **50.59** | +3.85 |
>    | Spider test, greedy | 74.71 | **78.20** | +3.49 |
>    | Spider test, có filter | 78.25 | **79.69** | +1.44 |
>
>    Filter đưa FedAvg SFT lên ngang FedExec-SQL không filter trên Spider
>    test (78.25 so với 78.20) và lấy lại 4.17 trên 6.19 điểm ở BIRD dev.
>    Khi cả hai cùng có filter, FedExec-SQL vẫn cao hơn trên cả hai
>    benchmark (exact McNemar chưa hiệu chỉnh: p = 2.9e-5 và p = 0.034).
>    Hiện bài so sánh output greedy và không in các hàng này; em giữ
>    chúng để trả lời reviewer. Thầy thấy nên đưa vào bài (ví dụ một bảng
>    ở Supplementary) hay để như vậy?
> 4. Quy mô thực nghiệm. Bài dùng 5 đến 10 client, mọi client tham gia
>    mọi round, 4 round (2 warm-up và 2 preference round). Em đang chạy
>    thêm round thứ 5 trên BIRD cho cả FedAvg SFT và FedExec-SQL: năm
>    round FedAvg SFT tốn GPU time gần bằng bốn round của FedExec-SQL,
>    nên đó là phép so ở cùng mức tính toán. Thầy thấy có cần thêm thực
>    nghiệm nào về quy mô federated (thêm client, partial participation)
>    trước khi nộp không?
>
> Nếu thầy muốn giữ đúng outline ở điểm nào, em sẽ sửa theo.
>
> Em cảm ơn thầy.
>
> [Tên em]
