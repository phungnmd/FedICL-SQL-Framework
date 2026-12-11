## Tóm tắt

- **P 00** FedExec-SQL dùng kết quả chạy SQL tại client để dạy model phân biệt query đúng và sai, đạt 48.76% EX trên BIRD dev và 78.20% trên Spider test ở seed mặc định (+6.19 và +3.49 điểm so với FedAvg SFT cùng số round, BIRD dev trung bình +5.02 điểm qua 3 seed, lỗi thực thi giảm khoảng một nửa, upload giữ nguyên).

## 1. Giới thiệu

- **P 1.1–1.2** Federated SFT cho phép các tổ chức cùng train model khi khó chia sẻ dữ liệu, nhưng chưa tận dụng việc kiểm tra các query do model sinh trên database của họ (các model Text-to-SQL được nêu có 0.5 đến 1.5 tỷ tham số).
- **P 1.3** Ví dụ Wikipedia tiếng Catalan cho thấy query có thể chạy được mà vẫn sai đáp án, điều mà loss trên gold SQL của FedAvg SFT không phản ánh trực tiếp (Hình 1).
- **P 1.4** Dù schema và workload khác nhau, mỗi client đều có thể kiểm tra query bằng gold result rồi đóng góp update mà giữ hồ sơ thực thi tại chỗ.
- **P 1.5** Các nghiên cứu dùng execution hoặc preference đặt ra câu hỏi làm sao kết hợp hai nguồn này trong federated Text-to-SQL khi schema và phân phối dữ liệu khác nhau giữa các client.
- **P 1.6** FedExec-SQL dùng các cặp query được kiểm tra tại client để train bằng DPO và NLL, rồi gộp adapter để chia sẻ những gì các client học được.
- **P 1.7** Các đóng góp gồm framework dùng execution tại client, cách tạo preference từ query của model, cách dùng chung global model khi train và bằng chứng cải thiện EX (trung bình +5.02 điểm qua 3 seed BIRD dev, +3.49 điểm trên Spider test, lỗi thực thi còn khoảng một nửa).
- **P 1.8** Phần còn lại lần lượt trình bày nghiên cứu liên quan, phương pháp, thực nghiệm và kết luận.

## 2. Nghiên cứu liên quan

- **P 2.0** Mục này nối các nghiên cứu về execution trong Text-to-SQL với các cách học từ preference và cập nhật model trên dữ liệu phân tán.
- **P 2.1.1–2.1.2** Các hệ Text-to-SQL dùng schema, prompt hoặc fine-tuning để hướng dẫn model, còn trong thiết lập của bài mỗi client đưa schema và ví dụ của mình vào quá trình train chung.
- **P 2.2.1** Kết quả chạy SQL có thể lọc, sửa hoặc xếp hạng các ứng viên trong lúc sinh đáp án.
- **P 2.2.2** Execution reward có thể dùng để train model tập trung, còn FedExec-SQL dùng kết quả chạy query để client xếp thứ tự các ứng viên cho cùng câu hỏi.
- **P 2.3.1–2.3.2** Adapter giới hạn phần model cần trao đổi, còn cơ chế cập nhật, cách chia dữ liệu và cách gộp update quyết định cách nghiên cứu việc train trên dữ liệu khác nhau giữa các client.
- **P 2.3.3** Zhang và cộng sự thu hẹp khoảng cách exact match với mô hình tập trung bằng cách điều chỉnh trọng số theo mức giảm loss, còn FedExec-SQL giữ weighted adapter averaging để nghiên cứu tác dụng của nguồn supervision.
- **P 2.4.1–2.4.2** Các cách học từ preference đi từ reward model sang DPO, rồi tới việc tạo lại pair từ model hiện tại và bổ sung NLL cho đáp án được chọn.
- **P 2.4.3** Các phương pháp dùng execution để tạo pair cho thấy cách kiểm tra output khi dữ liệu và môi trường chạy query nằm cùng một nơi.
- **P 2.4.4** Federated training đã dùng cả preference có sẵn và kết quả kiểm chứng được, tạo cơ sở để dùng database của client nhằm tạo lại các pair cho Text-to-SQL.
- **P 2.5.1** FedExec-SQL kết hợp nhãn execution tại client với một global model vừa sinh mẫu vừa làm reference của mỗi preference round (Bảng 1).

## 3. Phương pháp

- **P 3.0** Mỗi client kiểm tra query theo gold result trên schema của mình rồi học từ các mẫu do cùng một global model sinh ra và chấm theo cùng reference.
- **P 3.1.1** Đơn vị dữ liệu là câu hỏi, database và gold SQL, với cùng format prompt trong training, sampling và evaluation.
- **P 3.1.2–3.1.3** Bài toán tối đa hóa EX trên database chưa dùng khi train được thực hiện bằng loss khả vi có trọng số ở mỗi round (Phương trình 1–2).
- **P 3.2.1** Hình tổng quan theo chân global adapter từ warm-up trên gold SQL đến sampling, execution, tạo pair, cập nhật tại client và gộp adapter trên server (Hình 2).
- **P 3.3.1** LoRA giữ nguyên pretrained weights và khởi đầu với một adapter chung có update bằng 0.
- **P 3.3.2** Warm-up dùng FedAvg SFT trên gold SQL để global model có thể sinh mẫu đúng cho các pair sau đó (Phương trình 3).
- **P 3.4.1** Client giữ các lần sinh từ global model hiện tại, kể cả mẫu lặp, để lấy ứng viên đúng và sai trên từng câu hỏi (Phương trình 4).
- **P 3.5.1–3.5.2** Client chạy SQL ở chế độ read-only, gán nhãn bằng gold result và chia các mẫu có nhãn thành hai tập giữ nguyên số lần lặp (Phương trình 5–6).
- **P 3.6.1** Client lấy cùng số pair từ mỗi câu đủ điều kiện để chúng có trọng số bằng nhau trong local epoch (Phương trình 7–8).
- **P 3.6.2** Tạo lại pair ở mỗi preference round giúp client học từ lỗi hiện tại của global model và dùng được câu hỏi mới có đủ hai nhãn.
- **P 3.7.1** DPO đo thay đổi tương quan giữa mẫu đúng và mẫu sai so với global model đầu round, được giữ cố định làm reference trong lúc client train (Phương trình 9).
- **P 3.7.2–3.7.3** NLL khuyến khích trực tiếp mẫu đúng vì chỉ riêng preference term có thể giảm loss ngay cả khi cả hai mẫu cùng giảm likelihood (Phương trình 10–11).
- **P 3.8.1–3.8.2** Server gộp từng LoRA factor theo số câu hỏi hoặc số pair, còn dữ liệu tạo nên loss vẫn nằm tại client (Phương trình 12).
- **P 3.9.1** Thuật toán nối các bước từ adapter ban đầu đến global adapter cuối với quy tắc chỉ cập nhật khi client có pair trong preference round (Thuật toán 1).

## 4. Thiết lập và kết quả thực nghiệm

- **P 4.0** Thực nghiệm so sánh global model sau cùng số round mặc định để đánh giá độ chính xác, độ chênh giữa các partition và chi phí.
- **P 4.1.1** Bốn câu hỏi lần lượt xét EX, phân phối dữ liệu giữa client, overhead và đóng góp của từng thành phần.
- **P 4.2.1** Hai benchmark tách database train khỏi database evaluation và loại câu hỏi trên database Spider rỗng khi tạo pair (BIRD train 9.428 câu trên 69 database, BIRD dev 1.534 câu, Spider train 8.659 câu trên 146 database, Spider test 2.147 câu, Spider dev 1.034 câu, Spider-Syn 1.034 câu, Spider-Realistic 508 câu).
- **P 4.2.2** Mỗi database thuộc về một client và được xếp theo độ khó trước khi chia Dirichlet, nên có thể thay đổi mức lệch độ khó mà vẫn giữ nguyên schema ở từng client (4 tier, chính α = 0.1 với 5 client, BIRD thêm IID và α = 0.5, có cấu hình 20 client và 5 trong 10 client mỗi round).
- **P 4.3.1** Đoạn này nêu model, prompt và cấu hình LoRA, với giới hạn chuỗi riêng để người đọc dễ tái lập (rank 16, scaling 32, 3 hàng ví dụ mỗi bảng Spider, giới hạn 7.168 token cho model chính và 8.704 cho DeepSeek).
- **P 4.3.2** Các thiết lập train được đặt cùng nhau cho hai giai đoạn (4 round gồm 2 warm-up, 1 local epoch mỗi round, 10 mẫu và 2 pair, temperature 1, top-p 1, tối đa 256 token/mẫu, β = 0.1, λ = 1, batch hiệu dụng 16, learning rate SFT 0.0002 và preference 0.00005).
- **P 4.3.3** Đoạn này nêu decoding, seed, phần cứng và phần mềm dùng để lặp lại thí nghiệm (greedy tối đa 256 token, seed chia 42, seed train 0 và 1–2 cho so sánh BIRD, một RTX A5000 và 16 luồng CPU để gán nhãn).
- **P 4.4.1** Các baseline SFT phân biệt tác dụng của train riêng, gộp dữ liệu, thêm round và ràng buộc local update (Local và Centralized SFT 3 epoch, FedAvg SFT thêm 1 round, FedProx dùng μ = 0.01 trên BIRD).
- **P 4.4.2–4.4.3** FedDPO dùng chung warm-up và thiết lập preference nhưng giữ nguyên pair và reference từ preference round đầu, với loss chỉ gồm DPO.
- **P 4.5.1** EX so sánh kết quả chạy query theo quy tắc của mỗi benchmark, còn TS kiểm tra đáp án trên các database biến thể của Spider dev (BIRD 30 giây cho cả hai query và Spider 60 giây mỗi query).
- **P 4.5.2–4.5.3** Độ đúng được ghép theo câu để kiểm định McNemar với hiệu chỉnh Holm, còn upload, GPU time, thời gian gán nhãn trên CPU và peak VRAM được báo riêng.
- **P 4.6.1.1** Cùng số round, preference training cải thiện EX ở mọi mức khó (BIRD dev 48.76% và +6.19 điểm tại seed mặc định, trung bình 48.65% và +5.02 qua 3 seed, Spider test 78.20% và +3.49 điểm, ngưỡng kiểm định 0.05 sau hiệu chỉnh Holm).
- **P 4.6.1.2, đoạn 1** FedAvg SFT đạt gần mức EX của SFT trên dữ liệu gộp và vượt mọi Local SFT trên BIRD dev (Centralized SFT đạt 43.29% trên BIRD dev và 75.03% trên Spider test, hơn FedAvg SFT 0.72 và 0.32 điểm).
- **P 4.6.1.2, đoạn 2** FedExec-SQL trên dữ liệu phân tán đạt EX cao hơn mô hình SFT trên dữ liệu gộp, còn các ablation kiểm tra phần đóng góp của query được kiểm tra (48.76% trên BIRD dev và 78.20% trên Spider test, cao hơn Centralized SFT 5.47 và 3.17 điểm).
- **P 4.6.1.3** Sau cùng warm-up, preference round đầu đã vượt EX tốt nhất của FedAvg SFT trong các round được so sánh (46.22% trên BIRD dev và 77.46% trên Spider test, Hình 3 và Bảng 7).
- **P 4.6.1.4** FedExec-SQL giảm khoảng một nửa lỗi thực thi so với FedAvg SFT ở cùng số round (BIRD dev từ 268 xuống 128, Spider test từ 173 xuống 84).
- **P 4.6.1.5** Ưu thế xuất hiện trên cả hai model khác và trên các bộ Spider có cách hỏi hoặc cách kiểm tra đáp án khác (Spider test 66.19% và +2.10 điểm với Qwen2.5-Coder-0.5B, 76.20% và +5.40 với DeepSeek-Coder-1.3B, EX và TS tăng trên cả ba bộ có suite).
- **P 4.6.2.1** Trong các partition 5 client của BIRD, mức lệch độ khó mạnh nhất cho gain EX lớn nhất (α = 0.1 đạt 48.76% và +6.19 điểm, α = 0.5 đạt 49.22% và +4.57, IID đạt 48.37% và +5.87).
- **P 4.6.2.2–4.6.2.3** Gain vẫn có khi cả 10 client tham gia, còn các cấu hình 20 client và partial participation được liệt kê riêng (46.74% EX và +5.28 điểm ở α = 0.5 với 10 client).
- **P 4.6.2.4** Các update từ database khác nhau cùng hướng rõ hơn trong preference round đầu so với tiếp tục FedAvg SFT (mean pairwise cosine 0.31 trên BIRD và 0.27 trên Spider, so với giá trị gần 0 của FedAvg SFT).
- **P 4.6.3.1–4.6.3.2** Client dùng thêm compute để lấy supervision từ execution, trong khi payload theo round giữ nguyên (adapter chiếm 2.4% kích thước model, GPU time tăng 27% trên BIRD và 12% trên Spider, gán nhãn trên CPU mất 65.6 và 1.1 phút mỗi client).
- **P 4.6.3.3** Thêm một round FedAvg SFT vẫn cho EX thấp hơn, với GPU time gần bằng trên BIRD và cao hơn trên Spider (BIRD dev 48.76% so với 42.96% ở 175.8 và 173.0 phút, Spider test 78.20% so với 73.92% ở 110.8 và 123.5 phút mỗi client).
- **P 4.7.1** Query đúng làm mục tiêu train tốt hơn gold SQL ở cùng thiết lập, còn đưa query sai vào preference term giúp tăng EX và giảm thêm lỗi thực thi (EX từ 43.09% lên 45.24% trên BIRD dev và từ 75.08% lên 76.94% trên Spider test trước khi thêm term, term thêm 3.52 và 1.26 điểm và giảm lỗi từ 228 xuống 128 và từ 126 xuống 84).
- **P 4.7.2, đoạn 1** Tạo lại pair cùng với đổi reference đóng góp nhiều hơn trên BIRD, còn NLL đóng góp nhiều hơn trên Spider (FedDPO đạt 45.50% và 73.31% EX, thấp hơn 3.26 và 4.89 điểm, giữ pair và reference cố định mất 2.61 và 0.18 điểm, bỏ NLL mất 0.65 và 1.35).
- **P 4.7.2, đoạn 2** Warm-up tạo lợi ích rõ hơn ở EX trên BIRD và ở TS trên Spider (không warm-up đạt 45.70% EX trên BIRD dev và 78.02% trên Spider test, thấp hơn 3.06 và 0.18 điểm).
- **P 4.7.3, đoạn 1** Sau cùng warm-up federated, train preference phân tán cho EX gần với train preference trên dữ liệu gộp (một site đạt 48.11% trên BIRD dev và 78.95% trên Spider test, phân tán hơn 0.65 điểm trên BIRD và một site hơn 0.75 điểm trên Spider).
- **P 4.7.3, đoạn 2** So sánh client train riêng bắt đầu sau 2 epoch local SFT rồi chạy số preference round như trong cấu hình federated (kết quả đang chờ).
- **P 4.7.3, đoạn 3** EX của adapter sau preference round đầu ít phụ thuộc vào ba cách đặt trọng số được thử (theo số pair đạt 46.22% và 77.46%, thay trọng số làm EX đổi tối đa 0.20 điểm trên BIRD dev và 0.52 trên Spider test).
- **P 4.8.1–4.8.3** Lợi ích ở cùng thiết lập train đến từ việc dùng mẫu đúng làm mục tiêu và dùng lỗi của model làm đối chứng (đạt 48.76% và 78.20% EX, hơn 5.67 và 3.12 điểm so với SFT ở thiết lập của preference round).
- **P 4.8.2** Cùng tiêu chí gold result giúp gom update học ở các schema khác nhau, phù hợp với mức đồng hướng ở round đầu và kết quả gần nhau khi train preference phân tán hoặc gộp một site (Bảng 5 và 7).

## 5. Kết luận

- **P 5.1** Global model được cải thiện nhờ học từ cả query đúng và sai tại client, vượt SFT trên dữ liệu gộp và đạt gần mức train preference tại một site sau cùng warm-up (gain so với FedAvg SFT trung bình 5.02 điểm qua 3 seed trên BIRD dev và 3.49 điểm trên Spider test).
- **P 5.2** Phạm vi bằng chứng phụ thuộc vào gold SQL, database truy vấn được, chi phí kiểm tra tại client và nguy cơ lộ thông tin qua adapter (câu hỏi tiếng Anh trên SQLite, tối đa 10 client trong các so sánh full participation).
- **P 5.3** Hướng tiếp theo là thử federation lớn hơn, bảo vệ adapter và cải thiện cách kiểm tra hoặc dùng feedback, dựa trên kết quả rằng client có thể dùng execution để cùng nâng chất lượng model mà vẫn giữ dữ liệu ở mỗi nơi.
