# Dàn ý bài báo (v2)

Cấu trúc, ngân sách trang và mạch lập luận của v2, lập sau feedback
của mentor cho v1 (`paper/notes/MENTOR_FEEDBACK_V1.md`); v1 ở commit
`a314656`. Claim id (A1 đến E2) là của `CLAIMS.md`. Dàn ý nói mỗi
section dẫn người đọc qua những bước nào và mỗi bước dùng gì; nó không
phải câu chữ của bài.

## 0. Các phase

Bài đi qua bốn phase; mỗi phase làm nội dung rõ thêm một mức. Trạng
thái là một trong: xong, chờ duyệt, đang làm, chưa bắt đầu.

| # | Phase | Nội dung của phase | Trạng thái |
|---|---|---|---|
| 1 | Khung bài | Bài nói gì: câu chuyện, contributions, bốn research question, problem formulation, cấu trúc section và ngân sách trang | chờ duyệt |
| 2 | Mạch lập luận | Mỗi section: mục tiêu, các bước lập luận người đọc đi qua và thứ mỗi bước dùng (float, claim, citation), điểm phải giữ | chờ duyệt |
| 3 | Viết từng đoạn | Văn của từng đoạn, đặt cạnh bước lập luận của nó; Introduction viết trước | đang làm |
| 4 | Trình bày bài | Bài đã dàn trang: hình, bảng, phương trình, số trang so với trần 22, format của CMC | chưa bắt đầu |

Ở phase 3, mỗi đoạn trong `sections/*.tex` mang một dòng comment
`%% P <id>` ngay trước nó, với id của bước lập luận mà đoạn làm (ví dụ
`%% P 1.3`, `%% P A` cho abstract). Đoạn làm hai bước ghi cả hai id
(`%% P 1.2 1.3`); bước được tách thành hai đoạn thì mỗi đoạn mang cùng
id. Trang viết bài (Artifact, sinh bởi
`paper/notes/tools/writing_page.py`) dùng marker để ghép văn với bước.

## Câu chuyện

Trong federated Text-to-SQL, client giữ câu hỏi, gold SQL và database.
FedAvg SFT học từ gold SQL và đọc schema trong prompt. Chạy các query
do model sinh trên database của client tạo ra ví dụ correct và
incorrect mà client có thể tự label. Huấn luyện trên các ví dụ này
sau warm-up giúp tăng EX của model chung với cùng lượng dữ liệu upload.

## 1. Cấu trúc và ngân sách trang

Trần 22 trang (owner, 2026-12-03; phí gồm 15 trang, 100 USD mỗi trang
thêm). Cột v1 đo từ `build/main.pdf` (19 trang); cột v2 là ước lượng.
Trạng thái của một section: dàn ý, đang viết, đã viết, đã check.

| # | Section | Subsections | Floats | v1 | v2 | Trạng thái |
|---|---|---|---|---|---|---|
|   | Title, abstract, keywords | | | 0.9 | 0.9 | đã check |
| 1 | Introduction | không chia | Fig. 1 | 2.0 | 2.0 | đã check |
| 2 | Related work | 2.1 Text-to-SQL; 2.2 Execution-guided Text-to-SQL; 2.3 Federated fine-tuning of language models; 2.4 Preference optimization; 2.5 Positioning | Table 1 | 2.0 | 2.0 | đã check |
| 3 | Preliminaries | 3.1 Problem formulation; 3.2 Federated averaging with LoRA; 3.3 Direct preference optimization | | (trong Method) | 1.0 | đã check |
| 4 | Method | 4.1 Overview; 4.2 Warm-up rounds; 4.3 Sampling from the global model; 4.4 Execution labeling; 4.5 Pair construction; 4.6 Local objective; 4.7 Aggregation and communication | Fig. 2, Algorithm 1 | 2.6 | 3.2 | đã check |
| 5 | Experimental setup | 5.1 Research questions; 5.2 Datasets and federated partitions; 5.3 Baselines; 5.4 Metrics; 5.5 Implementation | | 1.6 | 1.8 | đã check |
| 6 | Results | 6.1 RQ1; 6.2 RQ2; 6.3 RQ3; 6.4 RQ4 | Table 2 đến 6, Fig. 3 | 5.3 | 5.5 | đã check |
| 7 | Discussion | không chia | | 0.6 | 0.7 | đã check |
| 8 | Conclusion | không chia | | 0.3 | 0.3 | đã check |
|   | Statements, references | | | 3.5 | 3.8 | v1 |
|   | Tổng | | | 18.8 | 21.2 |  |

Dự toán 21.2 trang, dư 0.8 trang cho vị trí hình và bảng. Nếu bản
build vượt 22 trang, rút theo thứ tự sau.

1. Rút phân tích theo client ở 6.2.2. Giữ ý về C6, trỏ sang
   Table S10 và nêu gọn C7, B6 sau so sánh partition.
2. Chuyển chi tiết phần mềm và cấu hình triển khai của 5.5 vào Tables
   S2–S3. Giữ decoding và thông tin training seed để đọc Results.
3. Rút thêm các dẫn chứng trùng ý ở 2.3.1. (Parser neural,
   execution-guided decoding và RLHF, giữ ở đợt 2026-12-08, đã bỏ ngày
   2026-12-09: xem ghi chú đợt bốn bên dưới.)

Bản build ngày 2026-12-08 sau đợt cắt gọt là 23 trang, trang cuối chỉ
có vài dòng references (trước đó 27, rồi 26), Supplementary 10 trang.
Owner, 2026-12-08: 22 trang không phải trần cứng nếu nó làm giảm chất
lượng; list RQ và URL của reference không có DOI được giữ. Đợt cắt
theo kế hoạch đã đo ở `cold_reviews/2026-12-08_trim_to_22_report.md`
và các mục dự phòng owner duyệt; chi tiết ở `LAB_LOG.md`. Các
statement còn để trống và author block khi điền vào sẽ thêm vài dòng.

Đợt rút ngày 2026-12-09 (owner): 24 xuống 23 trang (22,5 trang tính
theo dòng), Supplementary 12 trang. Bỏ Fig. 4, số execution error của
mọi hàng chính thành cột cuối của Table 2; Section 2 chỉ giữ thuộc tính
mà lập luận dùng; ở Section 6 các chi tiết Supplementary đã có (gain
theo database, ví dụ subquery, phân rã lỗi của NLL term, cách tính thời
gian FedAvg SFT) rời bài chính; vài câu lặp ở 4.5, 5.2, 5.4 và caption
Fig. 2. Không đụng: Introduction, phương trình, list RQ, Section 7 và 8.
Chi tiết ở `LAB_LOG.md`.

Đợt hai cùng ngày: 679 xuống 662 dòng đánh số (22,3 trang tính theo
dòng, bản in vẫn 23 trang). Cắt câu lặp và câu chỉ để dẫn sang section
khác; phép thử gold SQL pair sang Section S5. Tiêu chí của owner: một
chỗ cắt không được làm giảm novelty, phần riêng của federated so với
các bài centralized, hay kết quả. Vì vậy giữ: câu thiết kế federated ở
contribution 2, phân tích theo client và độ đồng thuận ở 6.2.2, câu
theo client ở 7.1, Table 6.

Đợt ba và bốn cùng ngày (owner: mục tiêu là ngắn gọn vừa đủ, không
phải một số trang). So với LESFT (CMC), bài mẫu của thầy và CodeLutra,
Introduction dài hơn 50 đến 70%: ba challenge gộp vào đoạn đề xuất
method, ví dụ Fig. 1 trong văn còn một câu. Phép thử cho một câu: cần
để hiểu bài toán và gap, để hiểu hoặc tái hiện method, để tin một kết
quả, hoặc để thấy cái mới so với baseline federated và các bài
centralized; không thì bỏ. Theo đó bỏ 7 reference chỉ làm bối cảnh
(RAT-SQL, PICARD, RESDSQL, DIN-SQL, execution-guided decoding, MBR-EXEC,
RLHF), Eq. margin (lặp Eq. DPO), câu so với GRPO ở 4.1, quy tắc so kết
quả của từng benchmark ở 4.4 (Table S3 có). Giữ theo yêu cầu của thầy:
list RQ, roadmap, đoạn dẫn của mỗi section, Eq. 1 và 2.

Đợt năm cùng ngày, sau khi đo ba bài federated trên CMC (LESFT 23
trang, FedCO 22, FedCCM 18; bài mình 22, cùng số chữ): độ dài không
lệch, cách trình bày lệch. Caption 75 chữ so với 13 đến 28; 47 pointer
"(Section x)" so với 2 đến 5; Supplementary 12 trang so với không có.
Caption rút còn 43 đến 71 chữ (Fig. 1: 99), pointer về section của
bài chính còn 11 (roadmap và list RQ). Bản in 21 trang. Owner: không
cần theo sát hướng dẫn của thầy ở phần trình bày.

Đợt sáu đến tám cùng ngày: bài không còn Supplementary Materials, như ba
bài federated trên CMC (owner). Nội dung của nó là tài liệu
`extended.tex`, PDF để ở `fedicl-sql/docs/extended_results/`; bài trỏ
về repo cho code và tái hiện, không cho kết quả. Quy tắc mới: số nào
văn nêu thì có bảng hoặc hình của bài mang nó, không thì không nêu.
Theo đó rời bài chính (vẫn ở tài liệu trong repo): nguyên nhân lỗi
schema-binding, câu hỏi chuyển từ lỗi sang đúng và ý incorrect result
không giảm, độ đồng thuận giữa update, aggregation weight, pair và
database của client 4, execution error của NLL term, syntax error của
FedDPO. Ở 6.2 giữ một câu: ở mọi client tỷ lệ sample correct tăng ở
preference round thứ hai. RQ2 chỉ còn vế về partition, model và tập
evaluation. Section 7.1 còn hai câu đầu. Section 6.1.1 nêu mean và độ
lệch chuẩn qua ba seed. Các bước 6.1.4, 6.2.2, 6.3.3, 6.3.4 và 7.1 bên
dưới mô tả bản trước đợt này ở những điểm đó.

Đợt chín và mười cùng ngày (owner: bỏ những chỗ bài tự làm khó hoặc tự
nêu điểm yếu, nếu bài tốt hơn và vẫn giữ novelty). RQ1 hỏi số execution
error thay đổi thế nào; 6.1 tên là "Execution accuracy and execution
errors". Table 4 chỉ còn hàng hiệu so với FedAvg SFT (hàng giá trị
không warm-up và lập luận TS giữ nguyên, vì đó là bằng chứng duy nhất
cho warm-up trên Spider); 6.3 không còn vế "EX ngang hoặc cao hơn khi
bỏ warm-up" và vế "làm mới gần như không thêm gì trên Spider". Chi phí
computation chỉ nêu ở 4.7 và 6.4, không ở contribution 3 và Conclusion.
Future work không còn federated GRPO. Bỏ: câu 62.3% ở 4.5, precision
của adapter và model ở 6.4, câu ghi công cuối 2.5. Bản in 20 trang.

Mọi section mở bằng một đoạn dẫn ngắn trước subsection đầu tiên.

## 2. Problem formulation (3.1)

- K client; client k giữ D_k gồm n_k bộ ba (câu hỏi q, database d, gold
  SQL y*), với d thuộc các database của client k. Không phần nào của
  D_k rời client. Gold SQL là bắt buộc.
- exec(y, d) là kết quả của query y trên d. Trên database train, client
  giữ d so kết quả của sample với gold SQL theo quy tắc của benchmark.
  Phép so đó xác định label của các sample được gán nhãn.
- Model pi_theta là pretrained model đóng băng cộng LoRA adapter theta;
  chỉ theta được train, gửi và average.
- Mục tiêu của adapter chung là EX kỳ vọng trên database chưa dùng để
  train. `θ⋆ = argmax_θ E[EX(ŷ_θ(x), y⋆; d)]`, với kỳ vọng trên phân
  phối `(x, d, y⋆)` của các database đó. `ŷ_θ(x)` là SQL sau decoding và
  EX của một query bằng 1 khi kết quả khớp gold SQL theo quy tắc của
  benchmark, bằng 0 trong các trường hợp còn lại.
- Nối EX với training. Trên database train, client dùng cùng phép so
  kết quả thực thi để gán label 0/1 cho các sample được gán nhãn.
  Decoding và phép kiểm tra EX là rời rạc. Preference round đưa tín
  hiệu EX vào training qua loss DPO + NLL, một surrogate khả vi trên
  các pair tạo từ execution labels. FedAvg SFT dùng NLL trên gold SQL.
- Training objective theo round giữ dạng FedAvg
  `F^t(θ) = sum_k p_k^t L_k^t(θ)`. Round t bắt đầu từ `θ^{t−1}`.
  Trong warm-up, `L_k^t` là NLL trung bình theo token của gold SQL và
  `p_k^t = n_k / sum_j n_j`. Nếu viết nghiệm của objective FedAvg SFT,
  ký hiệu `θ⋆_SFT`. Trong preference round, `L_k^t(θ; θ^{t−1})` là DPO
  + NLL trên pair `P_k^t` ghép từ sample của global model đầu round,
  cũng là reference model. Weight là `p_k^t = |P_k^t| / sum_j |P_j^t|`.

Notation như v1 (q là câu hỏi, x là prompt) để các phương trình giữ
dạng; bảng ký hiệu ở `TERMS.md`.

## 3. Research questions (5.1)

| RQ | Câu hỏi | Trả lời ở | Claims |
|---|---|---|---|
| RQ1 | How does FedExec-SQL compare with FedAvg SFT and FedDPO in execution accuracy at the same number of rounds, and how does the number of execution errors change relative to FedAvg SFT? | 6.1, Table 2, Fig. 3 | A1 đến A7, C1, C2, C5 |
| RQ2 | How do FedExec-SQL’s gains over FedAvg SFT vary across client partitions, base models, and Spider evaluation sets? | 6.2, Tables 3–4 | D1 đến D4, C6, C7, B6 |
| RQ3 | How do the warm-up rounds, the two loss terms, and the joint renewal of pairs and reference affect accuracy? | 6.3, Tables 5 và 4 | B1, B3, B4, B5, B9 |
| RQ4 | How do the computation and communication costs of FedExec-SQL compare with those of FedAvg SFT? | 6.4, Table 6 | E1, E2 |

## 4. Mạch lập luận

Mỗi section có ba phần.

- Mục tiêu: điều người đọc hiểu được sau section.
- Các bước người đọc đi qua, mỗi bước một dòng có id: ý của bước, rồi
  thứ nó dùng (float, claim, citation key). Số ghi ở đây để biết bước
  nào mang số nào; trong bài số đi qua macro.
- Phải giữ: yêu cầu cấu trúc, claim và limit của nó (trỏ tới
  `CLAIMS.md` và các file trong `checks/`, không chép lại), số hoặc
  hình bắt buộc.

Quyền biên tập của người viết, chung cho mọi section:

- Gộp hoặc tách đoạn, đổi vị trí chi tiết phụ và tự viết câu chuyển.
  Một đoạn có thể làm hai bước nếu mạch văn tự nhiên; một bước có thể
  cần hai đoạn.
- Các bước là thứ tự người đọc đi qua, không phải số đoạn hay số câu.
- Muốn đổi mục tiêu, đổi ý của một bước hoặc mở rộng claim thì đề xuất
  ở đây trước khi viết.

Độ dài đặt cho cả section, ở heading: khoảng ký tự của văn tiếng Anh
đã render, tính cả dấu cách, không tính float, caption và phương trình
hiển thị. Một trang văn của template CMC chứa khoảng 3,200 ký tự (đo
trên v1).

Mỗi ý nói ở đâu. Ý nào bài cần ở nhiều section thì có một chỗ nói đủ;
các section khác trỏ tới hoặc chỉ dùng một vế. Owner, 2026-12-08, sau
khi lượt đọc toàn bài thấy 26 ý bị nói nhiều lần.

| Ý | Nói ở | Chỗ khác |
|---|---|---|
| Federated SFT không execute gì; database của client không được dùng | 1.2 và Fig. 1 | abstract; 8 như bài học; 2.3 kết bằng ý này một lần |
| Client upload một LoRA adapter và một số nguyên, như FedAvg SFT | 4.7 (thiết kế), 6.4 (kích thước đo được) | abstract; một vế ở 1.4; không ở 3.1, không ở caption |
| Global model của round là nguồn sample chung và là reference | 4.6 | một vế ở 1.4 và ở 4.1 |
| Warm-up cho nhiều câu hỏi có sample correct hơn | 4.2, kèm số | một vế ở 1.4 |
| FedDPO là gì | 2.4.3 (như đã công bố), 5.3 (như chạy ở đây) | một vế ở abstract và contribution 3 |
| Execution error giảm nửa | 6.1.4 với cột Exec. errors của Table 2 (mọi hàng của bảng); hàng No preference term ở 6.3.3 với Table S (causes) | "about half" ở abstract, contribution 3 và 8; 7.1 diễn giải |
| Incorrect result không giảm | 6.1.4, kèm lý do: số execution error cũ nay chạy được nhưng sai kết quả nhiều hơn mức tăng (số ở Section S5, Fig. S2); đoạn mở và kết ở việc giảm một nửa | không ở chỗ nào khác |
| Câu hỏi trên database không có row thì không cho pair | 4.4 (một câu), Section S4 | client 4 của Spider train ở 6.2.2; số các client khác ở Section S7 |
| TS kiểm tra gì | 5.4 | trỏ |
| Warm-up trên các tập Spider: TS cao hơn; EX trên Spider test ngang | 6.3.2 với Table 4 | 7.2 diễn giải vai trò của warm-up, không nhắc lại EX trên Spider |
| Centralized SFT sát FedAvg SFT; method cao hơn nó | 6.1.2 (số, và cách đọc: execution label tính ở client thêm nhiều hơn việc gộp gold SQL) | một vế ở abstract; contribution 3; 7.3 dựa trên cách đọc, không nhắc số; 8 như bài học thứ hai |
| Bỏ NLL term thì preference round đầu trên Spider test rơi dưới điểm xuất phát | 6.3.3 | không ở Section 7 |
| Optimizer, schedule, version phần mềm, cách chia partition | Table S1 đến S3, Section S2 | nêu ngắn ở 5.2 và 5.5 |
| Thời gian là tổng qua các client chạy lần lượt | caption của Table 6 | không lặp ở 6.4 |
| Test của các so sánh chính | 5.4 (cách test), 6.1.1 (kết quả, bằng lời) | một vế ở 6.1.2 và 6.2.3; p-value chỉ ở Table S9 |
| Supervision theo client (label, số pair) | 6.2.2 | 7.1 dùng trong một vế, không kể lại; bảng ở Section S4 và S7 |
| Method so với preference round tại một site | 6.3.5 (số, kể từ phía method) | 7.3 diễn giải, không nhắc lại số |
| Round thứ năm của FedAvg SFT trên Spider | 6.1.3 (EX), 6.4.2 (GPU time) | một vế ở 5.3 |
| Next steps | 7.4 (bốn hướng về federation và objective) | 8 nêu một hướng khác, rút từ kết quả của bài (label trên nhiều nội dung database), trước bài học kết bài |
| Ví dụ của Fig. 1 | 1.4, kể trong văn | 4.3 đến 4.5 trỏ tới hình |

### Abstract (một đoạn, 200 đến 250 từ, không citation)

Mục tiêu: trong một đoạn, người đọc biết bài toán, cách làm, hai kết
quả chính và ý nghĩa của chúng.

1. Setting, mỗi câu một ý: các tổ chức giữ database và câu hỏi có
   annotation không chia sẻ được; federated fine-tuning cho họ train
   chung một small language model cho Text-to-SQL. Lần đầu nhắc gold
   SQL thì nói nó là gì (SQL query tham chiếu được annotate cho một câu
   hỏi).
2. Gap, một câu kèm hệ quả: federated SFT chỉ học từ gold SQL, nên
   query của chính model không bao giờ vào loss, dù mỗi client giữ
   database kiểm được chúng. Một ý phủ định, không phải ba.
3. Method: client làm gì trong một preference round (sample query từ
   global model, execute trên database của mình, label theo gold
   result) và việc train trên các pair có label làm gì (model học ưu
   tiên query correct của chính nó hơn query incorrect của nó); DPO nêu
   tên một lần, NLL term trên sample correct trong vài từ; các warm-up
   round FedAvg SFT đi trước. Người đọc hiểu "preference round" qua
   việc client làm trong nó. Rồi phần upload, ý chính làm mệnh đề
   chính: client không upload gì ngoài thứ FedAvg SFT upload (mỗi round
   một LoRA adapter và số training example của nó).
4. Kết quả: method và gain đứng đầu câu (6.19 EX trên BIRD dev và 3.49
   trên Spider test so với FedAvg SFT sau cùng 4 round; tên model đứng
   sau); execution error giảm khoảng một nửa; cao hơn FedDPO train trên
   các pair có execution label của preference round đầu. Phép so với
   centralized SFT trên gold SQL gộp của mọi client có câu riêng, kèm
   cách đọc trong một vế: execution label tính ở client thêm nhiều hơn
   việc gộp gold SQL (A5; không kèm số).
5. Ý nghĩa, câu kết: database ở client là nguồn supervision mà
   federated SFT bỏ qua; câu kết ở đúng ý đó.
Phải giữ:

- Hai số (bước 4) và "khoảng một nửa" bằng chữ; không số nào khác
  (thầy, mục 7 của feedback; owner, 2026-12-08).
- CMC: 200 đến 400 từ, một đoạn, không citation. Câu kết về ý nghĩa
  theo guide của thầy (G1 tr. 17, G2 tr. 13) và các bài CMC như LESFT.
- Mỗi abbreviation viết đầy đủ ở lần dùng đầu trong abstract; cái chỉ
  dùng một lần thì viết đầy đủ.

### 1 Introduction (2.0 trang, có Fig. 1, văn khoảng 4,700 ký tự)

Mục tiêu: sau section này người đọc hiểu rằng database ở mỗi client
kiểm được SQL do model sinh, rằng federated SFT bỏ qua nguồn
supervision này, và rằng FedExec-SQL đưa nó vào federated training mà
client không upload thêm gì. Khung do owner duyệt ngày 2026-12-08
(outline của thầy: motivation, challenges, gaps, objective,
contributions; guide 1: gap trước aim, có hypothesis; guide 2: ví dụ cụ
thể, contributions ngắn và kiểm chứng được).

- 1.1 Motivation, viết thành chuỗi mà bước sau suy ra từ bước trước
  (owner, 2026-12-08: đoạn cũ đặt năm dữ kiện cạnh nhau). (1)
  Text-to-SQL trong một câu; các tổ chức như bệnh viện và ngân hàng giữ
  database riêng và cần một model chạy trên phần cứng của chính mình,
  để schema và câu hỏi ở lại tại chỗ. (2) Small language model làm
  được việc này nhưng cần training cho task, mà một tổ chức chỉ có một
  số ít câu hỏi có annotation và không chia sẻ được database hay câu
  hỏi với tổ chức khác. (3) Federated learning là lời giải: các tổ chức
  (client) train chung một model, chỉ model update rời client, còn câu
  hỏi và database ở lại. Nói một lần, ở giữa đoạn, rằng "federated
  Text-to-SQL" là federated training của model; đoạn kết bằng ý, không
  kết bằng định nghĩa hay citation. Ví dụ chỉ nêu loại tổ chức: không
  câu nào gợi ý thí nghiệm dùng data bệnh viện hay ngân hàng. Chưa giới
  thiệu Spider và BIRD ở đây. Dùng: `li2024codes`, `li2025omnisql`,
  `sheng2025slmsql`, `mcmahan2017fedavg`, `zhang2023fl4sp`.
- 1.2 Vấn đề, viết như một chẩn đoán kèm một con số. FedAvg SFT học từ
  một gold SQL cho mỗi câu hỏi: trong lúc train model không sinh query
  nào, nên query của chính nó không bao giờ vào loss (một ý phủ định và
  hệ quả của nó). Điều đó để lại gì: sau 4 round FedAvg SFT, 268 trên
  1,534 prediction của BIRD dev vẫn kết thúc bằng execution error, tức
  query không chạy được (trỏ 6.1); chủ ngữ và con số đến sớm trong câu,
  BIRD và Spider được nêu là hai benchmark và cite trong một vế hoặc
  một câu riêng. Con số là thứ SFT để lại, không phải nguyên nhân đã
  chứng minh. Đoạn kết ở thứ client đã có sẵn: mỗi client giữ database
  chạy được, đủ để kiểm query của chính model với gold result. Chưa nêu
  aim: aim đứng sau gap. Dùng: `li2023bird`, `yu2018spider`; C1.
- 1.3 Cái đã biết, gap, challenges. Các bài centralized dùng execution
  theo ba cách, mỗi cách một câu ngắn, mỗi citation chỉ mang đúng điều
  bài đó làm: ở inference (reranking), làm reward khi train, và để
  label preference pair cho DPO (chỗ duy nhất của Introduction cho bước
  local dùng chung: `tao2024codelutra`, `zhai2025excot`). Một vế nói
  preference pair là gì (một query correct ghép với một query incorrect
  của cùng câu hỏi) và một vế nói DPO làm gì với nó (train model ưu
  tiên cái thứ nhất hơn cái thứ hai, đo so với reference model, một
  model đóng băng để so). Tất cả chạy ở nơi data nằm một chỗ. Federated
  Text-to-SQL chỉ train bằng SFT; FedDPO train trên preference dataset
  mà mỗi client đã có sẵn, với reference model cố định suốt quá trình
  train (việc nó không có NLL term không nói ở đây: 2.4.3, 5.3 và
  Table 1 nói). Gap: chưa có method federated nào train model chung
  bằng execution supervision tạo ra ở client. Ba challenge nằm ở
  đoạn hai của 1.4 từ 2026-12-09. Dùng: `ni2023lever`, `papicchio2025think2sql`,
  `yao2026arctic`, `rafailov2023dpo`, `ye2024openfedllm`.
- 1.4 Hypothesis, aim và FedExec-SQL, với Fig. 1; hai đoạn. Đoạn một.
  Hypothesis trong một câu, và nó thuộc về federation (owner,
  2026-12-08): supervision mà mỗi client tự tạo bằng cách execute query
  của global model trên database của mình, và chỉ tới server bên trong
  các adapter được average, làm model chung tốt hơn federated SFT trên
  gold SQL. Vì sao nó nên hiệu quả, ghi công cho các bài centralized ở
  1.3 bằng lời trung tính: execution label đánh dấu query của chính
  model là correct hay incorrect, và train trên preference pair hạ xác
  suất các query incorrect so với các query correct; điều còn mở, và
  bài kiểm, là việc đó có còn đúng khi label được tính ở từng client
  riêng và chỉ gộp lại bằng cách average adapter (phép thử là Table 2
  trên cả hai benchmark; dòng one-site ở 6.3.5 là bằng chứng phụ). Aim:
  "We propose FedExec-SQL ...". Bước local của một preference round
  (sample từ global model, execute, label theo gold result, ghép sample
  correct với sample incorrect, train với DPO term cộng NLL term trên
  sample correct), như các bài centralized, không trình bày là của
  mình. Ví dụ của Fig. 1 trong văn chỉ mang ý của nó (từ 2026-12-09; số
  đếm và kết quả của từng query ở caption và trong hình): với một câu
  hỏi BIRD train (có bao nhiêu trang Wikipedia tiếng Catalan), một
  sample chạy không lỗi nhưng trả kết quả khác gold result, một sample
  khác không chạy được. Ý của ví dụ: query chạy
  được vẫn có thể incorrect, và chỉ execution trên database của client
  mới phân biệt được sample correct với sample incorrect. Số từ 10 trở
  lên là macro hoặc viết bằng chữ. Đoạn hai, mở bằng aim và mang cả ba
  challenge (trước ở 1.3; owner, 2026-12-09: Introduction dài hơn ba bài
  mẫu 50 đến 70% vì một thiết kế được nói ba lần). Mỗi challenge nói
  một lần, đi liền lựa chọn thiết kế trả lời nó: client không có pair
  sẵn, database và kết quả execution không rời client, nên label tính
  và pair dựng tại client; đầu quá trình train nhiều câu hỏi chưa có
  sample correct, nên các warm-up round FedAvg SFT đi trước; pair và
  reference cố định như FedDPO bám vào một global model cũ, nên mỗi
  communication round sau warm-up dựng lại pair từ sample của global
  model được broadcast, cũng là reference chung của mọi client. Bước
  local được ghi công ở đây, một lần. Phần upload, ý chính làm mệnh đề
  chính: client không upload gì ngoài thứ FedAvg SFT upload, mỗi round
  một LoRA adapter và một số nguyên, nói một lần kèm số nguyên đó là gì
  (số training example của client, dùng làm weight khi average). Dùng:
  `hu2022lora`.
- 1.5 Contributions, 3 bullet có nhãn đậm, mỗi bullet một đến hai câu,
  trỏ section của nó:
  1. Client-side execution supervision: label chỉ client tính được;
     theo hiểu biết của chúng tôi là method federated training đầu tiên
     cho Text-to-SQL dùng chúng (Sections 2.5, 4.4). Nêu cái mới, không
     kể lại cơ chế.
  2. Framework FedExec-SQL (Section 4), gọi theo hai loại round bằng
     chữ của 1.4, không nhắc upload, kèm phần kiểm chứng được: trên
     BIRD dev, bỏ warm-up hoặc giữ pair và reference của preference
     round đầu làm EX thấp hơn (Section 6.3).
  3. Evaluation, mỗi câu mang một kết quả: hai gain so với FedAvg SFT
     sau cùng 4 round (+6.19 EX trên BIRD dev, +3.49 trên Spider test)
     và execution error giảm khoảng một nửa; trong một câu riêng, cao
     hơn FedDPO train trên các pair có execution label của preference
     round đầu và cao hơn centralized SFT trên gold SQL gộp; gain so
     với FedAvg SFT giữ qua các client partition, base model và các tập
     Spider (một cụm, không liệt kê); chi phí trong một câu có chủ ngữ
     là method: cùng communication, thêm computation ở client, không
     kèm số (Section 6). Dùng A1, A5, A6, C1, D1 đến D4, E1, E2.
- 1.6 Roadmap. Các section còn lại theo thứ tự, ngắn.

Phải giữ:

- Có đủ motivation, vấn đề, gap, challenges, hypothesis cùng aim, và
  contributions (`paper/notes/MENTOR_FEEDBACK_V1.md`, mục 1), viết
  thành văn, không thành các list lặp ý nhau. Gap đứng trước aim
  (guide 1, tr. 30).
- Trực giác thuộc về setting, không thuộc về bước local: học từ query
  sai của chính model là ý của các bài centralized; cái của mình là
  trong federation chỉ database của client mới label được chúng. Không
  câu nào hứa method "sửa" lỗi của model nói chung: execution error
  giảm, incorrect result thì không.
- Non-IID không phải challenge: method không giải heterogeneity.
  Partition mô tả ở Setup; breadth là kết quả ở contribution 3
  (`checks/01_checks.md`, mục 4).
- FedAvg SFT: nói rằng trong lúc train model không sinh query nào, gold
  SQL không được execute và không kết quả execution nào vào loss; không
  viết "does not query the database" hay "no query is executed" (prompt
  của Spider đọc ba row mẫu mỗi bảng bằng SELECT, `checks/01_checks.md`,
  mục 1), và không viết rằng không gì phạt query incorrect.
- "First" chỉ đi với "to our knowledge", trong phạm vi federated
  training cho Text-to-SQL (limit 5 của `CLAIMS.md`, mục 4). "To our
  knowledge" xuất hiện một lần, ở contribution 1.
- Caption Fig. 1: 8 sample correct, 7 trong đó cùng là query SQL 1; hai
  sample correct trong hai pair đều là SQL 1 (`checks/01_checks.md`,
  mục 1).
- Số của section: 268 trên 1,534 và, từ 2026-12-09, mức centralized
  SFT thêm được so với FedAvg SFT (dưới một điểm EX trên cả hai
  benchmark, A5) ở 1.2: gộp gold SQL gần như không thêm gì, trong khi
  268 prediction đó vẫn không chạy được; hai gain ở contribution 3;
  "khoảng một nửa" bằng chữ. Không số cost, không số ablation.
- Không so sánh với CodeLutra; chỉ cite nó trong câu về preference
  optimization từ execution.

### 2 Related work (2.0 trang, có Table 1, văn khoảng 5,300 ký tự)

Mục tiêu: người đọc thấy bốn hướng gần nhất, mỗi hướng còn thiếu gì so
với bài toán, và chỗ của bài giữa chúng.

- 2.0 Đoạn dẫn. Bốn hướng nghiên cứu bài này nối lại, và 2.5 đặt bài
  vào giữa chúng.
- 2.1.1 Hai benchmark Spider, BIRD: trả lời trên database chưa thấy khi
  train; một câu, mở đoạn 2.1.2 (từ 2026-12-09 không còn câu về parser
  neural và prompting với LLM). Dùng `yu2018spider`, `li2023bird`.
- 2.1.2 Small language model đã fine-tune. Model vài tỷ tham số đạt mức
  dùng được khi fine-tune, và là thứ một tổ chức tự train và tự chạy.
  Ý kết: các method này giả định dữ liệu train ở một nơi. Dùng:
  `li2024codes`, `li2025omnisql`, `sheng2025slmsql`, `yi2025sktsql`.
- 2.2.1 Execution lúc inference. Verifier hoặc outcome reward model
  rerank candidate theo execution label; generator không được train
  trên các kết quả đó. Dùng `ni2023lever`, `tritto2026gradesql`.
- 2.2.2 Execution lúc training. Kết quả chạy làm
  reward hoặc làm bộ lọc dữ liệu. Ý kết: mọi method đều chạy query ở nơi giữ toàn bộ dữ
  liệu; preference optimization từ execution để ở 2.4. Dùng:
  `papicchio2025think2sql`, `yao2026arctic`, `pourreza2025reasoningsql`,
  `zhang2025exesql`.
- 2.3.1 Federated fine-tuning với LoRA. FedAvg,
  FedProx, LoRA và partition non-IID. OpenFedLLM được nêu một lần ở đây,
  là framework federated fine-tuning với LoRA; FedDPO chỉ mô tả ở 2.4.3
  (ở đây một pointer là đủ). Dùng `mcmahan2017fedavg`, `li2020fedprox`,
  `hu2022lora`, `li2022niidbench`, `ye2024openfedllm`.
- 2.3.2 Federated semantic parsing. Bài federated Text-to-SQL đã có
  train bằng SFT trên gold SQL và không execute gì; một bài khác làm
  federated parsing sang SPARQL. Dùng: `zhang2023fl4sp`, `xu2024kgrfl`.
- 2.4.1 DPO. Preference optimization học từ so sánh; DPO học từ pair so
  với reference model. Sau đó nêu các cách làm mới pair từ model hiện
  tại và thêm likelihood term. Dùng: `rafailov2023dpo`, `pang2024irpo`,
  `lanchantin2025bridging`.
- 2.4.2 Preference từ execution, ở một nơi. CodeLutra được mô tả ở đây,
  một lần: sample, label bằng execution, train với DPO cộng likelihood
  term trên dữ liệu ở một site. Dùng: `tao2024codelutra`,
  `zhai2025excot`, `liu2025cotdpo`, `zhang2025codedpo`,
  `prasad2025scpo`. Từ 2026-12-09 thêm `zhang2024plum` (pair từ việc
  execute sample của chính policy trên test sinh ra, cho code), một
  citation với nhiều nhất một vế.
- 2.4.3 Federated preference optimization. FedDPO train trên preference
  dataset cố định với reference cố định; các bài sau dùng preference
  của người hoặc reward kiểm chứng được cho toán, y khoa, code. Không
  bài nào dùng execution của SQL ở client. Dùng: `ye2024openfedllm`,
  `wu2025fedbiscuit`, `zhu2026fedpdpo`, `jiang2026pfeddpo`,
  `nayak2026pubswap`, `guo2026fedgrpo`. Từ 2026-12-09 thêm hai bài
  federated cho agent, nơi client tự sinh bằng model hiện tại và tự
  đánh giá: `chen2026fedagent` (rollout trong environment của client,
  GRPO hoặc PPO) và `chen2025fedse` (chỉ giữ trajectory thành công,
  maximum likelihood); Table 1 thêm một hàng Fed-SE; 6.3.3 nối hàng
  "No preference term" với loại supervision của Fed-SE bằng một vế.
- 2.5.1 Positioning, với Table 1. Table 1 chỉ gồm method federated;
  mỗi ô mô tả method làm gì: task, supervision ở client, preference
  pair lấy từ đâu, objective, reference model. Đặt bài từ thiết kế
  federated của nó, nói một lần và ngắn: bước local của preference
  round là bước các bài centralized ở 2.4 cũng có, ghi nhận bằng lời
  trung tính như ở 1.4 (không dùng động từ nói bài này lấy từ hay đi
  theo các bài đó); trong federated training, label
  từ execution tính ở từng client trên database server không thấy,
  preference round bắt đầu sau warm-up, và mọi client sample từ global
  model của round, lấy nó làm reference. Không nhắc lại claim "first"
  (Introduction giữ, trỏ về 2.5), không nêu aggregation weight. Dùng:
  `checks/02_related_table1_rows.md`; limit 5 và 7.

Phải giữ:

- Mỗi subsection 2.1 đến 2.4 kết một lần bằng việc hướng đó còn thiếu
  gì so với bài toán; mỗi điểm thiếu chỉ nói một lần.
- CodeLutra mô tả một lần, ở 2.4.2. Table 1 chỉ gồm method federated.
- 2.1.2 không lặp lại motive của 1.1 (model on premises, small model):
  nói hướng này dựa vào gì và rằng nó train ở một chỗ. Ở 2.4.2, Liu et
  al., CodeDPO và self-consistency preference optimization mỗi bài một
  vế; bốn kết quả về likelihood term giữ nguyên (owner, 2026-12-08).
- Mỗi câu nói về một bài có fact row (`checks/02_related_rows.md`,
  `checks/02_related_table1_rows.md`).

### 3 Preliminaries (1.0 trang, văn khoảng 2,700 ký tự)

Mục tiêu: người đọc có bài toán, notation, và hai thứ method dùng lại
(FedAvg với LoRA, DPO), đủ để đọc Section 4 mà không mở tài liệu khác.

- 3.0 Đoạn dẫn. Bài toán, rồi FedAvg với LoRA và DPO.
- 3.1.1 Setting. K client, D_k, database ở client, không gì rời client,
  gold SQL bắt buộc; model là pretrained model đóng băng cộng adapter;
  prompt x dùng chung cho training, sampling và evaluation.
- 3.1.2 Execution và label. exec(y, d) chỉ tính được ở client giữ d;
  định nghĩa correct và incorrect.
- 3.1.3 Objective. Định nghĩa `θ⋆` là adapter tối đa hóa EX kỳ vọng
  trên database mới theo mục 2. Nối label của sample trên database
  train với quy tắc EX, rồi giới thiệu DPO + NLL là surrogate trên các
  pair có nhãn.
  Viết `F^t` cho mỗi round. Trong `T_w` warm-up rounds dùng objective
  FedAvg SFT (3.2). Trong preference rounds, các pair, reference và
  weight được xác định từ global model đầu round (4.5 đến 4.7).
- 3.2.1 LoRA và một round FedAvg. Adapter là phần model duy nhất được
  train và gửi. Server gửi adapter, client train local, server average
  có trọng số (Eq. average). Dùng `hu2022lora`, `mcmahan2017fedavg`.
- 3.2.2 FedAvg SFT. Loss local là NLL trung bình theo token của gold
  SQL (Eq. SFT), trọng số n_k. Không nhắc lại nhận xét của 1.2 (gold
  SQL không được execute); prompt, kể cả ba row mẫu mỗi bảng trên
  Spider, được mô tả ở Section 5.
- 3.3.1 DPO. Một pair (y+, y-), reference model,
  loss DPO (Eq. DPO) và loss làm gì. DPO cần pair và reference; Section 4 nói hai
  thứ này đến từ đâu. Dùng: `rafailov2023dpo`.

Phải giữ:

- Chỉ phần method thật sự dùng. Notation như v1, bảng ký hiệu ở
  `TERMS.md`; objective theo mục 2 của file này.
- Database vào loss của FedAvg SFT chỉ qua prompt (câu này ở 1.2 và
  Fig. 1, Section 3 không nhắc lại); không nói "chỉ
  schema" (prompt Spider có ba row mẫu mỗi bảng, `checks/01_checks.md`,
  mục 1). Câu phủ định giới hạn ở gold SQL và query của model: gold SQL
  không được execute, model không sinh query nào; không viết "không
  query nào được execute".

### 4 Method (3.2 trang, có Fig. 2 và Algorithm 1, văn khoảng 6,300 ký tự)

Mục tiêu: người đọc theo được một preference round từ sampling tới
aggregation, biết mỗi bước làm gì và vì sao, và tái hiện được nó với
Algorithm 1.

- 4.0 Đoạn dẫn. Một câu: method thêm gì vào federated Text-to-SQL.
- 4.1.1 Overview, với Fig. 2. Hai loại round khác nhau ở vai trò của
  gold SQL: ở warm-up round nó là target, ở preference round nó được
  execute để label sample. Bốn bước của preference round, khớp số bước
  trên Fig. 2. Giá trị mặc định: T = 4, T_w = 2, N = 10, M = 2.
- 4.2.1 Warm-up round. Là round FedAvg SFT của 3.2. Vì sao cần: một
  pair cần một sample correct; sample từ pretrained model thì 4,035
  trong 9,428 câu hỏi BIRD không có sample correct nào, sau 2 warm-up
  round còn 2,698.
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
- 4.4.2 Trường hợp câu hỏi không cho pair. Database không có row (có ở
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
- 4.6.1 Loss. Loss của một pair là DPO loss của Eq. DPO với reference
  là global model của round, cộng lambda lần NLL term trên sample
  correct (Eq. loss; từ 2026-12-09 không còn Eq. margin và ký hiệu m); beta = 0.1, lambda = 1. Cite ở NLL term:
  `pang2024irpo`, `tao2024codelutra` (DPO đã cite ở 3.3).
- 4.6.2 Vì sao hai term và vì sao reference này. DPO term là term duy
  nhất dùng sample incorrect, nhưng chỉ ràng buộc hiệu của hai
  log-ratio; NLL term giữ likelihood của sample correct. Reference là
  global model của round, nêu ở 4.6.1 (mọi client dùng chung). Không
  đối chiếu lại với FedDPO và không ghi công lại việc làm mới pair: cả
  hai đã ở 1.3 (cold read r5). Không có câu về execution reward online
  (cắt ngày 2026-12-08: bài không có kết quả nào về nó, và 7.4 nêu nó
  là một next step).
- 4.7.1 Aggregation. Client upload adapter và số pair; server average
  theo số pair (Eq. average với p_k^t), như FedAvg cân theo số example
  local.
- 4.7.2 Communication và chi phí. Sample, execution result, label và
  pair ở lại client; communication mỗi round bằng FedAvg SFT. Chi phí
  thêm là computation ở client: sinh và execute N n_k sample, rồi một
  epoch trên các pair; trỏ tới 6.4. Câu cuối trỏ tới Algorithm 1,
  không kể lại các dòng của nó (mục 4.8 cũ gộp vào đây, 2026-12-08).

Phải giữ:

- Mỗi bước theo thứ tự: làm gì, vì sao, rồi phương trình. Ví dụ của
  Fig. 1 được kể một lần, ở 1.4; sampling, labeling và pairing trỏ tới
  hình (2026-12-08).
- Số bước trên Fig. 2 khớp 4.3 đến 4.6.
- 4.1 nói bước nào trả lời từng challenge trong ba
  challenge của 1.3 (label tính ở client: 4.3 đến 4.5; đầu training ít
  sample correct: 4.2; pair và reference cũ đi: 4.5 và 4.6), để Method nối
  tiếp Introduction (owner, 2026-12-08). Pointer tới 4.3 đến 4.6 đã có
  ở danh sách bốn bước nên không lặp lại trong cùng đoạn; Fig. 2 được
  trỏ ở 4.1, các bước sau gọi tên bước mà không trỏ lại hình.
- Mỗi câu mang một định nghĩa hoặc một bước; danh sách ký hiệu sau Eq.
  loss tách thành vài câu. Từ của code ("execution reuse", "the
  labeler") không xuất hiện.
- Làm mới pair và reference cùng lúc không được nói là thiết kế riêng
  của bài (`checks/01_checks.md`, mục 3). CodeLutra chỉ được cite ở
  objective.

### 5 Experimental setup (1.8 trang, văn khoảng 4,500 ký tự)

Mục tiêu: người đọc biết mỗi RQ được kiểm thế nào, và đủ chi tiết để
tái hiện.

- 5.0 Đoạn dẫn. Một câu: section nêu những gì, không liệt kê pointer.
- 5.1.1 Research questions. Bốn RQ thành list, mỗi RQ trỏ subsection
  của Section 6 trả lời nó.
- 5.2.1 Dataset. BIRD train và BIRD dev; Spider train và Spider test;
  Spider dev cùng Spider-Syn, Spider-Realistic, Spider-DK cho model
  train trên Spider; database của train và evaluation rời nhau. Mô tả
  ba tập biến thể theo abstract của chúng (`checks/04_checks.md`, mục
  2). Không câu nào về nơi chọn setting: T và T_w là budget cố định
  ở 4.1, mọi hàng báo global model sau round cuối, Table S6 in EX từng
  round (owner, 2026-12-07; thay quyết định 2026-12-06; R13). Dùng:
  `li2023bird`, `yu2018spider`, `gan2021spidersyn`,
  `deng2021realistic`, `gan2021spiderdk`.
- 5.2.2 Partition. Mỗi database cùng mọi câu hỏi của nó nằm trọn ở một
  client. IID và non-IID đã viết đầy đủ ở 2.3.1. Setup chính của mỗi
  benchmark: 5 client, non-IID theo độ khó (database chia bốn nhóm theo
  tỷ lệ câu hard và extra hard, tỷ lệ của client trong mỗi nhóm rút từ
  Dirichlet với alpha = 0.1, theo label-distribution skew của
  NIID-Bench). Cho RQ2 trên BIRD train: IID là chia database ngẫu nhiên
  thành các phần bằng nhau ("an equal share"), và alpha = 0.5 với 5 và
  10 client. Mọi client tham gia mọi round. Chi tiết ở Section S2 và
  Table S1. Dùng: `li2022niidbench`.
- 5.3.1 Baseline SFT. No training, local SFT (chỉ BIRD), centralized
  SFT, FedAvg SFT, FedProx SFT (chỉ BIRD, mu = 0.01, default của code
  OpenFedLLM), mỗi baseline nêu nó là gì; phép so cho thấy gì thì nói ở Section 6.
  FedAvg SFT là cách
  train của federated Text-to-SQL đã có (Zhang et al. fine-tune với
  FedAvg, không có preference stage); hai round đầu của nó là warm-up
  round của method; trên Spider có thêm round thứ năm (Fig. 3, Table
  S4). Dùng chung model, adapter, prompt và decoding. Ba epoch cho local
  và centralized SFT. Control với setting của preference round để ở
  6.3.1. Dùng `zhang2023fl4sp`, `mcmahan2017fedavg`, `li2020fedprox`,
  `ye2024openfedllm`.
- 5.3.2 FedDPO. Preference dataset và reference cố định, chỉ DPO loss.
  Client không có preference data, nên FedDPO nhận các pair đã label
  bằng execution của preference round đầu của method (cùng warm-up
  model, sample, label và M); setting khác là của preference round, nên
  round đầu của nó là preference round đầu của method không có NLL
  term. Dùng: `ye2024openfedllm`; limit của A6.
- 5.4.1 Metric. EX của 3.1.2 tính trên prediction greedy, với time
  limit evaluation của từng benchmark; hai loại incorrect của 4.4 áp
  cho prediction, và prediction bị cắt ở token limit là execution
  error. Mức độ khó: nhãn của BIRD dev, script của Spider. Định nghĩa
  TS; official suite dùng cho Spider dev, Spider-Syn và
  Spider-Realistic; BIRD dev, Spider test và Spider-DK chỉ có EX. Không
  định nghĩa lại EX hay hai loại incorrect. Dùng `zhong2020testsuite`.
- 5.4.2 Cách báo kết quả. Chênh lệch điểm EX; exact McNemar test với
  Holm correction cho các so sánh chính ở Table S9. Đoạn 6.1.1 có một
  pointer ngắn tới cùng bảng. Dùng `mcnemar1947note`, `holm1979simple`.
- 5.5.1 Model và prompt. Qwen2.5-Coder-1.5B-Instruct, thêm hai model
  cho RQ2; không nhắc lại khoảng kích thước (đã ở 1.1). Prompt x của
  3.1: text `CREATE TABLE` của database; trên BIRD thêm evidence của
  câu hỏi; trên Spider thêm ba row mẫu mỗi bảng; theo prompt evaluation
  của Qwen2.5-Coder, vốn theo Chang và Fosler-Lussier; in ở Section S1
  (chat template và system message nói ở đó, không lặp lại). Việc cùng một prompt cho
  training, sampling và evaluation đã ở 3.1.1, không nhắc lại. Dùng:
  `hui2024qwen25coder`, `guo2024deepseekcoder`, `chang2023prompt`.
- 5.5.2 Training. Cấu hình LoRA, khởi tạo chung, server average từng
  factor; setting của SFT round và của preference round. CodeLutra được
  nêu tên một lần ở đây: N, temperature, beta, learning rate, số pair
  mỗi update, số epoch và weight decay theo bài đó; M = 2 đặt cạnh 10
  pair của CodeLutra, với lý do (M đặt số pair, nên đặt độ dài local
  training). Lambda = 1 không lấy từ CodeLutra (NLL ở đây lấy trung bình
  theo token). Dùng: `loshchilov2019adamw`, `tao2024codelutra`.
- 5.5.3 Evaluation và phần mềm. Greedy decoding, tối đa 256 token; một
  training run với seed 0; một GPU RTX A5000, các client của một round
  chạy lần lượt; phần mềm kèm version và nhà phát triển; danh sách đầy
  đủ ở Table S2 và S3. Dùng: `kwon2023vllm`.

Phải giữ:

- IID và non-IID định nghĩa một lần, ở 2.3.1; 5.2.2 chỉ dùng lại.
- FedDPO nhận các pair của preference round đầu của method; nói ở
  5.3.2 (limit của A6).
- CodeLutra được nêu tên một lần, ở 5.5.2.
- Chỉ nêu dữ kiện setup (owner, 2026-12-08). Cách chia partition nêu
  ngắn ở 5.2.2 kèm pointer tới Section S2; optimizer và schedule nêu
  ngắn ở 5.5.2 với hai learning rate và pointer tới Table S2, S3; phần
  mềm và version nêu ngắn ở 5.5.3 kèm pointer tới Table S3. Ngắn là ít
  dữ kiện, không phải dồn nhiều dữ kiện vào một câu: mỗi câu mang một
  dữ kiện hoặc một tập dữ liệu.
  Baseline nêu nó là gì, không kể vì sao chạy ("we also run a fifth
  round ... to test whether" thành dữ kiện). M = 2 nêu kèm lý do trong
  một vế. GPU và CPU viết đầy đủ ở lần dùng đầu tại đây.
- Section 5 không có float. Giá trị đã nêu ở Section 4 (T, T_w, N, M,
  beta, lambda, temperature và token limit của sampling) không lặp lại;
  5.5.2 chỉ nêu nguồn của chúng.

### 6 Results (5.0 trang, Table 2 đến 6, Fig. 3, văn khoảng 6,500 ký tự)

Mục tiêu: mỗi RQ có câu trả lời bằng lời, đọc được mà không cần mở
bảng; bảng mang các con số. Mỗi đoạn nêu phát hiện của nó, đưa vài số
mang phát hiện đó (nhiều nhất ba hoặc bốn giá trị) và trỏ tới bảng hoặc
hình. Viết lại ngày 2026-12-08 (owner): các bước cũ liệt kê số, và văn
đọc như đọc bảng.

- 6.0 Dẫn. Bốn RQ được trả lời theo thứ tự, và mọi kết quả là sau T = 4
  round trừ khi câu ghi khác: nói một lần ở đây, giữ trong caption,
  không lặp lại trong văn.
6.1 RQ1, effectiveness
- 6.1.1 Kết quả chính, với Table 2. Sau 4 round method cao hơn FedAvg
  SFT 6.19 điểm EX trên BIRD dev và 3.49 trên Spider test, ở mọi mức độ
  khó (bằng lời, không nêu số từng mức). Cao hơn FedDPO trên cả hai
  (3.26, 4.89) và cao hơn FedProx SFT trên BIRD, vốn ngang FedAvg SFT
  (bằng lời). Kết quả test, một câu: các chênh lệch này significant ở
  mức 0.05 theo exact McNemar test sau Holm correction (Table S9);
  không in p-value trong text. Dùng A1, A3, A6.
- 6.1.2 Centralized và local SFT, kể theo thang của Table 2. Không
  client nào train riêng mà đạt FedAvg SFT (bằng lời; khoảng giá trị ở
  Table 2). Centralized SFT trên gold SQL gộp chỉ cách FedAvg SFT dưới
  một điểm. Method cao hơn centralized SFT 5.47 và 3.17 điểm, và các
  chênh lệch này cũng significant (một vế, Table S9). Điều phép so này
  tách ra được nói ở đây, một lần, nơi có số (owner, 2026-12-08): gộp
  gold SQL của mọi client thêm chưa tới một điểm so với FedAvg SFT, còn
  execution label tính ở client thêm nhiều hơn thế. Trong limit của
  A5: không phải claim rằng federated training hơn centralized
  training. Dùng A5, A7.
- 6.1.3 Theo round, với Fig. 3. FedAvg SFT không tăng nữa sau round thứ
  ba; phạm vi nêu bằng chính các round (round 4 trên BIRD dev, round 4
  và 5 trên Spider test), không bằng một cụm rào. Từ cùng model, một
  preference round thêm nhiều hơn một SFT round nữa (BIRD +3.52 so với
  +0.98; số của Spider ở Table S6, pointer trong ngoặc và không kết
  đoạn). Dùng A2, A4.
- 6.1.4 Loại lỗi nào thay đổi, với cột Exec. errors của Table 2. Execution error giảm khoảng
  một nửa (268 xuống 128 trên BIRD dev, 173 xuống 84 trên Spider test).
  Incorrect result không giảm: một vế, trỏ Fig. S2; đây là chỗ duy nhất
  của bài nói điều này. Đoạn kết ở các con số: không có câu chỉ để dẫn
  sang 6.3. Dùng C1, C2.
  Từ 2026-12-09 đoạn nói thêm loại lỗi nào mất đi: phần lớn execution
  error của FedAvg SFT là cột có trong schema nhưng gắn sai bảng hoặc
  alias (220 trên 268 ở BIRD dev, 153 trên 173 ở Spider test); method hạ
  xuống 91 và 46 (Table S, causes; C8).
6.2 RQ2, client heterogeneity và phạm vi của gain
- 6.2.1 Partition, với khối trái của Table 3. Gain so với FedAvg SFT giữ
  trên cả bốn partition của BIRD train, từ 4.57 đến 6.19 điểm. Dùng D3.
- 6.2.2 Supervision theo client: trả lời vế thứ hai của RQ2; một hoặc
  hai đoạn. Câu mở nêu phát hiện bằng chính thứ được đo (ở mọi client,
  từ preference round đầu sang round thứ hai tỷ lệ sample correct tăng
  và tỷ lệ execution error giảm; số pair của một client phụ thuộc
  database của nó), không dùng danh từ trừu tượng và không liệt kê thứ
  đoạn sẽ đo. Các câu sau là bằng chứng của nó, theo thứ tự dưới đây,
  và không câu nào nói lại nó. Ở
  preference round đầu, execution error là phần lớn hơn của sample
  incorrect trên cả hai tập train (bằng lời, Table S4). Từ preference
  round đầu sang round thứ hai, ở mọi client tỷ lệ sample correct tăng
  và tỷ lệ execution error giảm, nhiều hơn so với sau một round không
  có preference term (bằng lời, Table S10). Số pair một client đóng góp
  phụ thuộc database của nó: client 4 của Spider train có nhiều câu hỏi
  nhất nhưng 1,648 trên 3,479 câu nằm trên database không có row, nên
  không cho pair. Weight của server ít ảnh hưởng: average theo số câu
  hỏi hoặc với weight bằng nhau làm EX lệch tối đa 0.20 (BIRD dev) và
  0.52 (Spider test) (Table S11). Dùng C6, C7, B6.
  Từ 2026-12-09 có đoạn thứ ba thuộc bước này: độ đồng thuận giữa update
  của các client (cosine trung bình từng cặp). Cùng xuất phát từ FedAvg
  SFT round 2, cùng setting của preference round, một round: thêm một
  round SFT 0.09 / 0.07, chỉ NLL term 0.08 / 0.04, FedDPO 0.34 / 0.34,
  method 0.31 / 0.27 (BIRD / Spider); 0.27 đến 0.35 ở preference round
  đầu của chín setup; FedAvg SFT 0.22 ở round 1 và khoảng 0 từ round 3,
  kể cả IID. Chỉ nêu phép so sánh có đối chứng này; không claim đồng
  thuận giải thích gain EX (D5).
- 6.2.3 Base model, với khối phải của Table 3 (không có cột pretrained model). Trên Spider test gain giữ ở
  model nhỏ hơn (+2.10) và model họ khác (+5.40); cả hai chênh lệch
  significant (một vế, Table S9). Dùng D1, D2.
- 6.2.4 Evaluation set, với Table 4. So với FedAvg SFT, EX cao hơn trên
  Spider dev và ba variant set (2.51 đến 3.92 điểm), TS cao hơn trên ba
  tập có suite chính thức (2.42 đến 3.67). Dùng D4.

6.3 RQ3, components
- 6.3.1 Training setting không giải thích được gain. Mở bằng điều hàng
  đó cho thấy: FedAvg SFT chạy tiếp với setting của preference round
  vẫn thấp hơn method 5.67 điểm trên BIRD dev và 3.12 trên Spider test
  (Table 5). Dùng B9.
- 6.3.2 Warm-up, với Tables 5 và 4. Mở bằng hiệu ứng: bỏ warm-up thì EX
  trên BIRD dev thấp hơn 3.06 điểm, và TS thấp hơn trên cả ba tập
  Spider có suite (3.20 đến 5.11 điểm). EX trên Spider test ngang nhau
  với 0, 2 và 3 warm-up round: một vế, trỏ Table S8; không kể tên tập
  nào có EX cao hơn khi bỏ warm-up (Table 4 in các ô đó). Phép thử ghép gold SQL
  với sample incorrect cho câu hỏi không có sample correct (39.24 so với
  41.85, B8) nằm ở Section S5 từ 2026-12-09, không ở bài chính. Đoạn về cấu trúc
  query bị test suite loại (bước 6.3.2.1 cũ) chuyển sang Section S5.
  Dùng B5, B8.
- 6.3.3 Hai loss term, sau 4 round. Bỏ preference term thì EX thấp hơn
  3.52 điểm trên BIRD dev và 1.26 trên Spider test, và còn nhiều
  execution error hơn (228 so với 128; 126 so với 84). Bỏ NLL term thì
  EX thấp hơn 0.65 và 1.35 điểm; trên Spider test preference round đầu
  không có nó rơi dưới model xuất phát (73.59 so với 74.10). Không có
  vế nào về incorrect result. Dùng B3, B4.
  Từ 2026-12-09 preference term có thêm loại lỗi của nó: bỏ nó thì phần
  lớn lỗi gắn sai schema còn lại (181 và 108, so với 91 và 46 của
  method; C8). Output hỏng (syntax error) không thuộc về NLL term một
  mình: hàng bỏ NLL term mà vẫn làm mới pair không có (5 và 6); nó thuộc
  về FedDPO và được kể ở 6.3.4.
- 6.3.4 Làm mới pair và reference, đọc cùng NLL term như bốn tổ hợp
  (sửa 2026-12-09; B1, B10, C8). FedDPO không có cả hai. Mở bằng BIRD
  dev: làm mới thêm 2.61 điểm dù có hay không có NLL term, NLL term
  thêm 0.65, cộng lại đúng khoảng cách 3.26 tới FedDPO. Spider test:
  khoảng cách tới FedDPO là 4.89; riêng NLL term lấy lại 4.71, riêng
  việc làm mới lấy lại 3.54, nên khi đã có NLL term thì làm mới không
  đổi EX ở đó. Syntax error cùng hình: 23 và 50 ở FedDPO, không quá 9
  ở ba hàng còn lại (Table S, causes). Không câu nào đứng riêng cho
  hiệu 0.18 trên Spider test.
- 6.3.5 So với preference round tại một site, với Table 5. Kể từ phía
  method: các round federated đạt EX trên Spider test cách cùng các
  preference round chạy trên data Spider gộp tại một site 0.75 điểm.
  Chỉ nêu cái đo được; cách đọc thuộc về 7.3. Không câu nào nói phép so
  chỉ chạy trên Spider (ô trống của Table 5 đã cho thấy). Dùng B7.

6.4 RQ4, cost
- 6.4.1 Communication, với Table 6. Một câu: mỗi client có update
  upload cùng một adapter 73.9 MB và một số nguyên như FedAvg SFT, so
  với 3,087.4 MB của full model. Dùng E1.
- 6.4.2 Computation. Một preference round có ba bước ở client: sampling
  và local training trên GPU, execution labeling trên CPU. GPU time qua
  4 round tăng 27% trên BIRD và 12% trên Spider. Execution labeling mất
  65.6 và 1.1 phút mỗi client qua hai preference round, báo riêng.
  Trên BIRD một số query chạy tới time limit của evaluation, và chúng
  quyết định thời gian labeling. Round thứ năm của FedAvg SFT trên Spider tốn GPU
  time hơn method mà vẫn thấp hơn 4.28 điểm. Số từng round ở Table S5.
  Dùng E2.

Phải giữ:

- Mỗi đoạn mở bằng phát hiện, viết bằng lời. Text chỉ đưa các giá trị
  OUTLINE nêu, không đưa ô nào khác của bảng; một dãy giá trị qua các
  hàng thì viết thành khoảng.
- Vì sao một phát hiện đúng thì thuộc về Section 7. Điều một phép so
  tách ra được nói trong một vế, ở nơi có số của nó (6.1.2, 6.3.1).
- Câu của field (owner, 2026-12-08). Phép so đã test (6.1.1, 6.1.2,
  6.2.3) dùng động từ mà các bài của field dùng khi một method tốt hơn
  method khác, không dùng động từ chỉ vị trí trên biểu đồ; ablation nêu
  EX giảm bao nhiêu. Phạm vi nêu bằng chính thứ nó bao gồm (các round,
  các baseline, các tập), không bằng một cụm rào. Một float hoặc một
  mục của Supplementary được trỏ một lần cho mỗi phát hiện (bảng hoặc
  section, không cả hai), trong ngoặc sau phát hiện, và pointer không
  bao giờ là câu cuối đoạn.
- 6.3.4 đọc Spider test qua bốn tổ hợp của NLL term và việc
  làm mới (B10);
  6.4.2 nói labeling chạy ở đâu và mất bao lâu (caption của Table 6 đã
  nói hai loại thời gian không cộng).
- Một kết quả null hoặc bất lợi là một vế, một lần, tại đoạn của nó;
  không nằm ở câu chủ đề và không nhắc lại ở đoạn khác.
- Mọi claim nằm trong limit của nó ở `CLAIMS.md`; chênh lệch tính bằng
  điểm. Kết quả test của các so sánh chính nói bằng lời ở 6.1.1,
  6.1.2 và 6.2.3; p-value chỉ ở Table S9. Ablation (6.3) đọc như
  chênh lệch quan sát được, không test.
- Caption gọi tên thứ float cho thấy và chỉ giải thích điều nhãn của
  float không tự nói được (ký hiệu, chữ đậm), như các bài federated
  trên CMC (owner, 2026-12-09); caption không lặp lại text.

### 7 Discussion (0.7 trang)

Mục tiêu: người đọc hiểu vì sao method hiệu quả, mỗi phần của thiết kế
đóng góp gì, và federation được gì với giá nào; phạm vi gom ở đoạn
cuối. Viết lại nguyên khối ngày 2026-12-08 (owner): bản trước dựng ba
trong bốn đoạn quanh một giới hạn và đọc như tự nêu điểm yếu, vì các
bước của nó được đặt tên theo limit của `CLAIMS.md`.

- 7.1 Vì sao supervision từ execution giúp ở chỗ SFT dừng lại. FedAvg
  SFT không tăng EX sau round thứ ba (6.1.3): train chỉ trên gold SQL
  không cho tín hiệu nào về các query sai của chính model. Preference
  term là term duy nhất dùng các query đó; có nó execution error giảm
  khoảng một nửa, bỏ nó thì còn nhiều execution error hơn (6.3.3), và
  thay đổi này xuất hiện ở mọi client (6.2.2). Diễn giải của bài, đánh
  dấu một lần: kết quả nhất quán với hypothesis của Introduction, rằng
  supervision tạo ra ở client và chỉ được chia sẻ qua các adapter được
  average làm model chung tốt hơn, với preference term là phần dùng
  các query sai của model. Dùng C1, B4, C6.
- 7.2 Hai lựa chọn thiết kế đóng góp gì. Đoạn mở bằng điều mỗi lựa chọn
  đóng góp; một kết quả được nhắc một lần, trong một vế kèm pointer, và
  không nói lại ở câu kế. Warm-up: train trên gold SQL trước cho nhiều
  câu hỏi có sample correct hơn (4.2), nên nhiều câu hỏi cho pair hơn;
  với warm-up EX trên BIRD dev và TS trên các tập Spider cao hơn
  (6.3.2). Diễn giải của bài, đánh dấu một lần và có câu riêng: gold
  SQL do người viết đúng trên mọi nội dung database, còn sample correct
  chỉ được kiểm trên một database, nên học từ gold SQL trước giúp các
  query model sinh ra đứng vững dưới test suite (số ở Section S5, trỏ).
  Làm mới pair và reference: pair theo lỗi của model hiện tại, nên giữ
  pair cũ làm EX trên BIRD dev giảm (6.3.4). Không câu nào nói
  preference round củng cố query sai, không câu nào nói chỗ dựa của
  warm-up "chỉ là" TS. Dùng B5, B1.
- 7.3 Federation được gì và tốn gì. Hai ý, mỗi ý đứng đầu một câu người
  đọc sẽ nhớ, không ý nào được dẫn vào như phần nói thêm. Execution
  label tính ở client thêm nhiều hơn việc gộp gold SQL: centralized SFT
  chỉ sát FedAvg SFT, method tốt hơn cả hai (6.1.2, không nhắc lại số).
  Các round federated đạt gần bằng cùng các preference round chạy trên
  data gộp (cách dưới một điểm EX, 6.3.5, không nhắc lại số) trong khi
  data ở lại client. Giá: thêm computation ở client; upload không đổi
  (6.4). Không rào "in this single comparison", không câu phòng thủ về
  federated so với centralized, không so sánh độ lớn của NLL term với
  bài khác. Dùng A5, B7, E1, E2.
- 7.4 Phạm vi và next steps, một đoạn ngắn, giữ như bản hiện tại: cần
  gold SQL và database chạy được; label, như EX, so kết quả trên một
  database; SQLite và tiếng Anh; tối đa 10 client, tất cả tham gia mọi
  round; privacy là data isolation. Next steps: partial participation,
  differential privacy cho adapter, aggregation tính tới khác biệt giữa
  pair của các client, so sánh với execution reward dưới federated
  GRPO. Dùng: `CLAIMS.md`, mục 5.

Phải giữ:

- Section 7 không đưa kết quả mới và không có con số nào ngoài số
  client ở 7.4; kết quả nhắc trong một vế, không kèm pointer về
  section của bài chính (từ 2026-12-09).
- Mỗi đoạn mở bằng điều method làm được. Mỗi diễn giải đánh dấu là của
  bài một lần và không rào thêm; không câu nào nêu nguyên nhân như đã
  được chứng minh (`CLAIMS.md`, C5); không diễn giải nào trái với ví dụ
  hay định nghĩa của chính bài.
- Giới hạn chỉ ở 7.4. Không câu nào nhượng bộ, phòng thủ hay tự hạ kết
  quả; không câu nào nói incorrect result giảm.

### 8 Conclusion (0.3 trang, hai đoạn ngắn)

Mục tiêu: người chỉ đọc Conclusion biết bài đề xuất gì, đạt gì và rút ra
điều gì. Viết lại ngày 2026-12-08 (owner, sau lượt đọc toàn bài): bản cũ
104 từ, không có số, lặp câu cuối abstract và future work của 7.4, mỏng
hơn Conclusion của các bài CMC và hơn outline của thầy.

- 8.1 Bài đề xuất gì, một câu, cơ chế chỉ là một vế (không lặp câu
  method của abstract): FedExec-SQL biến việc execute SQL ở client
  thành supervision cho training. Đạt gì: sau cùng số round, EX cao hơn
  FedAvg SFT 6.19 điểm trên BIRD dev và 3.49 trên Spider test;
  execution error giảm khoảng một nửa; cost là thêm computation ở
  client, upload không đổi. Việc còn lại, một câu: label mỗi sample
  trên nhiều nội dung của database ở client, như test suite làm lúc
  evaluation. Bài học kết đoạn: database ở client là nguồn supervision
  mà federated SFT bỏ qua, và supervision này thêm nhiều hơn việc gộp
  gold SQL (A5).

Phải giữ:

- Hai số EX, không số nào khác. Đoạn kết bằng bài học; hướng future
  work duy nhất (rút từ kết quả của bài và khác danh sách ở 7.4) đứng
  trước nó (owner, 2026-12-08, buổi tối; thay cho "câu kết là future
  work" cùng ngày: câu cuối của bài khi đó nêu một giới hạn). Không
  claim nào ngoài limit của `CLAIMS.md`: không nói incorrect result
  giảm.
## 5. Floats

Đánh số theo thứ tự nhắc lần đầu.

| Số | Nội dung | File |
|---|---|---|
| Fig. 1 | một câu hỏi, hai cách train | `fig_idea` |
| Table 1 | các method federated gần nhất, theo thuộc tính | viết cùng Section 2 |
| Fig. 2 | overview: warm-up round và preference round | `fig_method_overview` |
| Algorithm 1 | training procedure | `sections/S3_algorithm.tex`, nằm trong 4.7 |
| Table 2 | các dòng chính, BIRD dev và Spider test: EX, EX theo mức độ khó, số execution error | `tab_main` |
| Fig. 3 | EX theo round | `fig_rounds` |
| Table 3 | partition khác (BIRD dev); model khác (Spider test) | `tab_federated`, `tab_models` |
| Table 4 | EX trên Spider dev, Syn, Realistic, DK và TS trên dev, Syn, Realistic | `tab_robust` |
| Table 5 | ablation, BIRD dev và Spider test | `tab_ablation` |
| Table 6 | cost mỗi round và tổng | `tab_cost`, chuyển về từ Supplementary |

Supplementary Materials (`supplement.tex`), 10 trang từ 2026-12-09 (trước
là 12; owner: chỉ giữ thứ bài chính dựa vào và thứ cần để tái hiện, code
sẽ công bố): S1 prompt (Fig. S1); S2 federated setup (Table S1); S3
setting và phần mềm (Table S2, S3); S4 execution labeling, time limit và
cost theo round (Table S4); S5 EX theo round (Table S5), nguyên nhân
execution error (Table S6), warm-up schedule kèm gold SQL pair (Table
S7), phân tích test suite; S6 test của các so sánh chính (Table S8) và
bảng theo seed (Table S9); S7 label ở từng client (Table S10), EX theo
ba aggregation weight (Table S11), độ đồng thuận (Table S12). Phần đã
rời Supplementary nằm ở `paper/notes/REBUTTAL_NOTES.md`.

## 6. Open

1. Phản hồi mentor trong email report tiếp theo. Nêu gold SQL bắt
   buộc, chi phí tính toán tăng, method có warm-up và lý do gom thành
   ba contributions. Xem `paper/notes/MENTOR_FEEDBACK_V1.md`.
2. Số còn chờ: bảng "Số còn chờ" ở cuối mục này. Mỗi dòng ghi số đó
   đến từ line nào của queue và vào đoạn, bảng, claim nào của bài.
3. Citation. Hai bài CMC ở R12 của `paper/notes/REBUTTAL_NOTES.md`
   chưa kiểm.
4. Fig. 2 giữ warm-up round và ghi loss như Eq. loss; không dùng hình
   minh họa của mentor (`MENTOR_FEEDBACK_V1.md`). Số bước trên Fig. 2
   phải khớp bốn bước của 4.3 đến 4.6.
5. Trước khi nộp: thứ tự cite bảng lần đầu; không line number trong
   supplement; khối tác giả, DOI placeholder và footer của template;
   bốn statement đang ghi "To be completed" (để trống, owner); nơi đặt
   code công bố; khai báo công cụ AI ở Acknowledgment ghi đủ mọi công cụ
   đã viết text, kèm version.

Số còn chờ. Danh sách máy ghi là `generated/missing.txt` (`make
numbers` viết lại mỗi lần chạy); ô chưa có số in `??` trong bảng của
bài. Khi một dòng về: `make numbers`, `make`, đọc lại đoạn dùng số đó,
sửa dòng claim trong `CLAIMS.md`, rồi xóa dòng khỏi bảng này.

| Số | Line trong queue | Dùng ở | Claim | Trạng thái |
|---|---|---|---|---|
| FedAvg SFT round 5 trên BIRD dev (ngang GPU time với 4 round của method) | `bird_more/sft_5` | ý ở đoạn 6.1.3 (thêm round SFT không đuổi kịp, như Spider round 5), Table S theo round | A2 | trong queue (khoảng 19:30 ngày 2026-12-09) |

Ba ô của Table 5 đã về (2026-12-07). Block 3 round được giữ trong bảng
(ở 3 round hai biến thể loss train trên cùng sample và pair); từ
2026-12-08 đoạn 6.3.3 đọc số sau 4 round và, với NLL term, preference
round đầu trên Spider test. Đối chiếu preference rounds tại một site
thuộc 7.3.
