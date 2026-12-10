# Đề xuất sửa dàn ý FedExec-SQL v2

> Ghi chú (2026-12-09): file này là bản ghi một đề xuất làm trước bản bài
> hiện tại (trước các đợt cắt và viết lại văn ngày 2026-12-09). Nó không
> mô tả bài như bây giờ: các section, float và số liệu nó nhắc có thể đã
> đổi hoặc đã bỏ. Trạng thái hiện tại của bài nằm ở `OUTLINE.md`, mục 1,
> và ở chính các file `sections/*.tex`.

Giữ cấu trúc tám section và thứ tự bốn research question. Results dẫn bằng gain trên BIRD dev và Spider test, đặt heterogeneity lên đầu RQ2, rồi dùng ablation để giải thích vai trò của preference term, warm-up và việc làm mới pair cùng reference. Giữ phân tích loại lỗi và đối chiếu EX với TS trong bài chính. Các mục dưới đây là nội dung đề xuất để duyệt trước khi cập nhật [OUTLINE.md](OUTLINE.md).

## 1. Mục tiêu EX trong Problem formulation §3.1.3

Viết mục tiêu của model chung trên database chưa dùng để train dưới dạng

$$
\theta^\star = \operatorname*{arg\,max}_{\theta}
\mathbb{E}_{(x,d,y^\star)\sim\mathcal{D}_{\mathrm{new}}}
\left[\mathrm{EX}\bigl(\hat y_\theta(x),y^\star;d\bigr)\right].
$$

Ở đây $\hat y_\theta(x)$ là SQL sau decoding và $\mathcal{D}_{\mathrm{new}}$ là phân phối câu hỏi trên database chưa dùng để train. EX bằng 1 khi kết quả thực thi khớp kết quả của gold SQL theo phép so sánh của benchmark, bằng 0 trong các trường hợp còn lại.

Với các sample được gán nhãn, client tính label 0/1 trên database train bằng cùng quy tắc so sánh kết quả thực thi với gold SQL như khi tính EX. Vì decoding và phép kiểm tra EX là rời rạc, preference round đưa tín hiệu này vào huấn luyện qua loss DPO + NLL, một surrogate khả vi trên các pair tạo từ execution labels. Warm-up của FedAvg SFT dùng NLL trên gold SQL. [Quy tắc gán nhãn](sections/S7_labeling.tex)

Giữ $F^t$ làm training objective theo round. Warm-up tính weight theo số câu hỏi, preference round tính theo số pair. Pair và reference được xác định từ global model đầu round. Nếu viết riêng nghiệm tối ưu của FedAvg SFT, ký hiệu là $\theta^\star_{\mathrm{SFT}}$. [Problem formulation hiện tại](OUTLINE.md#2-problem-formulation-31)

## 2. Câu hỏi nghiên cứu thay cho mục 3

| RQ | Câu hỏi đề xuất | Bằng chứng chính |
|---|---|---|
| RQ1 | How does FedExec-SQL compare with FedAvg SFT and FedDPO in execution accuracy at the same number of rounds, and which types of errors change relative to FedAvg SFT? | §6.1, Table 2, Figs. 3–4 |
| RQ2 | How do FedExec-SQL’s gains over FedAvg SFT vary across client partitions, base models, and Spider evaluation sets, and how does execution-derived supervision vary across clients? | §6.2, Tables 3–4 và Table S6 |
| RQ3 | How do the warm-up rounds, the two loss terms, and the joint renewal of pairs and reference affect performance? | §6.3, Tables 5 và 4 |
| RQ4 | How do the computation and communication costs of FedExec-SQL compare with those of FedAvg SFT? | §6.4, Table 6 |

## 3. Các đoạn cần sửa trong Results

### §6.1 Hiệu quả và loại lỗi

- **6.1.1 và 6.1.3.** Mở bằng +6,19 điểm EX trên BIRD dev và +3,49 điểm trên Spider test so với FedAvg SFT sau bốn round. Table 2 đặt kết quả cạnh FedDPO và các baseline SFT. Fig. 3 cho thấy từ cùng checkpoint sau hai round, thêm một preference round tăng 3,52 điểm EX trên BIRD dev, còn thêm một SFT round tăng 0,98 điểm.
- **6.1.4.** Báo song song hai loại lỗi sau bốn round. Trên BIRD dev, execution error giảm từ 268 xuống 128, còn số query chạy được nhưng trả sai tăng từ 613 lên 658. Trong 268 câu có execution error với FedAvg SFT, FedExec-SQL trả lời đúng 75 câu và chạy được nhưng trả sai 107 câu. Giữ Fig. 4 trong bài chính với hai panel BIRD dev và Spider test, mỗi panel so hai phương pháp sau bốn round. Đưa diễn biến loại lỗi theo round vào Supplementary. [Kết quả chính](generated/results.md#3-kết-quả-chính-sau-4-round) · [Các prediction đổi loại](generated/results.md#moved-prediction-đổi-loại-từ-fedavg-sft-sang-method-sau-round-cuối)
- **Câu chốt 6.1.4.** Dẫn sang §6.3.3 để cho thấy việc dùng sample incorrect đem lại gì. Trên BIRD dev, biến thể chỉ học từ sample correct vẫn tăng EX so với FedAvg SFT. DPO term dùng sample incorrect trong mỗi pair giúp giảm thêm execution error.

### §6.2 Client heterogeneity và phạm vi của gain

- **6.2.1.** Mở bằng gain so với FedAvg SFT trên BIRD dev khi đổi partition của BIRD train. Hai partition đã có kết quả là IID (+5,87 điểm EX) và non-IID với $\alpha=0.1$ (+6,19 điểm EX). Dùng các hàng $\alpha=0.5$ với 5 và 10 client khi đủ kết quả sau bốn round.
- **Phân tích theo client sau phần partition.** Sau khi so sánh EX của model chung trên BIRD dev, chuyển sang thống kê supervision trên dữ liệu train theo client. Ví dụ C7 lấy từ Spider train, nơi 1.648 trong 3.479 câu hỏi của client 4 thuộc database không có row. C6 cho thấy tỷ lệ sample correct tăng ở mọi client của BIRD và Spider giữa hai preference rounds (Table S6). B6 cho thấy khi average lại các adapter sau một preference round theo số câu hỏi hoặc với weight bằng nhau, EX lệch tối đa 0,20 điểm trên BIRD dev và 0,52 trên Spider test so với weight theo số pair. [Label và pair theo client](generated/results.md#10-label-và-pair-theo-client) · [Kết quả đổi weight](CLAIMS.md#b-components-rq3-section-63-tables-5-and-4)
- **6.2.2.** Nửa dưới Table 3 báo gain của từng base model trên Spider test, với FedAvg SFT làm mốc trong từng setup.
- **6.2.3.** Table 4 giữ EX trên Spider dev, Spider-Syn, Spider-Realistic và Spider-DK. Báo TS trên ba tập đầu, nơi có official suite. Đoạn này trả lời mức tăng của FedExec-SQL so với FedAvg SFT. Giữ hàng bỏ warm-up trong cùng bảng để §6.3.2 dẫn lại. [Kết quả theo partition, model và tập đánh giá](generated/results.md#6-partition-khác)

### §6.3 Ablation

- **6.3.1.** Đọc Table 5 theo từng biến thể ở cùng tổng số round. Dòng FedAvg SFT với training settings của preference round đi trước các ablation để cho thấy mức chênh còn lại khi dùng chung các settings đó.
- **6.3.2, kết quả warm-up.** Sau bốn round, bỏ warm-up làm BIRD dev giảm 3,06 điểm EX. Trên Spider, biến thể bỏ warm-up có EX cao hơn ở Realistic (71,26 so với 70,47) và DK (67,10 so với 63,55). TS của biến thể này thấp hơn trên cả ba tập có suite, lần lượt 3,20 điểm trên dev, 4,16 trên Syn và 5,11 trên Realistic. Dùng Realistic để chỉ ra mức giảm TS lớn nhất xuất hiện ngay trên tập mà EX nghiêng về bản bỏ warm-up. DK chỉ có EX. [Kết quả EX và TS](generated/results.md#8-spider-dev-và-biến-thể-ex-và-ts)
- **6.3.2, ví dụ SQL.** Trong các prediction đạt EX nhưng bị suite loại trên Spider dev, có 43/104 trường hợp viết `JOIN` thành subquery khi bỏ warm-up, so với 16/75 khi có warm-up. Dùng ví dụ sinh viên họ Smith của v1 để giải thích. Với một sinh viên họ Smith, scalar subquery và `JOIN` trả cùng kết quả. Khi database có nhiều sinh viên cùng họ, scalar subquery chỉ chọn một sinh viên. [Ví dụ SQL trong v1](sections/05_results.tex) · [Số đếm trên Spider dev](generated/results.md#lucky-prediction-correct-dưới-ex-khác-cấu-trúc-với-gold-sql)
- **6.3.3.** Dòng bỏ DPO term vẫn cao hơn FedAvg SFT 2,67 điểm EX trên BIRD dev sau bốn round. Thêm DPO term tăng thêm 3,52 điểm EX và giảm execution error từ 228 xuống 128. Nêu phép so sánh dùng chung sample và pair ở preference round đầu trên BIRD dev (248 xuống 102 execution error). Trên Spider test, số lỗi sau ba round giảm từ 153 xuống 99 khi có DPO term. Trình bày kết quả bỏ NLL term riêng trong cùng đoạn, ghi rõ mốc ba round khi dẫn kết quả hiện có trên Spider test. [Ablation](generated/results.md#5-component-ablation) · [BIRD dev sau ba round](generated/results.md#bird-dev-sau-3-round)
- **6.3.4.** Nêu trực tiếp đóng góp trên benchmark chính. Sau bốn round, làm mới cả pair và reference tăng **2,61 điểm EX trên BIRD dev** so với giữ cố định cả hai. Trên Spider test, EX gần như giữ nguyên (78,02% và 78,20%). Đặt tên biến thể rõ trong Table 5 để người đọc hiểu phép so sánh thay đổi đồng thời hai thành phần.

### §6.4 Chi phí

- **6.4.1.** Ghi đơn vị communication là upload trên mỗi client mỗi round. Hai phương pháp đều gửi LoRA adapter cùng kích thước (73,9 MB) và một số đếm. Warm-up dùng số câu hỏi, preference round dùng số pair.
- **6.4.2.** Table 6 tách GPU time cho sampling và training khỏi CPU time cho execution labeling. Báo GPU time sau bốn round tăng 27% trên BIRD và 12% trên Spider. Ghi rõ các thời gian là tổng qua các client được xử lý tuần tự. [Chi phí](CLAIMS.md#e-cost-rq4-section-64-table-6)

## 4. Các chỉnh sửa liên đới

- **Introduction 1.6, contribution 2.** Nêu điểm mới ở cách framework khai thác execution supervision tại client. Mô tả việc dùng global model đầu round làm reference và ghép lại pair như các bước của framework.
- **Introduction 1.6, contribution 3.** Giữ hai số headline về gain EX của toàn phương pháp trên BIRD dev và Spider test. Nêu hai phát hiện ablation bằng lời. DPO term giảm execution error so với chỉ học từ sample correct. Warm-up cải thiện EX trên BIRD dev và TS trên các tập Spider có official suite. Tóm tắt trade-off bằng một vế về computation tăng và communication giữ nguyên.
- **Related work 2.1–2.4.** Dành một câu cho mỗi chủ đề thầy yêu cầu bổ sung, gồm parser neural, execution-guided decoding và RLHF. Nêu rõ vai trò của execution ở inference và ở training. Rút trước §2.3.1, hiện có 11 citation. Giữ nguồn cần cho baseline, LoRA và thiết kế partition. Gom hoặc bỏ các dẫn chứng trùng ý về framework và benchmark. [Góp ý của thầy](../notes/MENTOR_FEEDBACK_V1.md)
- **Experimental setup 5.3 và 5.4.** Nêu số round cho đối chiếu federated và số epoch cho centralized/local SFT. Mô tả FedDPO dùng pair của preference round đầu. Định nghĩa EX và TS, kèm phạm vi official suite như ở §6.2.3.
- **Discussion 7.1.** Giải thích kết quả RQ1. Sau bốn round, FedExec-SQL giảm execution error so với FedAvg SFT trên BIRD dev và Spider test. Số query chạy được nhưng trả sai tăng trên cả hai tập, cho thấy phần lỗi mà phương pháp còn để lại. Nối một vế về vai trò khởi tạo của warm-up.
- **Discussion 7.2.** Giữ đối chiếu với preference rounds tại một site trong một câu. Mức EX tại một site cao hơn 0,75 điểm trên Spider test. [So sánh tại một site](generated/results.md#5-component-ablation)
- **Danh sách hình và bảng.** Cập nhật mô tả Fig. 4 thành loại lỗi sau bốn round. Ghi phạm vi EX và TS trong caption của Table 4. [Dàn ý hiện tại](OUTLINE.md) · [Các claim](CLAIMS.md)

## 5. Ngân sách trang đề xuất

| Phần | Hiện tại | Đề xuất | Thay đổi |
|---|---:|---:|---|
| Related work | 2,5 | 2,0 | Cắt trước ở §2.3.1. Giữ phần dẫn ngắn về parser neural, execution-guided decoding và RLHF, cùng các công trình liên quan trực tiếp và Table 1. |
| Method | 3,5 | 3,2 | Giữ Fig. 2 và Algorithm 1. Dùng Fig. 1 xuyên suốt ba bước sampling, labeling và pairing. Mỗi bước chỉ nhắc phần ví dụ cần cho bước đó. |
| Results | 5,5 | 5,5 | Dùng phiên bản gọn của Fig. 4 để giữ phân tích lỗi, ví dụ SQL về warm-up và Table 6 trong bài chính. |
| Tổng bài | 22,0 | 21,2 | Dự trù 0,8 trang cho vị trí hình và bảng khi build. |

Nếu bản build vượt 22 trang, dùng thứ tự rút gọn sau khi cập nhật §1 của outline. Giữ Fig. 4 hai panel trong bài chính để trả lời RQ1.

1. Rút đoạn phân tích theo client ở §6.2. Giữ một câu về C6 và dẫn sang Table S6. Trình bày C7 và B6 ngắn gọn quanh phép so sánh partition.
2. Chuyển các chi tiết phần mềm và cấu hình triển khai ở §5.5 vào Tables S2–S3. Giữ decoding và thông tin training seed cần để đọc Results.
3. Rút tiếp các dẫn chứng trùng ý trong §2.3.1. Giữ các chủ đề thầy yêu cầu bổ sung.

## 6. Các điểm cần xác nhận trước khi viết

- Ghi chú ngày 04/12 xác nhận phần phản hồi thầy dự kiến đi cùng email report tiếp theo. Nêu gold SQL bắt buộc, chi phí tính toán tăng và method có warm-up, cùng cách gom contributions thành ba ý gồm nguồn supervision, framework và bằng chứng thực nghiệm. [Nội dung cho email report](../notes/MENTOR_FEEDBACK_V1.md#cho-email-report-tới-thầy)
- Cập nhật §6.2.1 và §6.3.3 khi đủ các kết quả đang chờ. Đưa kết quả seed bổ sung vào §6.1.1 theo vị trí đã dự kiến trong [dàn ý hiện tại](OUTLINE.md#6-open).
