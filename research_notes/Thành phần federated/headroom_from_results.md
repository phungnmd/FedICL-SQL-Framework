# Federation đang mất gì, bỏ phí gì: đọc từ các record đã commit

2026-12-11. Câu hỏi: một thành phần chỉ có trong federated setting (dùng execution feedback tính ở client) có chỗ nào để cho thấy gain đo được không. Note này chỉ đọc record đã commit trong `fedicl-sql/` (round record, client record, prediction); không train, không chạy GPU.

Quy ước: số có dấu † là số tính trong session này từ file nêu ở dòng "Nguồn" ngay dưới bảng, không phải bảng đã commit. Số không có dấu † lấy thẳng từ `paper/manuscript/generated/results.md` hoặc `LAB_LOG.md`. Script đọc nằm ở scratchpad của session (`/private/tmp/claude-501/s/281964724672/scratchpad/headroom/`), có thể mất khi máy dọn.

## 0. Tóm tắt

Ba số quyết định:

1. Federated so với một site (pooled), 5 client: BIRD dev sau 3 round 46.22 so với 45.89† (95 so với 90 câu, p 0.77†); Spider test sau 4 round 78.20 so với 78.95 (81 so với 97, p 0.26). Ở 5 client federation không mất gì đo được trên BIRD; trên Spider pooled nhỉnh hơn ở 3 trong 4 lần đọc nhưng không lần nào significant.
2. 5 so với 10 client (alpha 0.5, BIRD dev): method thấp hơn 2.48 sau 4 round (102 so với 64 câu, p 0.0039†). Khoảng cách đã có từ FedAvg SFT round 1 (-3.91†, p 2.8e-8†), preference round 1 thu hẹp còn -1.43† (p 0.12†), preference round 2 nới lại. Ở 10 client, update trung bình của server ngắn hơn 20% đến 36%† mỗi round trong khi độ đồng hướng giữa client như ở 5 client.
3. Trọng số server: đổi từ số pair sang số câu hỏi hoặc bằng nhau dịch EX tối đa 0.20 (BIRD) và 0.52 (Spider). Gain trên training data của mỗi client đi theo tỷ lệ câu mixed của chính client đó (tương quan trong từng line +0.53 đến +0.99† ở preference round đầu).

Kết luận: với 5 client tham gia đủ, record không để lại khoảng trống cho một thành phần ở server hay ở aggregation. Chỗ federation mất thật là số client (10 client, khoảng 2.5 điểm EX, một seed). Partial participation và đánh giá trên database của chính client chưa có record, nên chưa biết headroom ở đó.

## 1. Federated so với một site, theo từng câu hỏi (Q1)

Pooled = preference round của method chạy ở một site trên hợp của 5 client, cùng điểm xuất phát (FedAvg SFT round 2), cùng setting. BIRD pooled mới có round 1 (đánh giá commit lúc 10:32 ngày 2026-12-11), nên BIRD chỉ so được sau 3 round.

| Set, round | Federated | Pooled | Chỉ pooled đúng | Chỉ federated đúng | p |
|---|---:|---:|---:|---:|---:|
| BIRD dev, 3 | 46.22 | 45.89† | 90† | 95† | 0.77† |
| Spider test, 3 | 77.46 | 77.08 | 103† | 111† | 0.63† |
| Spider test, 4 | 78.20 | 78.95 | 97 | 81 | 0.26 |
| Spider dev, 3 | 75.05† | 76.98† | 67† | 47† | 0.075† |
| Spider dev, 4 | 77.66 | 78.34† | 46† | 39† | 0.52† |

Theo độ khó (chỉ pooled đúng / chỉ federated đúng)†:

| Set, round | Mức | Pooled / federated | p |
|---|---|---|---:|
| BIRD dev, 3 | simple | 51 / 50 | 1 |
| | moderate | 32 / 30 | 0.90 |
| | challenging | 7 / 15 | 0.13 |
| Spider test, 4 | easy | 8 / 3 | 0.23 |
| | medium | 33 / 32 | 1 |
| | hard | 26 / 25 | 1 |
| | extra | 30 / 21 | 0.26 |

Theo loại lỗi của bên sai†: BIRD 3 round, ở câu chỉ pooled đúng thì federated sai vì incorrect result 67, execution error 19, bị cắt 4; ở câu chỉ federated đúng thì pooled sai vì incorrect result 80, execution error 12, bị cắt 3. Spider test 4 round: 71 và 26 so với 60 và 21. Không bên nào thua theo một loại lỗi riêng.

Mức nhiễu để so†: hai seed của chính method trên BIRD dev bất đồng ở 139 đến 157 câu sau 3 round và 127 đến 129 câu sau 4 round; hai seed FedAvg SFT sau 4 round 109 đến 145 câu (seed 0 so với seed 1: 53 so với 85, p 0.008, tức hai line train riêng có thể lệch significant ở cỡ 2 điểm). Pooled so với federated bất đồng ở 185 câu (BIRD) và 214, 178 (Spider): nhiều hơn một chút so với hai seed, ít hơn nhiều so với method so với FedAvg SFT. Theo database, BIRD `card_games` nghiêng về federated (18 so với 4, p 0.004†), nhưng hai seed của method cũng lệch ở chính database đó (12 so với 2, p 0.013†). Trên Spider, câu chỉ pooled đúng ở round 3 và round 4 trùng nhau 35 trong 103 và 97†: câu đổi qua từng round.

Kết luận Q1: không có mất mát có cấu trúc. Trên BIRD federated bằng pooled. Trên Spider pooled cao hơn 0.68 đến 1.93 ở 3 trong 4 lần đọc, không lần nào p < 0.05; nếu có headroom thì cỡ dưới 1 điểm và chỉ trên Spider.

Nguồn: `experiments/eval_arms/results/eval_arms__s0__20261211T032743__*/predictions/fedpref_bird_pooled_sftr2_p2_dpo_ddl_r1_vllm_inproc.csv`, `...20261122T023449__*/fedpref_bird_sftr2_p2_dpo_ddl_a01_r1...`, `...20261128T191844__*` và `...20261128T211358__*` (pooled Spider r1, r2), `...20261117T195257__*` và `...20261118T004358__*` (method Spider r1, r2), các file Spider dev tương ứng, các file seed 1 và 2; độ khó BIRD từ `data/raw/bird/dev_20240627/dev.json`.

## 2. 5 so với 10 client (Q2)

Cùng 9,428 câu BIRD train, alpha 0.5, split seed 42; 10 client thì mỗi client giữ khoảng nửa số câu. Một seed.

EX trên BIRD dev theo round:

| Round | FedAvg SFT 5 | FedAvg SFT 10 | Δ | p | Method 5 | Method 10 | Δ | p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 (warm-up) | 38.59 | 34.68 | -3.91† | 2.8e-8† | | | | |
| 2 (warm-up) | 42.96 | 39.90 | -3.06† | 1.4e-5† | | | | |
| 3 (preference 1) | 44.46 | 40.68 | -3.78† | 8.5e-7† | 47.20 | 45.76 | -1.43† | 0.12† |
| 4 (preference 2) | 44.65 | 41.46 | -3.19 | 4.5e-5 | 49.22 | 46.74 | -2.48 | 0.0039† |

Bước tăng của mỗi preference round†: 5 client +4.24 (p 6e-5) rồi +2.02 (p 0.008); 10 client +5.87 (p 9.6e-11) rồi +0.98 (p 0.20). Hai line 5 client khác (alpha 0.1, IID) có preference round 2 tăng +2.54 và +1.96†.

Vậy: mất mát nằm ở warm-up FedAvg SFT, từ round 1. Preference round 1 gỡ lại hơn một nửa (từ -3.06 còn -1.43, không significant). Preference round 2 ở 10 client tăng ít hơn, khoảng cách lại thành -2.48.

Loại lỗi trên BIRD dev†: sau 3 round, 10 client có 182 execution error so với 99 (`no such column` 148 so với 74) và ít incorrect result hơn (650 so với 711); toàn bộ khoảng cách ở round 3 là execution error (câu chỉ 5 client đúng: 10 client sai vì execution error 34, incorrect result 68; chiều ngược lại: 12 và 68). Sau 4 round khoảng cách chuyển sang incorrect result (81 so với 54) và một phần execution error (20 so với 10).

Thống kê training của hai split:

| | Pref. 1, 5 client | Pref. 1, 10 client | Pref. 2, 5 client | Pref. 2, 10 client |
|---|---:|---:|---:|---:|
| Sample accuracy lúc đầu round (%) | 31.9† | 27.7† | 51.3† | 46.0† |
| Câu không có sample correct (%) | 29.3† | 32.6† | 27.0† | 28.1† |
| Câu mixed (%) | 62.5† | 59.9† | 38.8† | 47.3† |
| Pair | 11,780 | 11,300 | 7,320 | 8,922 |
| Rejected side là execution error (%) | 58† | 62† | 26† | 40† |
| Update mỗi client | 93 đến 204 | 21 đến 129 | 66 đến 117 | 15 đến 95 |
| Final margin, trung bình client | 1.53† | 0.92† | 0.91† | 0.69† |
| Norm update, trung bình client | 2.29† | 1.65† | 1.43† | 1.16† |
| Norm của update trung bình | 1.67† | 1.28 | 0.78 | 0.63 |
| Norm trung bình / norm client trung bình | 0.73† | 0.78 | 0.55 | 0.54 |
| Cosine trung bình giữa client | 0.34† | 0.35† | 0.07† | 0.10† |

FedAvg SFT warm-up†: round 1, 80 đến 177 update mỗi client so với 16 đến 97; norm client 6.48 so với 4.69; norm update trung bình 4.27 so với 2.97 (ngắn hơn 31%); tỷ số 0.66 so với 0.63; cosine 0.22 so với 0.24. Round 2: 3.07 so với 1.97 (ngắn hơn 36%), tỷ số 0.54 so với 0.46. Round 4: 2.76 so với 1.64, tỷ số 0.51 so với 0.40.

Đọc: ở 10 client mỗi client làm khoảng nửa số update, update của nó ngắn hơn, và update trung bình của server ngắn hơn 20% đến 36% mỗi round; độ đồng hướng (cosine, tỷ số norm) gần như nhau. Đây là thiếu tiến độ mỗi round, không phải client kéo ngược nhau. Server step 2 lấy lại 1.76 điểm cho FedAvg SFT 10 client nhưng làm method giảm ở cả hai preference round 10 client (LAB_LOG 2026-12-11), nên với preference round, kéo dài bước của server không phải cách sửa; record chưa phân biệt được nguyên nhân của round 2.

Nguồn: `audits/protocol_v2/fedpref_bird_sftr2_p2_ddl_alpha05_s0/` và `..._alpha05k10_s0/` (`dpo/round_{1,2}/round.json`); `experiments/federated/results/federated__fedavg__s0__3b4fdba01a5e__8257ad49__r{1..4}` (5 client) và `...75ac07dd95cc__7dd7872c__r{1..4}` (10 client), `metrics.json`; prediction `fedavg_bird_ddl_a05{,k10}_r*` và `fedpref_bird_sftr2_p2_dpo_ddl_a05{,k10}_r*`. Norm của update trung bình tính từ `delta_norms`, `pairwise_cosine` và trọng số; công thức khớp ba record `reagg_slr_*` tới chữ số thứ ba (1.2839 so với 1.2843; 0.4019 so với 0.4019).

## 3. Client bỏ lại gì trong một preference round (Q3)

Theo client (khoảng giữa client nhỏ nhất và lớn nhất), tỷ lệ trên số câu của client†:

| Setup, round | Mixed | Mọi sample correct | Không sample correct | Không label được (gold SQL lỗi hoặc timeout) |
|---|---|---|---|---|
| BIRD alpha 0.1, pref. 1 | 57 đến 68 | 4 đến 6 | 25 đến 38 | 0 đến 12 |
| BIRD alpha 0.1, pref. 2 | 34 đến 42 | 27 đến 37 | 22 đến 36 | 0 đến 12 |
| BIRD alpha 0.1, đầu round 3 | 26 đến 31 | 35 đến 47 | 21 đến 37 | 0 đến 12 |
| BIRD alpha 0.5, 10 client, pref. 1 | 45 đến 69 | 1 đến 4 | 22 đến 46 | 0 đến 29 |
| BIRD alpha 0.5, 10 client, pref. 2 | 35 đến 54 | 9 đến 28 | 18 đến 39 | 0 đến 29 |
| Spider alpha 0.1, pref. 1 | 51 đến 65 | 29 đến 42 | 5 đến 9 | 0 (database không có row: 0 đến 47) |
| Spider alpha 0.1, pref. 2 | 19 đến 31 | 63 đến 73 | 6 đến 9 | như trên |

Di chuyển qua round (toàn bộ BIRD alpha 0.1, seed 0)†: không có sample correct 2,698 → 2,437 → 2,454; mọi sample correct 416 → 3,016 → 3,880; mixed 5,877 → 3,533 → 2,647. Line k0 (từ base model, 4 preference round): không có sample correct 4,035 → 3,017 → 3,008 → 2,894. Spider: 573 → 628. Khoảng 26% câu BIRD train không bao giờ cho pair sau warm-up, và tỷ lệ này ổn định theo từng client (client 4: 37.9 → 36.2 → 37.0).

Câu không label được: 437 câu BIRD train có gold SQL lỗi hoặc timeout (350 lỗi, 87 timeout), và 335 đến 376† trong số đó nằm ở một client trong mọi split (alpha 0.1: client 5, 12.1%; IID: client 2, 13.9%; alpha 0.5: client 5, 13.2%; 10 client: client 2, 29.1%). FedAvg SFT vẫn train trên gold SQL của chúng.

Có scalar nào ở client đoán được update nào hữu ích không: probe re-aggregation dời trọng số tới 13.3 điểm phần trăm (equal, BIRD) và 10.8 (questions, Spider) mà EX chỉ dịch tối đa 0.20 và 0.52; hai model chỉ khác trọng số bất đồng ở 20 và 57 câu† (BIRD). Không có biến thiên EX nào để một scalar dự đoán ở 5 client. Trên training data, gain của một client (sample accuracy đầu round sau trừ đầu round này) đi theo tỷ lệ mixed của chính nó (trong từng line +0.53 đến +0.99†, ở preference round đầu; gộp 50 cặp client-round +0.52†), còn theo trọng số thì không nhất quán (-0.09 đến +0.73†). Pair-count weighting đã là trọng số theo câu mixed (2 pair mỗi câu mixed), tức method đã dùng chính scalar này ở server, và nó không hơn số câu hay bằng nhau.

Nguồn: `audits/protocol_v2/fedpref_bird_sftr2_p2_ddl_{alpha01,iid,alpha05,alpha05k10}_s0/dpo/round_*/round.json`, `fedpref_bird_base_p2_ddl_alpha01_ev3_s0`, `fedpref_sftr2_ddlrows_alpha01_s0`; `reagg_bird_sftr2_p2_ddl_alpha01_s0/r1/*.json`, `reagg_sftr2_ddlrows_alpha01_s0/r1/*.json`.

## 4. Preference round thứ hai (Q4)

BIRD alpha 0.1, seed 0 (seed 1 và 2 giống tới hai chữ số):

| | Pref. 1 | Pref. 2 |
|---|---:|---:|
| Pair | 11,754 | 7,066 |
| Rejected là execution error (%) | 56 | 25 |
| Update, tổng 5 client | 737† | 444† |
| Final margin, trung bình client | 1.48† | 0.65† |
| Final pair accuracy, trung bình client | 0.89† | 0.80† |
| Norm update, trung bình client | 2.20† | 1.39† |
| Norm của update trung bình | 1.68† | 0.81† |
| Tỷ số hai norm | 0.76† | 0.58† |
| Cosine trung bình | 0.31 | 0.05 |
| Product error tương đối | 0.0072 | 0.0039 |

Spider: pair 8,026 → 3,354; execution error 51% → 43%; cosine 0.27 → 0.04; tỷ số 0.72 → 0.61†.

Đọc:
- Round 2 có ít pair hơn 40% (BIRD) và 58% (Spider), update ngắn hơn, client gần như trực giao. Mỗi client vẫn kéo về phía database của mình: cosine trung bình của từng client với các client khác ở round 2 là 0.04 đến 0.06† (BIRD), không client nào lệch hẳn.
- Cosine giảm từ round đầu sang round sau ở mọi loại round, kể cả FedAvg SFT (0.22 → 0.04 → 0.01). Qua 23 preference round, cosine đi cùng tỷ lệ execution error ở rejected side (tương quan +0.92†), nhưng Spider round 2 có cosine 0.04 khi tỷ lệ đó vẫn 43%, nên tỷ lệ execution error không tự giải thích được. RFT (cùng pair, chỉ NLL) có cosine 0.08 ở round đầu: độ đồng hướng của round đầu đến từ preference term trên các pair này.
- Per-layer hay per-module: preference round record không có số theo layer (chỉ cosine và norm của cả adapter). FedAvg SFT record có norm của mean product và product error theo module, không có số theo client.

Nguồn: `round.json` như mục 3; `rft/round_{1,2}/round.json`.

## 5. Global model phục vụ từng client (Q5)

Record không có sample accuracy của local model sau local training (chỉ có pair accuracy và margin trên pair của nó, đo trong lúc train), nên không so được "local đạt bao nhiêu" với "global còn bao nhiêu". Thứ đo được là sample accuracy của global model trên data của mỗi client đầu round sau.

Gain sau một preference round (điểm %, đầu round 2 trừ đầu round 1)†:

| Setup | Gain theo client | Khoảng |
|---|---|---:|
| BIRD alpha 0.1, seed 0 | +21.1, +18.8, +22.9, +18.0, +20.5 | 4.9 |
| BIRD alpha 0.1, seed 1 và 2 | +18.1 đến +21.5; +17.9 đến +22.4 | 3.4; 4.5 |
| BIRD IID | +19.4 đến +21.3 | 1.9 |
| BIRD alpha 0.5, 5 client | +16.3 đến +24.6 | 8.3 |
| BIRD alpha 0.5, 10 client | +13.0 đến +22.4 | 9.5 |
| Spider alpha 0.1 | +10.5 đến +13.9 | 3.4 |
| BIRD RFT, cùng pair | +8.8 đến +9.9 | 1.1 |

Client gain thấp nhất ở mỗi setup là client có tỷ lệ mixed thấp nhất, hoặc chỉ kém client đó dưới 0.2 điểm gain (IID, seed 1); nó không phải client nhỏ nhất (alpha 0.1: client 4, trọng số 0.067, +17.9 đến +18.2 qua ba seed; 10 client: client 2, +13.0, có 29.1% câu không label được; client nhỏ nhất ở 10 client, trọng số 0.030, tăng +22.3). Không client nào bị global model phục vụ kém một cách nhất quán sau khi tính tỷ lệ mixed.

Pooled so với federated trên training data (Spider, đầu preference round 2, cùng 86,590 sample): sample accuracy 85.9† so với 84.1†; không có sample correct 530 so với 628; final margin 2.22 so với 1.28† (một trajectory 502 update so với client tối đa 148). Federation để mất khoảng 1.8 điểm độ khớp trên database của chính các client, trong khi EX trên Spider test, database mới, gần như bằng nhau. BIRD pooled round 2 chưa chạy nên chưa có số này trên BIRD.

Nguồn: `round.json` mục 3; `audits/protocol_v2/fedpref_pooled_sftr2_p2_ddlrows_s0/dpo/round_{1,2}/round.json`, `fedpref_bird_pooled_sftr2_p2_ddl_s0/dpo/round_1/round.json`.

## 6. Thứ khác trong record (Q6)

- Database ở client là thứ server không có. Ở round 2, update của client gần trực giao và cải thiện chủ yếu data của chính nó; trung bình FedAvg co mỗi phần riêng đó theo trọng số. Trên test set có database mới, cái mất đó không lộ ra; trên database của client nó lộ ra (1.8 điểm training-set accuracy ở Spider). Nếu bài đánh giá trên câu hỏi giữ lại của chính database client, đây là chỗ một thành phần federated có thể cho gain; với protocol hiện tại thì không.
- Mỗi round mọi client sample lại toàn bộ câu. Ở round 2, 32% (BIRD) và 67% (Spider) câu có mọi sample correct; các câu đó không cho pair nhưng vẫn tốn sample và label (label BIRD 159 đến 168 phút CPU mỗi round). Đây là chi phí cắt được, không phải EX.
- 26% câu BIRD không bao giờ có sample correct; gold SQL trong DPO round đã thử hai cách và đều thấp hơn (-2.61, -0.65). Không phải thứ federation thêm được.
- Gold SQL lỗi tập trung ở một database của một client (12% đến 29% câu của client đó) và vẫn đi vào FedAvg SFT. Lọc ở client trước warm-up chạm tối đa 3.7% số câu; là làm sạch dữ liệu cục bộ, không phải thành phần federated.
- Server có public data kèm database (Spider train cho client BIRD). Server có thể chạy SQL để chọn giữa các bản aggregate, nhưng ở 5 client các bản aggregate đã đo cách nhau tối đa 0.5 EX theo chiều xuống.

## 7. Ứng viên thành phần federated, xếp hạng

Không ứng viên nào có headroom đo được ở 5 client tham gia đủ. Thứ tự dưới đây theo headroom đã đo được và chi phí thí nghiệm quyết định.

| # | Thành phần | Headroom đã đo | Thí nghiệm rẻ nhất | Thêm vào client | Rủi ro chính |
|---|---|---|---|---|---|
| 1 | Lượng local work theo client: mỗi client chạy cùng số update (hoặc số epoch suy từ số câu mixed của nó) thay vì 1 epoch | 10 client: tối đa 2.48 (method), 3.19 (FedAvg SFT warm-up); 5 client: khoảng 0 | Một preference round 10 client từ FedAvg SFT round 2 của line 10 client, số update mỗi client gấp đôi, so với 45.76 (5 client 47.20). Nếu pair round 1 còn trên server (arm fixed dùng lại pair): khoảng 7.7 h train (ước tính từ 3,382 s reference + 2 × 12,098 s update), cộng 10 phút eval. Không có pair: thêm khoảng 3.9 h sample và label | Thời gian train ở client nhỏ tăng tới khoảng 2 lần; communication không đổi | Đây là núm local epoch của FedAvg (họ FedNova), reviewer đọc thành hyperparameter; server step dài hơn đã làm method giảm ở 10 client, nên giả thuyết "thiếu tiến độ" chưa chắc đúng cho preference round; một seed |
| 2 | Partial participation, chọn client theo tỷ lệ câu mixed của round trước (scalar client đã tính khi label) | Chưa đo: chưa có run partial participation. Có cơ sở: gain của client đi theo tỷ lệ mixed (+0.53 đến +0.99 trong line), tỷ lệ mixed lệch 45% đến 69% giữa 10 client | 10 client, 5 client mỗi round: chọn ngẫu nhiên so với chọn 5 client mixed cao nhất, từ warm-up 10 client, mỗi line 2 preference round. Khoảng 4 h mỗi round (ước tính, nửa của 7.4 đến 8.2 h), 2 line ≈ 16 h cộng 4 eval | Một scalar mỗi client mỗi round; client không được chọn không train | Chọn theo mixed nghiêng về client data khó, có thể làm hại; pooled bằng federated cho thấy đóng góp của client gần thay thế nhau, nên chênh với chọn ngẫu nhiên có thể nhỏ; partial participation đang ở mục "không lên kế hoạch" |
| 3 | Trọng số do execution đo lại: client báo mức tăng sample accuracy trên data của mình sau mỗi aggregate, server dùng làm trọng số round sau | 5 client: dưới 0.5 (trọng số dịch EX tối đa 0.20 và 0.52) | Leave-one-client-out trên adapter round 1 BIRD alpha 0.1: 5 re-aggregation, 5 eval BIRD dev (320 đến 510 s mỗi eval đã đo), khoảng 1 h. Nếu mọi hàng nằm trong 0.5 thì bỏ | Một scalar mỗi round, đã có sẵn khi label | Gần như chắc không có biến thiên để khai thác; pair-count weighting đã là trọng số theo execution |
| 4 | Aggregate giữ phần chung (consensus) của update, ví dụ mask theo đồng thuận dấu trong product space rồi cắt về rank 16 | 10 client sau 3 round: khoảng cách 1.43 toàn là execution error (182 so với 99); 5 client: khoảng 0 | Re-aggregation trên adapter đã lưu, sửa từ code `product_avg`: 10 client round 1 và 2, 5 client round 2, khoảng 10 phút mỗi hàng | Không; tính ở server | Hướng aggregator đã đóng (owner, 2026-12-11); server step đều và product averaging không cho gain; không dùng execution ở server nên không khớp story |
| 5 | Đánh giá trên database của chính client (câu hỏi giữ lại) và một aggregate giữ phần riêng của từng client | Chỉ có số trên training data: pooled hơn federated 1.8 điểm sample accuracy (Spider); không có số EX | Tách 10% câu mỗi client làm held-out, chạy lại warm-up, 2 preference round, pooled: khoảng 35 h (ước tính) | Client giữ một held-out set | Đổi protocol đánh giá của bài; BIRD và Spider tách database train và test có chủ đích; số tiền pooled hơn chưa phải EX |

Ứng viên đã đo và không cho gain (không đưa lại): trọng số pair, câu hỏi, bằng nhau; server learning rate 1.5 và 2; average trong product space; FedProx ở SFT.

Nếu cần một gain đo được, setup có khả năng nhất là 10 client (khoảng cách 2.48 với 5 client), hoặc 10 client với partial participation (chưa chạy). Ở 5 client tham gia đủ, record cho thấy khoảng trống trên BIRD là 0 và trên Spider dưới khoảng 1 điểm, không significant.

## 8. Record không trả lời được

- Mọi thứ cần weight: adapter của client và global chỉ có trên GPU server (`artifacts/`). Không tính được cosine theo layer hay module, leave-one-out, hay đánh giá local model trước khi aggregate.
- Label từng sample, từng câu ở client không có ở máy này: không biết câu nào chuyển giữa không-correct, mixed, mọi-correct qua round, và không nối được câu hỏi training với client của câu đó trên test.
- Local model không được sample sau local training, nên câu "global phục vụ client kém hơn local" không đo được.
- BIRD pooled round 2 chưa train; BIRD pooled sau 4 round và độ khớp training data trên BIRD chưa có.
- 10 client chỉ có một seed; hai line FedAvg SFT train riêng đã lệch significant ở cỡ 2 điểm (seed 0 so với 1).
- `optimizer_updates_this_call` trong FedAvg record đếm theo lần gọi, nên round bị resume đếm thiếu; bảng trên dùng round 1 hoặc số example.
