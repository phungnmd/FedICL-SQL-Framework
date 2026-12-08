# Câu hỏi reviewer có thể đặt

Tư liệu cho thư trả lời reviewer, gom từ các cold read của bản v1. File
này **không phải input khi viết bài**: bài không viết để trả lời trước
từng câu ở đây (`AGENTS.md`, Writing). Số section, số bảng và mã claim
trong cột phải là của bản v1 (commit `a314656`); đối chiếu lại với
`OUTLINE.md` và `CLAIMS.md` khi dùng. Thêm ba câu chưa có hàng riêng:
FedAvg SFT round 5 đến 7 trên BIRD ở cùng GPU time (chưa chạy); baseline
federated GRPO (chưa chạy, chưa đo VRAM); preference round chạy riêng ở
từng client trên BIRD (`bird_local_k2`, đang để ngoài queue).

| # | Câu hỏi | Paper trả lời ở đâu, còn thiếu gì |
|---|---|---|
| C1 | FedExec-SQL là gì ngoài CodeLutra chạy trong FedAvg? Client có database, gold SQL và model nên tự chạy được vòng lặp đó; federation thêm gì? | Section 1 (novelty so với FedAvg SFT và FedDPO); Section 2.2 và Table 1 (so với CodeLutra, một lần); Local SFT ở Table 3 và hàng pooled clients ở Table 4 (chờ GPU). Hàng "preference rounds chạy riêng ở từng client" trên BIRD đã queue ngày 2026-11-28 (`bird_local_k2`) |
| C2 | Cấu hình mặc định chỉ có một lần dựng lại pairs (hai preference round). Hàng "Fixed pairs and reference" đổi pairs và reference cùng lúc | B1 và B2: trên BIRD pairs và reference cố định thấp hơn 2.61 (p 5.7e-4), round thứ hai thêm +2.54; trên Spider ngang nhau. Tách pairs khỏi reference cần một hàng mới (khoảng 8 giờ GPU, ước lượng); chưa đề xuất chạy |
| C3 | Trọng số theo số pair giảm trọng số của client mà model sai hết hoặc đúng hết; số pair còn tiết lộ model làm tốt đến đâu trên data của client | B6: ba cách tính trọng số cho kết quả ngang nhau. Section 6.2 giờ nói: trọng số theo số câu hỏi thì không gửi pair count và EX sau một preference round không khác. Đổi mặc định sang số câu hỏi là đổi method, bạn quyết |
| C4 | Trung bình riêng hai ma trận của LoRA không bằng trung bình tích của chúng | Chưa trả lời; chưa kiểm OpenFedLLM ở điểm này (cùng A35) |
| C5 | Preference term là tổng theo token ($\beta$ = 0.1), NLL term là trung bình theo token ($\lambda$ = 1): cân bằng giữa hai term đổi theo độ dài query | Chưa trả lời; không có ablation. NLL term của Pang et al. cũng chuẩn hoá theo độ dài |
| C6 | Câu hỏi không sinh pair không được train trong preference round: 3,551 của 9,428 câu BIRD ở preference round đầu (2,698 all-incorrect, 416 all-correct, 437 không có label); nhóm all-incorrect là các câu khó nhất | Section 3.6 nói hệ quả; B8 (gold SQL làm correct side với $T_w$ = 0 không tăng EX); A3 (gain ở mọi difficulty level); số theo round ở Table 8 |
| C7 | FedDPO chạy sau 2 warm-up rounds, trên pairs đầu của method, và round thứ hai train lại trên cùng pairs: baseline yếu vì lịch train? FedDPO từ pretrained model thì sao? | Section 4 nói cái gì lấy từ OpenFedLLM (pairs cố định, reference cố định, không NLL) và cái gì là của ta; A6; hàng "Fixed pairs and reference" (giữ NLL). Không có hàng FedDPO từ pretrained model |
| C8 | Một training seed và một lần rút partition (split seed 42); McNemar chỉ nói về mẫu câu hỏi test | Section 4 nói test là gì; seed thứ hai cho hai hàng chính trên BIRD (chưa chạy); limitation 6 |
| C9 | Không có validation split: T, $T_w$, learning rate chọn trên dữ liệu nào? Baseline có được tune như method không? Local và centralized SFT train 3 epoch, FedAvg SFT 4 round mỗi round 1 epoch | Section 4 nêu nguồn: recipe SFT của SPFT-SQL (appendix A.4: lr 2e-4, 3 epoch), settings của preference round theo CodeLutra (Table 4). T = 4 và $T_w$ = 2 không có nguồn |
| C10 | Preference round dùng learning rate 5e-5, SFT round dùng 2e-4: FedAvg SFT ở learning rate thấp có lấy lại một phần gap không? | Hàng "without the preference term" chạy cùng settings của preference round (B4). Không có hàng FedAvg SFT ở 5e-5 (A34) |
| C11 | "Cùng số round" là cân communication, không cân compute | Table 8: BIRD 879 so với 692 phút GPU, cộng 327 phút label trên CPU. Spider: 5 round FedAvg SFT tốn 620 phút so với 555 và vẫn thấp hơn 4.28. Round 5 của FedAvg SFT trên BIRD chưa chạy (A34) |
| C12 | EX nhận một query sai nếu nó trùng kết quả với gold SQL trên database đó; gain trên BIRD có bao nhiêu là thật? | C4: suite sinh cho BIRD dev, gain 4.89 dưới test-suite accuracy (6.19 dưới EX); C3 in số dưới suite cạnh số EX; D4 trên Spider; limitation 5 |
| C13 | Preference term và NLL term mỗi cái thêm gì về EX? | B4: trên BIRD ở 4 round, không có preference term thấp hơn 3.52 (significant), execution error 228 so với 128, nhưng method có nhiều incorrect result hơn. B3: bỏ NLL thì Spider thấp hơn 3.87; BIRD thấp hơn 1.24 (không significant; -0.13 dưới suite). Hàng `bird_nonll` ở 4 round đang chờ |
| C14 | Vì sao DPO pairs mà không federated GRPO với execution reward? Mức 48.76 trên BIRD dev thấp hơn các hệ SLM một site (reader nhớ mức 60) | Không có hàng GRPO; paper so trong cùng setup, không so mức. Chưa có câu nào nói vì sao chọn DPO; bạn quyết có nói hay không |
| C15 | Vì sao nhiều tổ chức train chung khi mỗi bên tự fine-tune được open model? | Section 1, đoạn 2: một tổ chức có ít database và ít cặp question-SQL |
| C16 | Label phụ thuộc time limit và máy chạy: 87 và 92 gold SQL của BIRD train quá limit ở hai preference round; 350 gold SQL lỗi khi chạy | Section 4 in các số; nguyên nhân của 350 lỗi chưa được phân loại |
| C17 | Setup IID vẫn lệch (tỉ lệ câu hard 34 đến 52%, cỡ client 1,298 đến 2,028); cột "Hard or extra" của Table 2 áp cho BIRD train, vốn dùng thang simple, moderate, challenging | Section 4.2 phải nói rõ; Appendix B có `\setting{split.hardness}`; kiểm lại tên cột của `tab_setups` |
| C19 | Model 0.5B: margin nhỏ hơn (+2.10 so với +3.49); vì sao? | Paper không nêu lý do. Số theo round của model này chỉ có trong notes, trên Spider dev; muốn nêu thì cần macro |
| C20 | Spider-DK: method không warm-up (67.10) cao hơn method (63.55), p 0.032, không significant sau Holm | Table 7 in ô này; B5 |
| C21 | Warm-up để làm gì: trên Spider số câu sinh pair giảm sau warm-up và EX ngang với $T_w$ = 0 | Section 3.4 in đủ bốn loại câu hỏi trên BIRD (cộng bằng 9,428) và một câu về Spider: số câu sinh pair giảm 4,454 xuống 4,013. Section 5.3 trả lời bằng B5 (A47) |
| C22 | Số câu hỏi BIRD mà cả mười sample đều đúng nhảy từ 416 lên 3,016 sau một preference round: sample ở temperature 1 có mất đa dạng không? | Chưa trả lời; đo được từ file samples |
| C23 | Thời gian là tổng năm client chạy lần lượt trên một card, không phải wall-clock của một round | Caption Table 8 |
| C24 | Không có ablation theo $M$, $N$, $\beta$, $\lambda$; gold SQL làm correct side chỉ chạy với $T_w$ = 0 | Paper chỉ nêu lý do của $M$: số pair đặt độ dài local training. $M$ = 10 trên BIRD tốn khoảng một ngày GPU mỗi round (ước lượng) |
| C25 | Hàng "Clients pooled" không chỉ bỏ federation: train gộp đổi cả thành phần batch và số optimizer step | Khi hàng về, câu của nó nói rõ cái gì giữ nguyên |
| C26 | Preference round đổi gì là theo loại sample sai trong pairs: hàng "Fixed pairs and reference" có ủng hộ không? | Trên BIRD có, theo số đếm (pairs round đầu: 56% có sample sai là execution error; pairs dựng lại: 25%); trên Spider không. Chỉ viết "consistent with" |
| C27 | Chạy SQL do model sinh trên database nội bộ của client: load, query chạy lâu (một fresh reviewer: time limit là điểm có thể bị lợi dụng, nên chạy trên bản sao) | Section 3.5 giờ nói database mở read-only và có time limit. Chưa nói về load hay bản sao |
| C28 | Phần lớn gain là bớt execution error; một bộ lọc execution lúc inference (chạy query, sinh lại khi lỗi) có lấy lại gain mà không cần train không? | Chưa có trong record. Một hàng chỉ evaluate trả lời được; nếu không chạy thì nêu ở Section 6 |
| C29 | Loại câu hỏi trên database rỗng khỏi pair construction bỏ cả negative hợp lệ (execution error vẫn là execution error) | Chưa trả lời |
| C30 | Việc của lượt đọc toàn bài | Tên biến thể không warm-up khác nhau giữa các bảng và text; -2.61 xuất hiện ở hai so sánh khác nhau (cả hai đúng); hàng của model chính in ở ba bảng |

## Thêm từ referee report và review ngày 2026-12-01

Lọc từ `review.md` và report của referee trước khi xóa hai file. Số và
tên bài do reviewer giả lập đọc được ghi "chưa kiểm" khi notes chưa có.

| # | Câu hỏi | Notes đang có gì |
|---|---|---|
| R1 | SFT của bài thấp hơn SFT đã công bố cho cùng model (SPFT-SQL, Table 1: 78.0 Spider test, 44.3 BIRD dev; pretrained 72.3 và 40.6, của ta 68.05 và 29.47): prompt hay decoding? | `paper/notes/sft_level_scan_2026-12-01.md` |
| R2 | Trên BIRD, 55 trong 95 câu tăng thêm là prediction đúng theo EX nhưng đọc bảng hoặc cột khác gold SQL (136 lên 191) | Số ở `CLAIMS.md`, phần notes only; suite sinh cho BIRD dev cũng ở notes. Reviewer đòi kiểm tay khoảng 100 câu: chưa làm |
| R3 | Câu hỏi cùng database không độc lập: gain có do vài database không? Đòi chênh lệch EX theo database, khoảng tin cậy theo cụm | S11 in số database thắng/thua và leave-one-database-out. Bootstrap theo database (`tools/by_database.py`, 10,000 lần, seed 0): BIRD dev [+4.06, +8.83], Spider test [+1.78, +5.26]; sign test 10/10 (p 0.002), 25/29 (p 0.0001) |
| R4 | Evaluator của Spider: phiên bản, `plug_value`, `keep_distinct`; EX của Spider test là trên một database | Chưa ghi trong notes; kiểm config khi viết Section 5.4 |
| R5 | Gold SQL trả tập rỗng trên database có dữ liệu: mọi sample trả rỗng đều thành correct. Có bao nhiêu câu train như vậy? | Chưa đếm; đếm được từ file labels |
| R6 | Baseline federated ít: FedProx chỉ trên BIRD, không có server optimizer thích nghi (Zhang et al. thấy FedOPT hơn FedAvg nhiều; số 62.55 của họ có Lorar) | Không chạy thêm; centralized SFT chặn trên mức các biến thể SFT đạt được trên Spider |
| R7 | Method còn tăng ở round 4, vì sao dừng ở T = 4? FedAvg SFT có round 5 trên Spider, method thì không | Không có round 5 của method |
| R8 | Federation trong bài không gây hại: IID bằng alpha 0.1, một site 78.95 so với 78.20. Bài không thử heterogeneity làm FedAvg SFT giảm | FedAvg SFT trên BIRD dev: 42.57 (alpha 0.1), 42.50 (IID), 44.65 (alpha 0.5, 5 client); hàng 10 client của method đang chờ; không có partition theo domain |
| R9 | Biến thể không warm-up có bốn preference round so với hai: số preference round lẫn với điểm xuất phát | Chỉ so ở cùng tổng số round (`CLAIMS.md`, B5) |
| R10 | Các hàng ablation không có McNemar trong Table S5 | `generated/numbers.md` giữ p của mọi cặp |
| R11 | Client hoặc cả round có 0 pair thì server làm gì? DPO tính log-probability trên completion thô hay SQL sau khi extract? | Trả lời từ code (`pref_rounds.py`, `dpo.py`) khi viết Section 4 |
| R12 | Bài chưa cite: Jin et al. về lỗi annotation của BIRD (arXiv 2601.08778); FedEx-LoRA (arXiv 2410.09432); hai bài CMC 88(2), 2026 (Borovčak et al. về Text-to-SQL, Jiang et al. survey federated LLM) | Chưa kiểm cả bốn. Hai bài CMC đáng xem khi viết Related work |
| R13 | "We fixed all settings on Spider" (5.2): split nào? Nếu là Spider test thì kết quả chính trên Spider đã tune trên test (cả hai cold reader, 2026-12-06) | T_w chọn trên Spider dev, rounds và settings đọc trên Spider test (`checks/04_checks.md`); bài không gọi số nào là held-out; BIRD dev không dùng để chọn gì. Câu đã bỏ (owner, 2026-12-07): bài nêu T, T_w như budget cố định, báo model sau round cuối, Table S4 in EX từng round, như OpenFedLLM, ExCoT, OmniSQL (`LITERATURE.md` §1.19) |
| R14 | Weight theo số pair không đổi EX (tối đa 0.20 trên BIRD dev, 0.52 trên Spider test, sau preference round 1); warm-up và làm mới pair cùng reference đổi EX Spider test 0.18 | Số ở Section 6.2.2 và Table 4; weight theo số ví dụ là cách của FedAvg |
| R15 | Target và token mask của SFT (Eq. 4, gold SQL) và của NLL (Eq. 12, output nguyên vẹn) trong chat template; số sample theo lý do không có label ở mỗi round (Codex đọc toàn bài, 2026-12-06) | Trả lời từ code (`training/dataset.py`, `training/lora_trainer.py`, `training/dpo.py`, labels đã lưu) khi được hỏi |
| R16 | Baseline thiếu Lorar, cách re-weight aggregation theo mức giảm training loss mà Zhang et al. đề xuất cho federated Text-to-SQL (cả hai cold reader, 2026-12-08; một bên xếp major). Trong bài của họ FedAvg + Lorar 60.16 so với FedAvg 40.03 MacroAvg EM trên 8 dataset single-domain | Chưa chạy. Bài so với FedAvg SFT, FedProx SFT, FedDPO, centralized và local SFT; đổi aggregation weight của preference round làm EX lệch tối đa 0.52 (Table S9). Nếu reviewer hỏi: chạy FedAvg SFT + Lorar trên BIRD, 4 round, khoảng 11.5 h GPU (ước tính), cần thêm weight theo loss reduction vào bước aggregation |
| R17 | Hàng "Preference rounds at one site" chỉ có trên Spider; federation tốn bao nhiêu trên BIRD? (cả hai cold reader, 2026-12-08) | Spider test: 78.95 một site so với 78.20 federated (97 câu so với 81, p 0.26). Chưa chạy trên BIRD; hai preference round gộp client trên BIRD khoảng 14 h GPU (ước tính, theo `bird_k2`) |
| R18 | Label chỉ so kết quả trên một database: preference round có thêm sample "correct" sai nghĩa không? (một cold reader, 2026-12-08) | Table 4: khoảng cách EX trừ TS trên Spider dev là 7.16 với FedAvg SFT và 7.25 với method, tức method không làm tăng tỷ lệ prediction đạt EX mà rớt suite; không warm-up thì khoảng cách lớn hơn (6.3.2.1) |
| R19 | Vì sao preference pair mà không phải execution reward (GRPO)? Fed-GRPO đã federated (cả hai cold reader, 2026-12-08; một bên xếp major) | Chưa chạy GRPO. DPO chỉ cần một lượt sample và label mỗi round, rồi train trên pair cố định của round; GRPO sample và execute trong từng bước update (SLM-SQL: 6 rollout mỗi bước). Bài đã nêu lý do này ở 4.6 và ghi phép so sánh với federated GRPO là next step ở 7.3 (2026-12-08) |
