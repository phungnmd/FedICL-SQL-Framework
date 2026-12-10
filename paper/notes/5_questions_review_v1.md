# 5-Questions CMC Review (v1)

> **Bản ghi của một phiên bản cũ.** File này mô tả bản PDF 20 trang ngày 2026-12-09, trước các sửa của commit `8fa78dc` và trước lượt viết lại văn sau tag `v3`. Đây là bản ghi, không cập nhật theo bài: các nhận định về bài trong file (số trang, section, bảng, Supplementary, câu trích) có thể không còn đúng. Trạng thái hiện tại của bài: `paper/manuscript/OUTLINE.md`, mục 1.

- **Manuscript:** *FedExec-SQL: A Federated Learning Framework for Text-to-SQL with Preference Optimization from Client-Side Execution*
- **Source reviewed:** `paper/manuscript/build/main.pdf` (Version December 9, 2026, 20 pages; blind review based strictly on `main.pdf`)
- **Target journal:** *Computers, Materials & Continua* (CMC), Tech Science Press
- **Review date:** 2026-12-09
- **Overall recommendation:** Minor-to-Major Revision (strong acceptance potential once reproducibility details, missing experiment cells, and submission placeholders are addressed)

## Tóm tắt điểm đánh giá

| Tiêu chí | Mức đạt (theo chuẩn CMC) | Nhận định ngắn |
| :--- | :--- | :--- |
| 1. Significance | Khá tốt | Bài toán thực tế; phát hiện thực nghiệm đáng giá (học từ thực thi cục bộ vượt Centralized SFT mà giữ nguyên chi phí truyền tải). |
| 2. Novelty | Trung bình - Khá | Đủ mới ở góc độ bài toán và tích hợp khung hệ thống cho CMC; phần thuật toán cốt lõi kế thừa trực tiếp CodeLutra/Iterative RPO + FedAvg. |
| 3. Methodology | Khá (cần bổ sung) | Thiết kế có đối chứng tốt và kiểm định thống kê; còn khuyết một số ô bảng, lệch epoch ở Centralized SFT và chưa rõ hội tụ sau vòng 4. |
| 4. Verifiability | Chưa đạt ở bản hiện tại | Thiếu link repo (`To be completed.`), thiếu nhiều siêu tham số huấn luyện/LoRA và chi tiết pipeline ngay trong bài. |
| 5. Presentation | Tốt | Viết mạch lạc, hình vẽ đẹp và rõ ràng; cần hoàn thiện các mục template còn trống và chỉnh vài chi tiết bảng/float nhỏ. |

---

## Câu Hỏi 1: Significance – Nghiên Cứu Này Có Quan Trọng Không?

**Kết luận:** Có giá trị thực tiễn rõ ràng và phù hợp với phạm vi ứng dụng của CMC.

### Điểm mạnh
- **Bối cảnh thực tế:** Huấn luyện chung một small language model (0.5B-1.5B) cho Text-to-SQL giữa các tổ chức như bệnh viện, ngân hàng, nơi database và câu hỏi có nhãn không thể rời khỏi hạ tầng nội bộ, là nhu cầu thực và phù hợp với độc giả CMC.
- **Phát hiện thực nghiệm đáng chú ý:** Trên cả BIRD dev và Spider test, việc gom toàn bộ gold SQL để huấn luyện tập trung (Centralized SFT) chỉ tăng chưa tới 1 điểm EX so với FedAvg SFT (+0.72 trên BIRD dev, +0.32 trên Spider test; Table 2). Ngược lại, tận dụng tín hiệu thực thi SQL cục bộ tại client (FedExec-SQL) tăng trung bình **+5.02 điểm EX** trên BIRD dev (3 seeds; +6.19 ở seed 0) và **+3.49 điểm EX** trên Spider test, vượt cả Centralized SFT (+5.47 trên BIRD dev ở seed 0, +3.17 trên Spider test) đồng thời giảm khoảng một nửa số lỗi thực thi (268 xuống 128 trên BIRD dev; 173 xuống 84 trên Spider test).
- **Không tăng chi phí truyền tải:** Mỗi vòng, client vẫn chỉ tải lên 1 LoRA adapter (73.9 MB so với 3,087.4 MB của full model) và 1 số nguyên biểu thị số mẫu huấn luyện (Section 6.4, dòng 402-404).

### Giới hạn về tầm ảnh hưởng
- **Giả định dữ liệu vẫn nặng:** Phương pháp vẫn yêu cầu mỗi client phải có sẵn **gold SQL cho toàn bộ câu hỏi huấn luyện** cùng database chạy được có dữ liệu thực (Section 7, dòng 428). Do đó, phương pháp giúp khai thác tốt hơn nhãn đã có chứ chưa giải quyết bài toán thiếu nhãn gold SQL ở doanh nghiệp.
- **Quy mô liên bang còn hẹp:** Thử nghiệm chủ yếu với $K=5$ clients (1 cấu hình $K=10$), 100% client tham gia mọi vòng (full participation), đồng bộ, chỉ trên SQLite và tiếng Anh.
- **Chi phí CPU thực thi trên BIRD khá lớn:** Trung bình 65.6 phút CPU/client cho 2 vòng preference trên 16 luồng (Table 6), phần lớn do các câu truy vấn chạm ngưỡng timeout (dòng 408-409). Với database sản xuất lớn hơn SQLite benchmark, chi phí này có thể thành nút thắt.

---

## Câu Hỏi 2: Novelty – Nghiên Cứu Này Có Mới Không?

**Kết luận:** Tính mới nằm ở mức **tích hợp khung phương pháp cho miền bài toán mới** (application/framework novelty). Mức này thường đủ cho CMC, nhưng sẽ bị đánh giá là cải tiến từng phần (incremental) nếu xét theo chuẩn hội nghị thuật toán thuần túy.

### Điểm mới
- Lần đầu đưa tín hiệu giám sát từ thực thi SQL cục bộ (client-side execution labels) vào bài toán federated cross-domain Text-to-SQL với SLM. Công trình federated Text-to-SQL trước đó (Zhang et al. [13]) chỉ chạy SFT trên gold SQL với T5-base cho tập single-domain và đo bằng exact string match; còn FedDPO [14] giả định mỗi client đã có sẵn tập cặp preference cố định.
- Thiết kế lịch trình liên bang rõ ràng: FedAvg SFT warm-up + sinh mẫu và tạo cặp lại ở mỗi vòng preference từ global model $\pi_{\theta^{t-1}}$ + dùng chung $\pi_{\theta^{t-1}}$ làm reference cho mọi client + gộp trọng số theo số cặp $|\mathcal{P}_k^t|$ (tự bỏ qua client không có cặp nào, Algorithm 1).

### Điểm hạn chế về tính mới
- **Bước cục bộ kế thừa trực tiếp công trình tập trung:** Việc lấy mẫu $N$ câu từ mô hình hiện tại, thực thi so với gold SQL, ghép cặp đúng/sai và tối ưu $L_{\text{DPO}} + \lambda L_{\text{NLL}}$ với mô hình vòng trước làm reference thực chất là đưa Iterative RPO [24] và CodeLutra [11] vào khung FedAvg. Tác giả nêu rõ điều này (dòng 129, 330), giúp định vị trung thực nhưng cũng cho thấy tính mới về mặt thuật toán tối ưu không cao.
- **Phía federated learning không có đóng góp thuật toán mới:** Aggregation vẫn là FedAvg tiêu chuẩn (trung bình riêng hai ma trận nhân tử LoRA, dòng 327-328), chưa có cơ chế xử lý sự mất cân bằng số lượng/chất lượng cặp preference giữa các client non-IID, cũng chưa tích hợp cơ chế bảo mật như differential privacy (được đẩy sang future work ở dòng 431-432).

---

## Câu Hỏi 3: Methodology – Nghiên Cứu Được Thực Hiện Đúng Không?

**Kết luận:** Thiết kế thực nghiệm có kỷ luật và kiểm soát biến khá tốt, nhưng tồn tại 6 điểm yếu cụ thể cần giải trình hoặc bổ sung.

### Điểm mạnh phương pháp
- Database huấn luyện và đánh giá hoàn toàn tách biệt trên cả BIRD và Spider (dòng 276-277); có đánh giá Test-Suite Accuracy (TS) trên Spider dev, Spider-Syn và Spider-Realistic để kiểm tra độ đúng ngữ nghĩa khi dữ liệu bảng thay đổi (Table 4).
- So sánh công bằng từ cùng điểm khởi đầu: FedAvg SFT, FedDPO và FedExec-SQL cùng tiếp tục từ adapter sau vòng 2 warm-up. Có ablation `FedAvg SFT, preference-round settings` (Table 5) loại trừ khả năng cải thiện chỉ đến từ việc hạ learning rate xuống $5\times 10^{-5}$.
- Dùng kiểm định thống kê cặp phù hợp (two-sided exact McNemar test kèm hiệu chỉnh Holm, dòng 317-319) và chạy 3 seeds cho so sánh chính trên BIRD dev (dòng 347-351).
- Phân rã thành phần giữa FedExec-SQL và FedDPO (tái tạo cặp/reference và NLL term) chặt chẽ và khớp số học hoàn toàn giữa Table 2 và Table 5 (+2.61 và +0.65 = +3.26 trên BIRD dev; +4.71 và +3.54 trong khoảng cách 4.89 trên Spider test).

### Các vấn đề phương pháp cần xử lý
1. **Chênh lệch ngân sách epoch với Centralized SFT và Local SFT:** Local SFT và Centralized SFT chỉ chạy **3 epochs** (Table 2, dòng 294-295), trong khi các phương pháp federated chạy **4 rounds** (tương đương 4 local epochs). Bài không giải thích lý do dừng ở 3 epochs (chẳng hạn có bị overfitting ở epoch 4 hay không). Ngoài ra, trên BIRD, tổng thời gian tường mỗi client của FedExec-SQL là $175.8 + 65.6 = 241.4$ phút so với $138.4$ phút của FedAvg SFT (+74% tổng thời gian); tác giả có kiểm chứng vòng 5 cho FedAvg SFT trên Spider để cân bằng thời gian GPU (dòng 409-410), nhưng chưa làm tương tự trên BIRD.
2. **Bất nhất giữa kết quả 3 seeds và seed 0 trong các bảng/hình:** Abstract, Introduction và Conclusion báo cáo mức tăng trung bình 3 seeds trên BIRD dev là **+5.02 điểm** (43.63% lên 48.65%, std 0.25 vs 1.04). Tuy nhiên, Table 2, Table 3, Table 5 và Fig. 3A đều dùng **seed 0 (+6.19 điểm)**, tức seed có chênh lệch thuận lợi nhất trong khoảng 4.18-6.19 (vì FedAvg SFT ở seed 0 tụt xuống 42.57%, thấp hơn trung bình 3 seeds hơn 1 điểm). Nên trình bày trung bình $\pm$ std 3 seeds ngay trong Table 2 (và nếu có điều kiện, chạy 3 seeds cho cả FedDPO, FedProx và Spider test).
3. **Thiếu đối xứng trong ma trận thực nghiệm giữa BIRD và Spider:**
   - Table 5 có hàng `Preference rounds at one site` (cận trên tập trung của FedExec-SQL) cho Spider test (78.95%) nhưng **để trống trên BIRD dev**, trong khi BIRD là benchmark chính.
   - Table 2 bỏ qua `Local SFT` và `FedProx SFT` trên Spider test.
   - Table 3 chỉ đánh giá các phân hoạch client trên BIRD dev và chỉ đánh giá các mô hình nền khác (`Qwen2.5-Coder-0.5B-Instruct`, `DeepSeek-Coder-1.3B-Instruct`) trên Spider test, chưa kiểm chứng chéo mô hình trên BIRD dev.
4. **Chưa đánh giá hội tụ và thiếu phân tích độ nhạy siêu tham số:** Ở vòng $T=4$ (mới chạy 2 vòng preference), đường EX của FedExec-SQL trong Fig. 3A và Fig. 3B vẫn đang dốc lên rõ rệt. Chưa rõ nếu tiếp tục vòng 5-6 mô hình sẽ tiếp tục tăng hay suy giảm. Bài cũng không có phân tích độ nhạy cho $T_w$ (mới thử 0 và 2), $N$, $M$, $\beta$, $\lambda$, và không tách tập validation riêng khi đánh giá Spider test.
5. **Điểm cần làm rõ khi so với FedDPO và Fed-SE:**
   - FedDPO sử dụng nguyên bộ siêu tham số ($5\times 10^{-5}$, $\beta=0.1$) lấy từ CodeLutra (vốn thiết kế cho DPO + NLL). Trên Spider test, FedDPO tụt điểm ngay sau vòng warm-up (Fig. 3B). Cần giải thích hoặc kiểm tra xem plain DPO có bị nhạy với learning rate/$\beta$ hay không.
   - Dòng 390 đối chiếu `No preference term` với cơ chế giám sát của Fed-SE [33]. Tuy nhiên, `No preference term` vẫn chỉ giữ lại các câu thuộc $\mathcal{Q}_k^t$ (phải có cả mẫu đúng và mẫu sai, loại bỏ các câu cả $N=10$ mẫu đều đúng; dòng 226-227), khác với một baseline rejection sampling / Fed-SE thực thụ vốn giữ mọi câu có ít nhất 1 mẫu đúng.
6. **Chưa giải thích kết quả Spider-DK ở Table 4:** Biến thể `FedExec-SQL, no warm-up rounds` đạt **67.10%** EX trên Spider-DK, vượt bản đầy đủ **63.55%** tới **+3.55 điểm** (và vượt nhẹ trên Spider-Realistic: 71.26% vs 70.47%). Phần giải thích ở dòng 385-388 lý giải rất thuyết phục trường hợp Spider-Realistic bằng chỉ số TS (57.09% vs 62.20%), nhưng hoàn toàn không đề cập tới Spider-DK (nơi không có TS).

---

## Câu Hỏi 4: Verifiability – Người Khác Có Thể Xác Minh Không?

**Kết luận:** Chưa thể tái lập độc lập từ bản thảo hiện tại. Đây là điểm yếu rõ nhất cần sửa bắt buộc trước khi gửi phản biện.

### Các hạng mục đã có
- Tên chính xác và số mẫu/database của tất cả tập dữ liệu (BIRD, Spider và 3 biến thể).
- Tên đầy đủ 3 base models, cấu hình phần cứng (1x RTX A5000 24 GB, 16 CPU threads) và phiên bản thư viện chi tiết (Python 3.11.15, PyTorch 2.11.0, CUDA 12.8, Transformers 5.10.2, PEFT 0.19.1, vLLM 0.33.0).
- Các tham số chính: $T=4, T_w=2, N=10, M=2$, temperature $=1$, max 256 new tokens, $\beta=0.1, \lambda=1$, LoRA rank 16, AdamW, LR $2\times 10^{-4}$ / $5\times 10^{-5}$, greedy decoding không dùng repetition penalty.

### Các lỗ hổng tái lập cần bổ sung
1. **Chưa cung cấp link mã nguồn:** Section 5.5 (dòng 339-341) dẫn người đọc tới repository để xem code, prompt kèm chat template, phân hoạch client và toàn bộ cấu hình, nhưng mục `Availability of Data and Materials` (trang 17, dòng 450) vẫn ghi **`To be completed.`**.
2. **Thiếu nhiều siêu tham số bắt buộc ngay trong bài viết:**
   - **LoRA:** Thiếu LoRA $\alpha$, dropout, và danh sách target modules (Section 3.2 chỉ ghi "selected linear layers").
   - **Tối ưu hóa:** Thiếu batch size / gradient accumulation cho SFT; không ghi số liệu cụ thể của `pairs per update` và `weight decay` (chỉ trích dẫn "follow CodeLutra [11]"); thiếu LR schedule (constant hay cosine, có reset sau mỗi vòng không), max sequence length, precision (bf16/fp16/fp32) và gradient clipping.
   - **Seed:** Chỉ ghi seed 0; thiếu 2 giá trị seed còn lại của chạy 3 seeds và seed lấy mẫu khi sampling.
3. **Mô tả phân tầng độ khó cho phân hoạch Dirichlet chưa khớp giữa BIRD và Spider:** Dòng 283-284 ghi *"We group databases into four tiers by the share of questions rated hard or extra-hard."* Nhãn `hard` / `extra-hard` thuộc Spider, trong khi BIRD dùng `Simple` / `Moderate` / `Challenging` (Table 2). Cần nêu rõ quy tắc chia 4 tầng cho riêng BIRD train và ngưỡng phân tầng cụ thể.
4. **Thiếu chi tiết prompt, trích xuất SQL và timeout:** Chưa in một mẫu prompt hoàn chỉnh; chưa nêu quy tắc trích xuất câu SQL từ output của model; chưa ghi rõ giới hạn timeout tính bằng giây ("the benchmark's time limit", dòng 309).
5. **Thiếu số liệu kiểm chứng phụ trợ:**
   - Chưa báo cáo $p$-value cụ thể (hoặc khoảng $p$-value) và tổng số phép kiểm định $m$ trong hiệu chỉnh Holm.
   - Chưa báo cáo điểm từng seed của thử nghiệm 3 seeds trên BIRD dev.
   - Chưa báo cáo thống kê số câu đủ điều kiện $|\mathcal{Q}_k^t|$ và số cặp $|\mathcal{P}_k^t|$ theo từng vòng/client (chỉ nêu số câu không có mẫu đúng giảm từ 4,035 xuống 2,698 ở dòng 203-204).
   - Dòng 391-392 nêu số lỗi thực thi 228 (BIRD dev) và 126 (Spider test) cho `No preference term`, nhưng Table 5 không có cột `Exec. errors` để người đọc đối chiếu.

---

## Câu Hỏi 5: Presentation – Nghiên Cứu Được Trình Bày Tốt Không?

**Kết luận:** Trình bày rất tốt, rõ ràng, chuyên nghiệp và bám sát template CMC; chỉ còn các mục chờ hoàn thiện và một số lỗi bố cục/nhất quán nhỏ.

### Điểm mạnh
- Tiếng Anh rõ ràng, gọn gàng, thuật ngữ chuẩn và nhất quán xuyên suốt từ Abstract đến Conclusion.
- Cấu trúc logic mạch lạc: đặt vấn đề -> khoảng trống nghiên cứu (Table 1) -> công thức hóa -> phương pháp (Fig. 2, Algorithm 1) -> thực nghiệm theo 4 RQ -> thảo luận và kết luận.
- Hình vẽ chất lượng cao: Fig. 1 minh họa rất trực quan sự khác biệt giữa lỗi thực thi và lỗi sai kết quả; Fig. 2 tách bạch rõ ranh giới server/client và dữ liệu cục bộ; Fig. 3 sạch, có phân biệt cả màu sắc lẫn kiểu marker, chú thích `+6.19` và `+3.49` dễ đọc.
- Bảng biểu định dạng sạch sẽ, thống nhất số chữ số thập phân, chú thích bảng đầy đủ ký hiệu.

### Các điểm cần chỉnh sửa
1. **Điền đủ các mục mẫu còn bỏ trống trước khi nộp:**
   - Trang 1: `Doi:10.32604/cmc.2026.012345`, `First Author1,*`, `1Department, Organization, City, Postcode, Country`.
   - Trang 17-18: `Funding Statement`, `Author Contributions`, `Availability of Data and Materials`, `Conflicts of Interest` đều đang là `To be completed.`.
   - Chân trang 1 có lỗi ngữ pháp nhỏ của template: `"Submitted to Comput Mater Contin. for under a Creative Commons..."` (nên kiểm tra nếu sửa được trong file cấu hình class/tex).
2. **Bố cục float của Table 1 (trang 6):** Table 1 được dẫn ở Section 2.5 (trang 5, dòng 148) nhưng trôi sang đầu trang 6, cắt ngang giữa câu dòng 159-160 (`as in` [Table 1] `BIRD.`). Nên đặt lại vị trí float để sát Section 2.5.
3. **Tính tự đủ và đồng nhất của hình/bảng:**
   - Fig. 3B có điểm Round 5 của FedAvg SFT nhưng chú thích Fig. 3 chưa giải thích điểm này.
   - Table 2 in đậm giá trị tốt nhất, trong khi Table 3, 4, 5 không in đậm.
   - Các ô trống ở cột $\Delta$ (Table 2, Table 5) và `Labeling minutes` (Table 6) nên điền `–` để thống nhất với quy ước của Table 1.
   - Table 3 gồm hai bảng đặt song song nên có nhãn `(a)` / `(b)`, và thống nhất tên model (hoặc chú thích việc rút gọn hậu tố `-Instruct`).
4. **Chi tiết nhỏ về biên tập:**
   - Dòng 336 thừa dấu phẩy: `We use vLLM 0.33.0 (vLLM project), for sampling and evaluation [44].`
   - Trong References, [21] và [22] ghi tên tạp chí đầy đủ `Computers, Materials & Continua` trong khi các bài báo khác dùng dạng viết tắt (`Proc ACM Manag Data`, `J Intell Inf Syst`, `Trans Mach Learn Res`).

---

## Danh sách hành động ưu tiên cho vòng chỉnh sửa

### Bắt buộc (Must-fix)
- [ ] Điền đầy đủ thông tin tác giả, funding, contributions, conflicts of interest và cung cấp đường dẫn thực (hoặc link ẩn danh cho review) ở `Availability of Data and Materials`.
- [ ] Bổ sung đầy đủ các siêu tham số còn thiếu vào Section 5.5 (LoRA $\alpha$, dropout, target modules, batch size, gradient accumulation, `pairs per update`, weight decay, LR schedule, precision, max sequence length, danh sách 3 seeds, timeout tính bằng giây, quy tắc trích xuất SQL).
- [ ] Làm rõ tiêu chí chia 4 tầng độ khó cho BIRD train so với Spider train (sửa chỗ viết chung "hard or extra-hard" ở dòng 284).
- [ ] Đồng nhất số liệu 3 seeds (+5.02) và seed 0 (+6.19) giữa Abstract/Intro và Table 2; báo cáo thêm $p$-value (hoặc khoảng $p$-value + số lượng kiểm định $m$ của Holm) và thêm cột lỗi thực thi vào Table 5 (hoặc đưa con số 228/126 vào bảng).

### Nên làm (Should-fix)
- [ ] Bổ sung hàng `Preference rounds at one site` cho BIRD dev trong Table 5, và giải thích rõ lý do Centralized SFT dùng 3 epochs (hoặc kiểm chứng thêm 4 epochs).
- [ ] Giải thích kết quả Spider-DK của biến thể `no warm-up rounds` trong Table 4 (+3.55 EX so với bản đầy đủ).
- [ ] Làm rõ sắc thái so sánh với Fed-SE (dòng 390, lưu ý điều kiện lọc câu thuộc $\mathcal{Q}_k^t$) và việc dùng siêu tham số CodeLutra cho FedDPO.
- [ ] Báo cáo thêm thống kê số câu đủ điều kiện $|\mathcal{Q}_k^t|$ / số cặp $|\mathcal{P}_k^t|$ qua các vòng (và nếu có thể, kiểm tra nhanh vòng 5 trên BIRD/Spider để làm rõ xu hướng hội tụ).

### Chỉnh sửa nhỏ (Minor polish)
- [ ] Chỉnh vị trí float của Table 1 không cắt giữa câu ở Section 3.1.
- [ ] Cập nhật chú thích Fig. 3 cho điểm Round 5 của FedAvg SFT trên Spider test.
- [ ] Đồng nhất in đậm, ký hiệu `–` ở các ô trống trong Table 2-6, thêm nhãn `(a)/(b)` ở Table 3, bỏ dấu phẩy thừa ở dòng 336 và thống nhất định dạng tên tạp chí ở References [21, 22].
