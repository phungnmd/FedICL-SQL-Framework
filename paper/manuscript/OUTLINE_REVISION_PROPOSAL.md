# Đề xuất sửa dàn ý FedExec-SQL v2

Giữ cấu trúc tám section và thứ tự bốn research question của dàn ý hiện tại. Results dẫn bằng gain trên BIRD, dùng Spider để cho thấy gain xuất hiện ở những bối cảnh nào, rồi giải thích vai trò của từng lựa chọn thiết kế. Giữ phân tích loại lỗi và ví dụ SQL về warm-up trong bài chính. Các mục dưới đây là nội dung đề xuất để duyệt trước khi cập nhật [OUTLINE.md](OUTLINE.md).

## 1. Câu hỏi nghiên cứu thay cho mục 3

| RQ | Câu hỏi đề xuất | Bằng chứng chính |
|---|---|---|
| RQ1 | How does FedExec-SQL compare with FedAvg SFT and FedDPO in execution accuracy at the same number of rounds, and which types of errors change relative to FedAvg SFT? | §6.1, Table 2, Figs. 3–4 |
| RQ2 | Do the gains over FedAvg SFT persist across client partitions, base models, and Spider evaluation sets? | §6.2, Tables 3–4 |
| RQ3 | How do the warm-up rounds, the two loss terms, the joint renewal of pairs and reference, and the aggregation weights affect performance? | §6.3, Tables 5 và 4 |
| RQ4 | How do the computation and communication costs of FedExec-SQL compare with those of FedAvg SFT? | §6.4, Table 6 |

## 2. Các đoạn cần sửa trong Results

### §6.1 Hiệu quả và loại lỗi

- **6.1.1 và 6.1.3.** Mở bằng +6,19 điểm EX trên BIRD dev và +3,49 điểm trên Spider test so với FedAvg SFT sau bốn round. Table 2 đặt kết quả cạnh FedDPO và các baseline SFT. Fig. 3 cho thấy từ cùng checkpoint sau hai round, thêm một preference round tăng 3,52 điểm EX trên BIRD dev, còn thêm một SFT round tăng 0,98 điểm.
- **6.1.4.** Báo song song hai loại lỗi sau bốn round. Trên BIRD dev, execution error giảm từ 268 xuống 128, còn số query chạy được nhưng trả sai tăng từ 613 lên 658. Trong 268 câu có execution error với FedAvg SFT, FedExec-SQL trả lời đúng 75 câu và chạy được nhưng trả sai 107 câu. Giữ Fig. 4 trong bài chính với hai panel BIRD dev và Spider test, mỗi panel so hai phương pháp sau bốn round. Đưa diễn biến loại lỗi theo round vào Supplementary. [Kết quả chính](generated/results.md#3-kết-quả-chính-sau-4-round) · [Các prediction đổi loại](generated/results.md#moved-prediction-đổi-loại-từ-fedavg-sft-sang-method-sau-round-cuối)

### §6.2 Phạm vi của gain

- **6.2.1 và 6.2.2.** Table 3 trình bày hai phép so sánh riêng. Partition được kiểm tra trên BIRD dev. Base model được kiểm tra trên Spider test. Dùng FedAvg SFT làm mốc trong từng setup.
- **6.2.3.** Table 4 giữ EX trên Spider dev, Spider-Syn, Spider-Realistic và Spider-DK. Báo TS trên ba tập đầu, nơi có official suite. Đoạn này trả lời mức tăng của FedExec-SQL so với FedAvg SFT. Giữ hàng bỏ warm-up trong cùng bảng để §6.3.2 dẫn lại. [Kết quả theo partition, model và tập đánh giá](generated/results.md#6-partition-khác)

### §6.3 Ablation

- **6.3.1.** Đọc Table 5 theo từng biến thể ở cùng tổng số round. Dòng FedAvg SFT với training settings của preference round đi trước các ablation để cho thấy mức chênh còn lại khi dùng chung các settings đó.
- **6.3.2.** Giữ hai đoạn ngắn về warm-up. Đoạn đầu nêu sau bốn round, bỏ warm-up làm BIRD dev giảm 3,06 điểm EX. Trên Spider dev, EX chỉ chênh 0,39 điểm nhưng TS chênh 3,20 điểm (Table 4). Đoạn sau dùng ví dụ của v1 về truy vấn tìm thú cưng của sinh viên họ Smith. Query dùng scalar subquery trùng kết quả với `JOIN` khi có một sinh viên họ Smith. Khi biến thể của database có nhiều sinh viên cùng họ, scalar subquery chọn một sinh viên còn `JOIN` trả kết quả cho tất cả. [Ví dụ SQL trong v1](sections/05_results.tex) · [Kết quả EX và TS](generated/results.md#8-spider-dev-và-biến-thể-ex-và-ts)
- **6.3.3.** Tách kết quả bỏ DPO term khỏi kết quả bỏ NLL term trong cùng đoạn. Điểm chính trên BIRD dev sau bốn round là bỏ DPO term làm giảm 3,52 điểm EX và tăng execution error từ 128 lên 228. Với kết quả bỏ NLL term trên Spider test, ghi rõ mốc ba round khi diễn giải số hiện có.
- **6.3.4.** Nêu trực tiếp đóng góp trên benchmark chính. Sau bốn round, làm mới cả pair và reference tăng **2,61 điểm EX trên BIRD dev** so với giữ cố định cả hai. Trên Spider test, EX gần như giữ nguyên (78,02% và 78,20%). Đặt tên biến thể rõ trong Table 5 để người đọc hiểu phép so sánh thay đổi đồng thời hai thành phần.
- **6.3.5.** Báo chênh lệch EX khi đổi aggregation weights sau một preference round, tối đa 0,20 điểm trên BIRD dev và 0,52 trên Spider test. Kết quả preference rounds tại một site là một phép so sánh riêng trên Spider test. [Ablation](generated/results.md#5-component-ablation) · [Aggregation weights](CLAIMS.md#b-components-rq3-section-63-tables-5-and-4)

### §6.4 Chi phí

- **6.4.1.** Ghi đơn vị communication là upload trên mỗi client mỗi round. Hai phương pháp đều gửi LoRA adapter cùng kích thước (73,9 MB) và một số đếm. Warm-up dùng số câu hỏi, preference round dùng số pair.
- **6.4.2.** Table 6 tách GPU time cho sampling và training khỏi CPU time cho execution labeling. Báo GPU time sau bốn round tăng 27% trên BIRD và 12% trên Spider. Ghi rõ các thời gian là tổng qua các client được xử lý tuần tự. [Chi phí](CLAIMS.md#e-cost-rq4-section-64-table-6)

## 3. Các chỉnh sửa liên đới

- **Introduction 1.6, contribution 3.** Dẫn bằng gain trên BIRD dev và Spider test, rồi nêu ablation cho thấy những lựa chọn thiết kế nào cải thiện kết quả trên từng benchmark. Giữ computation và communication là trade-off được đo.
- **Experimental setup 5.3 và 5.4.** Nêu số round cho đối chiếu federated và số epoch cho centralized/local SFT. Mô tả FedDPO dùng pair của preference round đầu. Định nghĩa EX và TS, kèm phạm vi official suite như ở §6.2.3.
- **Discussion 7.1.** Nối hai bằng chứng về warm-up. Sau supervised warm-up, nhiều câu hỏi BIRD có sample correct để tạo pair hơn. Ví dụ SQL ở §6.3.2 cho thấy TS phát hiện trường hợp hai query tình cờ cho cùng kết quả trên database gốc.
- **Danh sách hình và bảng.** Cập nhật mô tả Fig. 4 thành loại lỗi sau bốn round. Ghi phạm vi EX và TS trong caption của Table 4. [Dàn ý hiện tại](OUTLINE.md) · [Các claim](CLAIMS.md)

## 4. Ngân sách trang đề xuất

| Phần | Hiện tại | Đề xuất | Thay đổi |
|---|---:|---:|---|
| Related work | 2,5 | 2,0 | Gộp 2.1.1 và 2.1.2. Rút lịch sử parser và RLHF để dành chỗ cho các công trình trực tiếp liên quan và Table 1. |
| Method | 3,5 | 3,2 | Giữ Fig. 2 và Algorithm 1. Dùng Fig. 1 xuyên suốt ba bước sampling, labeling và pairing. Mỗi bước chỉ nhắc phần ví dụ cần cho bước đó. |
| Results | 5,5 | 5,5 | Dùng phiên bản gọn của Fig. 4 để giữ phân tích lỗi, ví dụ SQL về warm-up và Table 6 trong bài chính. |
| Tổng bài | 22,0 | 21,2 | Dự trù 0,8 trang cho vị trí hình và bảng khi build. |
