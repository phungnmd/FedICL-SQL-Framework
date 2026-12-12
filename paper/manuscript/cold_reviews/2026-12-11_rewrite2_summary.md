## Tóm tắt

- **P 00** FedExec-SQL dùng kết quả chạy query tại client để tạo pair từ global model, rồi học từ các pair đó để tăng EX trên cả hai benchmark và qua các partition BIRD đã thử (BIRD dev trung bình qua 3 seed đạt 48.65% so với 43.63%, tăng 5.02 điểm, Spider test đạt 78.20% so với 74.71%, tăng 3.49 điểm, upload mỗi client mỗi round giữ nguyên và lỗi thực thi giảm khoảng một nửa).

## 1. Giới thiệu

- **P 1.1** Text-to-SQL cho phép hỏi database bằng ngôn ngữ tự nhiên, và open model cỡ 0.5 đến 1.5 tỷ tham số có thể chạy trên phần cứng của tổ chức nếu đã được train cho tác vụ.
- **P 1.2** Khi mỗi tổ chức có ít câu hỏi đã gán gold SQL và không thể gộp dữ liệu, federated Text-to-SQL cho họ train chung bằng cách trao đổi model update.
- **P 1.3, phần SFT** Gộp cùng bộ annotation về một site giúp SFT tăng chưa tới một điểm EX trên mỗi benchmark, nhưng cả hai cách đều học theo gold SQL và FedAvg SFT vẫn để lại lỗi thực thi (268 trên 1.534 dự đoán BIRD dev sau 4 round, Bảng 2).
- **P 1.3, ví dụ** Query đếm số hàng chạy được nhưng trả sai đáp án cho câu hỏi về số trang Wikipedia tiếng Catalan, và client thấy lỗi khi so với gold result (Hình 1).
- **P 1.4** Thông tin nhạy cảm buộc client kiểm tra query tại chỗ, nên một model chung phải học từ các update trên schema, workload và phân phối câu hỏi khác nhau mà không gom dữ liệu thực thi.
- **P 1.5** Các nghiên cứu trước dùng gold SQL, preference có sẵn hoặc kết quả chạy query ở nơi train tập trung, dẫn đến câu hỏi làm sao các client có thể học chung từ phản hồi do chính họ tạo ra.
- **P 1.6** FedExec-SQL tận dụng gold result để tạo pair tại client, dùng global model của vòng hiện tại để sinh mẫu và làm reference cho DPO cùng NLL, rồi dùng FedAvg gộp các LoRA adapter và đánh giá model qua các client partition.
- **P 1.7** Các đóng góp gồm framework giữ dữ liệu tại client, cách tạo preference từ execution, lịch cập nhật pair và reference từ global model từng round, cùng kết quả tăng EX trên các partition BIRD đã thử với upload giữ nguyên (BIRD dev tăng trung bình 5.02 điểm qua 3 seed, Spider test tăng 3.49 điểm và lỗi thực thi giảm khoảng một nửa trên cả hai benchmark).
- **P 1.8** Phần còn lại lần lượt trình bày nghiên cứu liên quan, phương pháp, thực nghiệm và kết luận.

## 2. Nghiên cứu liên quan

- **P 2.0** Mục này nối các nghiên cứu về execution trong Text-to-SQL với các cách học từ preference và cập nhật model trên dữ liệu phân tán.
- **P 2.1.1–2.1.2** Các phương pháp Text-to-SQL nêu ở đây gắn câu hỏi với schema hoặc điều chỉnh cách sinh query, và khi có train cho tác vụ này thì dữ liệu được gộp ở một site.
- **P 2.2.1** Kết quả chạy SQL có thể lọc, sửa hoặc xếp hạng các ứng viên trong lúc sinh đáp án.
- **P 2.2.2** Các phương pháp dùng execution reward để train generator cần truy cập được database dùng để chạy query ngay tại nơi train.
- **P 2.3.1–2.3.2** Từ cách FedAvg gán trọng số theo lượng dữ liệu, FedProx và FedCO thay đổi cách tính hoặc cách gộp update, còn OpenFedLLM và LESFT dùng LoRA để giới hạn phần tham số cần train.
- **P 2.3.3** Zhang và cộng sự thu hẹp khoảng cách exact match với train tập trung bằng cách chỉnh trọng số theo mức giảm loss trong khi gold SQL vẫn là mục tiêu train tại client.
- **P 2.4.1–2.4.2** Các cách học từ preference đi từ reward model sang DPO, rồi tới việc tạo lại pair từ model hiện tại và bổ sung NLL cho đáp án được chọn.
- **P 2.4.3** Các phương pháp dùng execution để tạo pair đều train tại một site có dữ liệu train và database dùng để chạy SQL.
- **P 2.4.4, đoạn 1** FedDPO và các biến thể dùng preference có sẵn tại client, còn FedBiscuit dựa trên preference của client để gán nhãn pair phục vụ DPO tại server.
- **P 2.4.4, đoạn 2** Các hướng khác dùng correctness reward hoặc trajectory thành công trong các tác vụ có thể kiểm chứng kết quả.
- **P 2.5.1** Bảng 1 cho thấy FedExec-SQL dùng execution để tạo lại pair cho Text-to-SQL tại client, đồng thời dùng global model từng round làm reference và gộp LoRA adapter bằng FedAvg.

## 3. Phương pháp

- **P 3.0** Sau warm-up trên gold SQL, mỗi client chạy các mẫu của global model trên database của mình để tạo pair và dùng cùng model đầu round làm reference trước khi server gộp adapter.
- **P 3.1.1** Đơn vị dữ liệu là câu hỏi, database và gold SQL, với cùng format prompt trong training, sampling và evaluation.
- **P 3.1.2–3.1.3** Bài toán tối đa hóa EX trên database chưa dùng khi train được thực hiện bằng loss khả vi có trọng số ở mỗi round (Phương trình 1–2).
- **P 3.2.1** Hình tổng quan theo chân global adapter từ warm-up trên gold SQL đến tạo pair từ các mẫu có đủ hai nhãn, cập nhật tại client và gộp adapter trên server (Hình 2).
- **P 3.3.1** Quá trình khởi tạo bắt đầu bằng LoRA adapter chung có mức thay đổi weights bằng 0 rồi tiếp tục với các round FedAvg SFT warm-up.
- **P 3.3.2** Warm-up dùng FedAvg SFT trên gold SQL để global model có thể sinh mẫu đúng cho các pair sau đó (Phương trình 3).
- **P 3.4.1** Client giữ các lần sinh từ global model hiện tại, kể cả mẫu lặp, để lấy ứng viên đúng và sai trên từng câu hỏi (Phương trình 4).
- **P 3.5.1** Client dùng gold result trên database ở chế độ read-only để gán nhãn, bỏ mẫu bị cắt và bỏ cả câu hỏi nếu chạy gold SQL không cho kết quả dùng được (Phương trình 5).
- **P 3.5.2** Các mẫu đã có nhãn vào hai nhóm đúng và sai để tạo pair, mỗi lần sinh vẫn được tính riêng dù nội dung lặp lại (Phương trình 6).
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
- **P 4.4.2–4.4.3, đoạn 1** FedDPO bắt đầu với cùng warm-up và cùng pair gán nhãn bằng execution để so cách dùng loss và cập nhật pair, rồi giữ nguyên pair và reference từ round đầu và chỉ dùng DPO.
- **P 4.4.2–4.4.3, đoạn 2** Các ablation tách thay đổi về dữ liệu giám sát, làm mới pair và reference, NLL, warm-up và cách gộp adapter, với checkpoint xuất phát phù hợp cho từng so sánh (Bảng 7).
- **P 4.5.1** EX so sánh kết quả chạy query theo quy tắc của mỗi benchmark, còn TS kiểm tra đáp án trên các database biến thể của Spider dev (BIRD 30 giây cho cả hai query và Spider 60 giây mỗi query).
- **P 4.5.2–4.5.3** Độ đúng được ghép theo câu để kiểm định McNemar với hiệu chỉnh Holm, còn upload, GPU time, thời gian gán nhãn trên CPU và peak VRAM được báo riêng.
- **P 4.6.1.1** Cùng số round, FedExec-SQL tăng EX ở mọi mức độ khó trên hai benchmark và gain tổng có ý nghĩa sau hiệu chỉnh Holm (BIRD dev trung bình qua 3 seed đạt 48.65% so với 43.63%, tăng 5.02 điểm, Spider test đạt 78.20% so với 74.71%, tăng 3.49 điểm, run BIRD trong Hình 3 tăng 6.19 điểm).
- **P 4.6.1.2** Nếu giữ mục tiêu SFT, EX của hai cách train gần nhau, còn khi đối chiếu hai model thì FedExec-SQL đạt EX cao hơn Centralized SFT (FedAvg SFT thấp hơn 0.72 điểm trên BIRD dev và 0.32 trên Spider test, FedExec-SQL cao hơn 5.47 và 3.17 điểm).
- **P 4.6.1.3** Sau cùng warm-up, preference round đầu đã vượt EX tốt nhất của FedAvg SFT trong các round được so sánh (46.22% trên BIRD dev và 77.46% trên Spider test, Hình 3 và Bảng 7).
- **P 4.6.1.4** FedExec-SQL giảm khoảng một nửa lỗi thực thi so với FedAvg SFT ở cùng số round (BIRD dev từ 268 xuống 128, Spider test từ 173 xuống 84).
- **P 4.6.1.5** Ưu thế xuất hiện trên cả hai model khác và trên các bộ Spider có cách hỏi hoặc cách kiểm tra đáp án khác (Spider test 66.19% và +2.10 điểm với Qwen2.5-Coder-0.5B, 76.20% và +5.40 với DeepSeek-Coder-1.3B, EX và TS tăng trên cả ba bộ có suite).
- **P 4.6.2.1–4.6.2.2** FedExec-SQL tăng EX qua các mức lệch độ khó đã so sánh, kể cả khi tăng số client và giữ full participation (gain 4.57 đến 6.19 điểm ở 5 client và 5.28 điểm ở 10 client, Bảng 4 cũng có cấu hình 20 client và partial participation).
- **P 4.6.2.3** Trên BIRD dev, model FedAvg SFT chung đạt EX cao hơn model Local SFT tốt nhất ở partition chính (Bảng 2).
- **P 4.6.2.4** Update của các client đồng hướng hơn các đối chứng ở preference round đầu và kém đồng hướng hơn ở round sau (mean pairwise cosine ở round đầu 0.31 trên BIRD và 0.27 trên Spider, so với gần 0 khi tiếp tục FedAvg SFT).
- **P 4.6.3.1–4.6.3.2** Client dùng thêm compute để lấy supervision từ execution, trong khi payload theo round giữ nguyên (adapter chiếm 2.4% kích thước model, GPU time tăng 27% trên BIRD và 12% trên Spider, gán nhãn trên CPU mất 65.6 và 1.1 phút mỗi client).
- **P 4.6.3.3** FedExec-SQL vượt FedAvg SFT chạy thêm một round với GPU time gần bằng trên BIRD và ít hơn trên Spider (chênh 5.80 điểm EX trên BIRD dev và 4.28 điểm trên Spider test, Bảng 6).
- **P 4.7.1** No preference term tăng EX so với FedAvg SFT at the preference-round settings, còn preference term tăng EX và giảm thêm lỗi nhờ dùng mẫu sai (tăng thêm 3.52 điểm trên BIRD dev và 1.26 trên Spider test, giảm lỗi từ 228 xuống 128 và từ 126 xuống 84).
- **P 4.7.2** Trên BIRD, chênh lệch khi bỏ riêng từng thành phần cộng lại bằng chênh lệch tới FedDPO, còn trên Spider chỉ cần giữ một trong hai là đã gần FedExec-SQL (BIRD dev mất 2.61 điểm khi giữ pair và reference cố định, 0.65 khi bỏ NLL, 3.26 khi bỏ cả hai, Spider test giữ một thành phần thì kém tối đa 1.35 điểm còn FedDPO kém 4.89).
- **P 4.7.2.1** Warm-up giúp model sinh được mẫu đúng để ghép pair, đồng thời tăng EX trên BIRD dev và Spider test và tăng TS ở các bộ có suite chính thức (4 round, EX tăng 3.06 và 0.18 điểm, chênh lệch TS ở caption Bảng 3).
- **P 4.7.3, đoạn 1** Sau cùng federated warm-up, preference round phân tán và chạy tại một site cho EX gần nhau, và EX sau preference round đầu ít đổi khi gộp lại cùng adapter với trọng số khác (phân tán hơn 0.65 điểm trên BIRD dev, một site hơn 0.75 điểm trên Spider test, trọng số xem Bảng 7).
- **P 4.7.3, đoạn 2** Hàng client train riêng cho biết mean và khoảng EX trên BIRD dev của các model bắt đầu từ local SFT của từng client (Bảng 7).
- **P 4.8.1** So sánh với mẫu bị loại cho model biết nên tránh query nào của chính mình, phù hợp với việc lỗi thực thi giảm thêm trên cả hai benchmark khi có preference term (Bảng 7).
- **P 4.8.3** TS tăng sau warm-up gợi ý rằng query thường giữ đúng kết quả hơn khi dữ liệu trong database thay đổi, và kết quả BIRD cho thấy lợi ích của việc cập nhật pair theo lỗi model đang mắc (Bảng 3 và Bảng 7).
- **P 4.8.2** Cùng tiêu chí gold result giúp các client có cơ sở chung để train, phù hợp với update đồng hướng hơn ở preference round đầu và EX gần với khi train preference tại một site từ cùng warm-up (Bảng 5 và Bảng 7).

## 5. Kết luận

- **P 5.1** Local execution giúp nâng EX qua các partition, vượt Centralized SFT và cho kết quả gần với Preference rounds at one site sau cùng checkpoint warm-up (gain so với FedAvg SFT trung bình 5.02 điểm qua 3 seed trên BIRD dev và 3.49 điểm trên Spider test).
- **P 5.2** Phạm vi bằng chứng phụ thuộc vào gold SQL, database truy vấn được, chi phí kiểm tra tại client và nguy cơ lộ thông tin qua adapter (câu hỏi tiếng Anh trên SQLite, tối đa 10 client trong các so sánh full participation).
- **P 5.3** Hướng tiếp theo là thử federation lớn hơn, dùng differential privacy cho adapter, kiểm tra query trên vài phiên bản database để giảm nhãn dương tính giả và thử cách học khác từ local execution.
