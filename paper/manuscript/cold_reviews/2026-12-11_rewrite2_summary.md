## Tóm tắt

- **P 00** SFT cho model học theo gold SQL, còn FedExec-SQL cho client kiểm tra các query của global model để ghép cặp đúng sai, dùng chính model đó làm reference và tăng EX cùng số round (BIRD dev qua 3 seed đạt trung bình 48.65% so với 43.63%, tăng 5.02 điểm, Spider test đạt 78.20% so với 74.71%, tăng 3.49 điểm, lỗi thực thi giảm khoảng một nửa và upload mỗi round giữ nguyên).

## 1. Giới thiệu

- **P 1.1** Text-to-SQL cho phép hỏi database bằng ngôn ngữ tự nhiên, và open model cỡ 0.5 đến 1.5 tỷ tham số có thể chạy trên phần cứng của tổ chức nếu đã được train cho tác vụ.
- **P 1.2** Khi mỗi tổ chức có ít câu hỏi đã gán gold SQL và không thể gộp dữ liệu, federated Text-to-SQL cho họ train chung bằng cách trao đổi model update.
- **P 1.3** FedAvg SFT vẫn để lại lỗi thực thi, Centralized SFT chỉ tăng nhẹ EX, và ví dụ Wikipedia cho thấy client có thể phát hiện query chạy được nhưng trả kết quả sai (268 trên 1.534 dự đoán BIRD dev lỗi sau 4 round, Centralized SFT tăng 0.72 điểm trên BIRD dev và 0.32 trên Spider test, Bảng 2 và Hình 1).
- **P 1.4** Để giữ thông tin nhạy cảm tại chỗ, mỗi client kiểm tra query trên database của mình, rồi cùng train một model từ các preference khác nhau theo schema, workload và câu hỏi của từng nơi.
- **P 1.5** Các hướng dùng execution, federated SFT và FedDPO đặt ra câu hỏi làm sao học chung từ preference do client tự kiểm tra khi schema và phân phối dữ liệu khác nhau.
- **P 1.6** FedExec-SQL tận dụng gold result để tạo pair tại client, dùng global model của vòng hiện tại để sinh mẫu và làm reference cho DPO cùng NLL, rồi dùng FedAvg gộp các LoRA adapter và đánh giá model qua các client partition.
- **P 1.7** Bốn đóng góp là framework giữ dữ liệu tại client, cách tạo preference từ execution, lịch federated preference optimization và đánh giá độ chính xác, partition, upload và chi phí tính toán (BIRD dev tăng trung bình 5.02 điểm qua 3 seed, Spider test tăng 3.49 điểm và lỗi thực thi giảm khoảng một nửa trên cả hai benchmark).
- **P 1.8** Phần còn lại lần lượt trình bày nghiên cứu liên quan, phương pháp, thực nghiệm và kết luận.

## 2. Nghiên cứu liên quan

- **P 2.0** Mục này nối các nghiên cứu về execution trong Text-to-SQL với các cách học từ preference và cập nhật model trên dữ liệu phân tán.
- **P 2.1.1–2.1.2** Các phương pháp Text-to-SQL nêu ở đây gắn câu hỏi với schema hoặc điều chỉnh cách sinh query, và khi có train cho tác vụ này thì dữ liệu được gộp ở một site.
- **P 2.2.1** Kết quả chạy SQL có thể lọc, sửa hoặc xếp hạng các ứng viên trong lúc sinh đáp án.
- **P 2.2.2** Execution reward có thể dùng để train model tập trung, còn FedExec-SQL dùng kết quả chạy query để client xếp thứ tự các ứng viên cho cùng câu hỏi.
- **P 2.3.1–2.3.2** Các phương pháp federated learning khác nhau ở phần model cần trao đổi, cách tính local update và cách đặt trọng số khi gộp.
- **P 2.3.3** Zhang và cộng sự điều chỉnh trọng số theo mức giảm loss trong khi vẫn train trên gold SQL, còn FedExec-SQL giữ weighted adapter averaging và dùng execution để giám sát query do model sinh.
- **P 2.4.1–2.4.2** Các cách học từ preference đi từ reward model sang DPO, rồi tới việc tạo lại pair từ model hiện tại và bổ sung NLL cho đáp án được chọn.
- **P 2.4.3** Các phương pháp dùng execution để tạo pair đều train tại một site có dữ liệu train và database dùng để chạy SQL.
- **P 2.4.4** Federated training đã dùng cả preference có sẵn và kết quả kiểm chứng được, tạo cơ sở để dùng database của client nhằm tạo lại các pair cho Text-to-SQL.
- **P 2.5.1** Bảng 1 phân biệt FedDPO dùng pair và reference cố định, các phương pháp học từ correctness hoặc trajectory thành công, và FedExec-SQL tạo lại pair bằng execution tại client với reference của từng round.

## 3. Phương pháp

- **P 3.0** Mỗi client kiểm tra query theo gold result trên schema của mình rồi học từ các mẫu do cùng một global model sinh ra và chấm theo cùng reference.
- **P 3.1.1** Đơn vị dữ liệu là câu hỏi, database và gold SQL, với cùng format prompt trong training, sampling và evaluation.
- **P 3.1.2–3.1.3** Bài toán tối đa hóa EX trên database chưa dùng khi train được thực hiện bằng loss khả vi có trọng số ở mỗi round (Phương trình 1–2).
- **P 3.2.1** Hình tổng quan theo chân global adapter từ warm-up trên gold SQL đến tạo pair từ các mẫu có đủ hai nhãn, cập nhật tại client và gộp adapter trên server (Hình 2).
- **P 3.3.1** Quá trình khởi tạo bắt đầu bằng LoRA adapter chung có mức thay đổi weights bằng 0 rồi tiếp tục với các round FedAvg SFT warm-up.
- **P 3.3.2** Warm-up dùng FedAvg SFT trên gold SQL để global model có thể sinh mẫu đúng cho các pair sau đó (Phương trình 3).
- **P 3.4.1** Client giữ các lần sinh từ global model hiện tại, kể cả mẫu lặp, để lấy ứng viên đúng và sai trên từng câu hỏi (Phương trình 4).
- **P 3.5.1–3.5.2** Client chạy SQL ở chế độ read-only, gán nhãn bằng gold result và chia các mẫu có nhãn thành hai tập giữ nguyên số lần lặp (Phương trình 5–6).
- **P 3.6.1** Client lấy cùng số pair từ mỗi câu có cả hai nhãn và database có dữ liệu, vì trên database rỗng các query khác nhau có thể cho cùng kết quả rỗng (Phương trình 7–8).
- **P 3.6.2** Tạo lại pair ở mỗi preference round giúp client học từ lỗi hiện tại của global model và dùng được câu hỏi mới có đủ hai nhãn.
- **P 3.7.1** DPO đo thay đổi tương quan giữa mẫu đúng và mẫu sai so với global model đầu round, được giữ cố định làm reference trong lúc client train (Phương trình 9).
- **P 3.7.2–3.7.3** Loss của mỗi pair kết hợp DPO và NLL trên mẫu đúng, rồi client lấy trung bình các pair loss, vì preference term có thể giảm ngay cả khi likelihood của cả hai mẫu cùng giảm (Phương trình 10–11).
- **P 3.8.1–3.8.2** Server gộp từng LoRA factor theo số câu hỏi hoặc số pair, còn dữ liệu tạo nên loss vẫn nằm tại client (Phương trình 12).
- **P 3.9.1** Thuật toán nối các bước từ adapter ban đầu đến global adapter cuối với quy tắc chỉ cập nhật khi client có pair trong preference round (Thuật toán 1).

## 4. Thiết lập và kết quả thực nghiệm

- **P 4.0** Thực nghiệm so sánh global model sau cùng số round mặc định để đánh giá độ chính xác, độ chênh giữa các partition và chi phí.
- **P 4.1.1** Bốn câu hỏi lần lượt xét EX, phân phối dữ liệu giữa client, overhead và đóng góp của từng thành phần.
- **P 4.2.1** Hai benchmark tách database train khỏi database evaluation và loại câu hỏi trên database Spider rỗng khi tạo pair (BIRD train 9.428 câu trên 69 database, BIRD dev 1.534 câu, Spider train 8.659 câu trên 146 database, Spider test 2.147 câu, Spider dev 1.034 câu, Spider-Syn 1.034 câu, Spider-Realistic 508 câu).
- **P 4.2.2** Mỗi database thuộc về một client và được xếp tier theo độ khó trước khi chia Dirichlet, với α nhỏ làm database trong mỗi tier tập trung vào ít client hơn (4 tier, thiết lập chính α = 0.1 với 5 client, BIRD thêm IID và α = 0.5, có cấu hình 20 client và 5 trong 10 client mỗi round).
- **P 4.3.1** Đoạn này nêu model, prompt và cấu hình LoRA, với giới hạn chuỗi riêng để người đọc dễ tái lập (rank 16, scaling 32, 3 hàng ví dụ mỗi bảng Spider, giới hạn 7.168 token cho model chính và 8.704 cho DeepSeek).
- **P 4.3.2** Các thiết lập train được đặt cùng nhau cho hai giai đoạn (4 round gồm 2 warm-up, 1 local epoch mỗi round, 10 mẫu và 2 pair, temperature 1, top-p 1, tối đa 256 token/mẫu, β = 0.1, λ = 1, batch hiệu dụng 16, learning rate SFT 0.0002 và preference 0.00005).
- **P 4.3.3** Đoạn này nêu decoding, seed, phần cứng và phần mềm dùng để lặp lại thí nghiệm (greedy tối đa 256 token, seed chia 42, seed train 0 và 1–2 cho so sánh BIRD, một RTX A5000 và 16 luồng CPU để gán nhãn).
- **P 4.4.1** Các baseline SFT phân biệt tác dụng của train riêng, gộp dữ liệu, thêm round và ràng buộc local update (Local và Centralized SFT 3 epoch, FedAvg SFT thêm 1 round, FedProx dùng μ = 0.01 trên BIRD).
- **P 4.4.2–4.4.3, đoạn 1** FedDPO dùng chung warm-up và thiết lập preference nhưng giữ nguyên pair và reference từ preference round đầu, với loss chỉ gồm DPO.
- **P 4.4.2–4.4.3, đoạn 2** Sau cùng federated warm-up, các variant tách riêng việc train gold SQL ở thiết lập preference, train chỉ NLL trên mẫu đúng, và train preference trên dữ liệu gộp.
- **P 4.5.1** EX so sánh kết quả chạy query theo quy tắc của mỗi benchmark, còn TS kiểm tra đáp án trên các database biến thể của Spider dev (BIRD 30 giây cho cả hai query và Spider 60 giây mỗi query).
- **P 4.5.2–4.5.3** Độ đúng được ghép theo câu để kiểm định McNemar với hiệu chỉnh Holm, còn upload, GPU time, thời gian gán nhãn trên CPU và peak VRAM được báo riêng.
- **P 4.6.1.1** Cùng số round, FedExec-SQL cải thiện EX so với FedAvg SFT trên hai benchmark (BIRD dev trung bình qua 3 seed là 48.65% so với 43.63%, tăng 5.02 điểm, Spider test qua 1 seed là 78.20% so với 74.71%, tăng 3.49 điểm, ngưỡng kiểm định 0.05 sau hiệu chỉnh Holm).
- **P 4.6.1.2** FedAvg SFT chỉ thấp hơn Centralized SFT dưới một điểm, còn FedExec-SQL train trên cùng dữ liệu được chia cho các client đạt EX cao hơn Centralized SFT (FedAvg SFT thấp hơn 0.72 điểm trên BIRD dev và 0.32 trên Spider test, FedExec-SQL cao hơn 5.47 và 3.17 điểm).
- **P 4.6.1.3** Sau cùng warm-up, preference round đầu đã vượt EX tốt nhất của FedAvg SFT trong các round được so sánh (46.22% trên BIRD dev và 77.46% trên Spider test, Hình 3 và Bảng 7).
- **P 4.6.1.4** FedExec-SQL giảm khoảng một nửa lỗi thực thi so với FedAvg SFT ở cùng số round (BIRD dev từ 268 xuống 128, Spider test từ 173 xuống 84).
- **P 4.6.1.5** Ưu thế xuất hiện trên cả hai model khác và trên các bộ Spider có cách hỏi hoặc cách kiểm tra đáp án khác (Spider test 66.19% và +2.10 điểm với Qwen2.5-Coder-0.5B, 76.20% và +5.40 với DeepSeek-Coder-1.3B, EX và TS tăng trên cả ba bộ có suite).
- **P 4.6.2.1** FedExec-SQL tăng EX trên mọi partition 5 client của BIRD, kể cả partition lệch độ khó nhất (tăng từ 4.57 đến 6.19 điểm).
- **P 4.6.2.2–4.6.2.3** Gain vẫn có khi cả 10 client tham gia, còn các cấu hình 20 client và partial participation được liệt kê riêng (tăng 5.28 điểm trên BIRD dev khi α = 0.5 và cả 10 client tham gia).
- **P 4.6.2.4** Các update cùng hướng ít triệt tiêu khi lấy trung bình, và mức đồng hướng của preference round đầu cao hơn khi tiếp tục FedAvg SFT từ cùng warm-up (mean pairwise cosine 0.31 trên BIRD và 0.27 trên Spider, so với giá trị gần 0 của FedAvg SFT).
- **P 4.6.3.1–4.6.3.2** Client dùng thêm compute để lấy supervision từ execution, trong khi payload theo round giữ nguyên (adapter chiếm 2.4% kích thước model, GPU time tăng 27% trên BIRD và 12% trên Spider, gán nhãn trên CPU mất 65.6 và 1.1 phút mỗi client).
- **P 4.6.3.3** FedExec-SQL vượt FedAvg SFT chạy thêm một round với GPU time gần bằng trên BIRD và ít hơn trên Spider (chênh 5.80 điểm EX trên BIRD dev và 4.28 điểm trên Spider test, Bảng 6).
- **P 4.7.1** No preference term tăng EX so với FedAvg SFT at the preference-round settings, còn preference term tăng EX và giảm thêm lỗi nhờ dùng mẫu sai (tăng thêm 3.52 điểm trên BIRD dev và 1.26 trên Spider test, giảm lỗi từ 228 xuống 128 và từ 126 xuống 84).
- **P 4.7.2, đoạn 1** Tạo lại pair cùng với đổi reference đóng góp nhiều hơn trên BIRD, còn NLL đóng góp nhiều hơn trên Spider (FedDPO thấp hơn 3.26 và 4.89 điểm, giữ pair và reference cố định mất 2.61 và 0.18 điểm, bỏ NLL mất 0.65 và 1.35).
- **P 4.7.2, đoạn 2** Ở 4 round, warm-up tăng EX trên BIRD dev và Spider test, đồng thời tăng TS ở cả ba bộ Spider có suite chính thức (EX tăng 3.06 và 0.18 điểm, TS tăng 3.20 trên Spider dev, 4.16 trên Spider-Syn và 5.11 trên Spider-Realistic).
- **P 4.7.3, đoạn 1** Sau cùng checkpoint federated warm-up, train preference phân tán và Preference rounds at one site cho EX gần nhau (phân tán hơn 0.65 điểm trên BIRD dev và một site hơn 0.75 điểm trên Spider test).
- **P 4.7.3, đoạn 2** So sánh client train riêng bắt đầu sau 2 epoch local SFT rồi chạy số preference round như trong cấu hình federated (kết quả đang chờ).
- **P 4.7.3, đoạn 3** EX của adapter sau preference round đầu ít phụ thuộc vào cách đặt trọng số trong các phương án đã thử (thay trọng số làm EX đổi tối đa 0.20 điểm trên BIRD dev và 0.52 trên Spider test).
- **P 4.8.1–4.8.3** Warm-up tạo điểm xuất phát chung, còn việc tạo lại pair giữ cho supervision bám vào mẫu đúng và lỗi mà global model hiện tại sinh ra (Bảng 7).
- **P 4.8.2** Cùng tiêu chí gold result cho phép dùng kết quả từ các database có schema khác nhau làm supervision cho một model chung (độ đồng hướng ở preference round đầu trong Bảng 5 và so sánh Preference rounds at one site trong Bảng 7).

## 5. Kết luận

- **P 5.1** Local execution giúp nâng EX qua các partition, vượt Centralized SFT và cho kết quả gần với Preference rounds at one site sau cùng checkpoint warm-up (gain so với FedAvg SFT trung bình 5.02 điểm qua 3 seed trên BIRD dev và 3.49 điểm trên Spider test).
- **P 5.2** Phạm vi bằng chứng phụ thuộc vào gold SQL, database truy vấn được, chi phí kiểm tra tại client và nguy cơ lộ thông tin qua adapter (câu hỏi tiếng Anh trên SQLite, tối đa 10 client trong các so sánh full participation).
- **P 5.3** Hướng tiếp theo là thử federation lớn hơn, dùng differential privacy cho adapter, kiểm tra query trên vài phiên bản database để giảm nhãn dương tính giả và thử cách học khác từ local execution.
