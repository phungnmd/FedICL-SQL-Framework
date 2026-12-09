# Giọng văn và mạch lập luận của FedExec-SQL

Đọc lại ngày 2026-12-09 trên [main.pdf](../manuscript/build/main.pdf),
bản build lúc 19:13:52 (GMT+7), commit `1948fd1`, SHA-256 bắt đầu bằng
`dd51d35973f9`. Đọc đủ 21 trang, từ nhan đề và Abstract đến References,
gồm toàn bộ §1 đến §8, caption, hình, bảng, Algorithm 1 và phần cuối bài.
Phạm vi đánh giá là bài chính. Các nhận xét về nguồn CMC dựa trên những
đoạn tương ứng trong full text của nhà xuất bản.

## Đánh giá chung

Bản này đã có mạch nghiên cứu rõ. Introduction dùng lỗi thực thi của
FedAvg SFT và mức tăng nhỏ của centralized SFT để đặt câu hỏi về nguồn
supervision. Method cho thấy client lấy tín hiệu đó bằng cách nào. Results
kiểm tra mức tăng, phạm vi của nó, vai trò từng thành phần và chi phí.
Conclusion quay lại đúng đối chứng đã dùng để đặt vấn đề, SFT trên gold
SQL gộp. Có thể giữ cấu trúc tám mục.

Giọng bài trực tiếp và cụ thể. Đoạn hay nhất thường mở bằng một quan sát
có hệ quả, như mức tăng nhỏ khi gộp gold SQL (tr. 14) hoặc hai vai trò của
gold SQL ở hai giai đoạn (tr. 17). Cảm giác “đặc tả” tập trung ở giữa
Abstract, đoạn đề xuất, một số đoạn Related Work và câu mở các bước
Method. Các câu ở đó thường rõ khi đọc riêng, nhưng người đọc phải tự
xác định chi tiết nào là lý do, chi tiết nào là thiết kế và chi tiết nào
là thiết lập thực nghiệm.

So với bản làm căn cứ cho note đầu, §6.1 đã nêu **+5.02 EX points** trung
bình ba training seeds trên BIRD dev. Phân tích agreement, đổi trọng số
aggregation, client 4 và breakdown theo loại lỗi đã rời bài chính.
Phần Discussion về agreement cũng đã bỏ. Những đề xuất sửa các đoạn đó
hết áp dụng. Chỗ mới cần chỉnh là lời hứa trong RQ1, vị trí câu còn lại
về client ở §6.2 và phần giải thích mở đầu Discussion.

## Đọc theo từng phần

### Nhan đề và Abstract, tr. 1

Nhan đề gọi đúng bài toán, bối cảnh federated và nguồn supervision.
Abstract có kết quả đủ cụ thể và câu cuối làm rõ vì sao phép so sánh
với centralized SFT đáng quan tâm.

Chỗ hụt mạch là từ câu về gold SQL sang “Each client can judge the
model’s own queries”. Câu sau cần được đọc như lời giải cho khoảng
trống ở câu trước. Đoạn kế tiếp đi qua warm-up, sampling, labeling,
pairing, loss và upload theo thứ tự thao tác. Nên gộp sampling, labeling
và pairing quanh một ý là client biến kết quả thực thi thành preference
supervision. Nêu vai trò global model của round khi nói về renewal.
Câu “This baseline uses a fixed set of pairs” đang chen giữa hai phát
hiện. Gắn thuộc tính đó với FedDPO ở lần nhắc đầu, với phạm vi là baseline
được dùng trong bài.

Giữ điều kiện bốn rounds, **+5.02** là trung bình ba training seeds trên
BIRD dev, **+3.49** là mức tăng trên Spider test, và “execution errors”
chỉ các lỗi thực thi. Abstract hiện khoảng 249 từ. Mốc hướng dẫn của CMC
cho research article là 200 đến 400 từ. [Hướng dẫn tác giả CMC](https://www.techscience.com/cmc/info/auth_instru)

### 1. Introduction, tr. 1 đến 3

- **Đoạn mở và động cơ.** Chuỗi tổ chức cần hỏi dữ liệu bằng ngôn ngữ tự
  nhiên, muốn triển khai tại chỗ và có ít câu hỏi đã gán nhãn đi tới
  federated training tự nhiên. Đoạn sau dùng 268 trên 1.534 lỗi thực thi
  và mức tăng dưới một điểm khi gộp gold SQL để giải thích tại sao bài
  tìm một tín hiệu khác. Giữ mạch này.
- **Khoảng trống và ví dụ.** Đoạn prior work tách được dùng execution lúc
  inference, dùng lúc training tập trung và nguồn supervision trong
  federated training. Fig. 1 cho thấy một truy vấn chạy được vẫn có thể
  trả sai kết quả. Câu “only by executing it” nên gắn với cách gán nhãn
  của bài. Ví dụ đang minh họa phép kiểm tra theo gold result trên
  database cụ thể.
- **Đoạn “We propose FedExec-SQL”.** Đặt hai quyết định chính cạnh nhau
  sớm hơn, tạo pairs tại client từ kết quả thực thi và dùng global model
  được broadcast làm nguồn samples cũng như reference chung. Warm-up
  có chỗ ngay khi giải thích vì sao lúc đầu nhiều câu hỏi thiếu sample
  đúng. Chi tiết DPO, NLL và upload có thể gói vào phần cuối đoạn, nơi
  chúng trả lời client học từ pairs thế nào và gửi gì về server. Ba
  thiết kế đã có lý do trong bản hiện tại. Thứ tự và nhịp câu cần làm
  quan hệ ấy rõ hơn. Danh sách đóng góp ngay sau đoạn này đã làm nhiệm
  vụ đánh dấu từng đóng góp.
- **Đóng góp và roadmap.** Hai bullet đầu làm rõ đóng góp về nguồn
  supervision và cách tổ chức preference rounds. Bullet “Accuracy and
  cost” dồn cả gain theo seeds, hai baseline, ba chiều mở rộng, lỗi và
  chi phí vào một đoạn. Có thể rút phần đã được Results trình bày ngay
  sau đó, giữ đối chứng chính và trade-off về chi phí. Roadmap cuối
  Introduction lặp thông tin có sẵn ở tiêu đề mục.

### 2. Related Work, tr. 4 đến 6

- **§2.1, §2.2.** Hai đoạn ngắn làm được việc, đặc biệt câu chuyển từ
  execution để chọn query sang execution để huấn luyện generator. Đây
  là mẫu tốt cho phần còn lại.
- **§2.3.** FedAvg, Dirichlet, FedProx, FedCO, OpenFedLLM và LESFT xuất hiện
  liên tiếp. Có thể dẫn theo câu hỏi mỗi nhóm thay đổi gì, từ local
  updates và heterogeneity đến cách fine-tune LLM bằng adapters. Đoạn
  Zhang et al. nên tiếp tục chốt vào gold SQL và việc bài đó chưa khai
  thác database để tạo training labels.
- **§2.4.** Đoạn iterative DPO và đoạn execution labeling tập trung có
  đường dây rõ. Đoạn mở “Federated value alignment” chuyển từ
  preference datasets có sẵn sang correctness rewards và training trên
  successful trajectories ngay trong cùng một khối. Tách tại chỗ đổi
  nguồn supervision để người đọc theo được quan hệ với FedDPO, FedAgent
  và Fed-SE. Giữ vai trò CodeLutra trong mô tả local training.
- **§2.5 và Table 1.** Đây là điểm chốt rõ nhất về novelty. Table 1 cho
  người đọc nhìn cùng lúc task, nguồn labels, cách tạo pairs và
  reference. Câu trong lời nên tiếp tục nhấn vào hai quyết định
  federated mà bảng giúp phân biệt.

### 3. Preliminaries, tr. 5 đến 7

§3.1 làm đúng việc khi giải thích một phép so khớp kết quả phục vụ hai
mục đích, chấm model trên database mới và gán nhãn sample khi train tại
client. Câu “Decoding and EX are discrete” chuyển tự nhiên từ mục tiêu
đánh giá sang loss khả vi. §3.2 cho biết server gửi gì, client làm gì và
server average thế nào trước công thức. §3.3 giải nghĩa DPO bằng so sánh
likelihood với reference rồi mới đưa Eq. (5). Giữ độ cô đọng của mục này.
Table 1 chen ngang lúc §3.1 đang giới thiệu ký hiệu ở tr. 5 đến 6. Đây là
vấn đề vị trí float, tách khỏi lượt sửa câu.

### 4. Method, tr. 7 đến 11

- **§4.1, §4.2.** Câu mở Method xác lập ngay phần trao đổi FedAvg và phần
  thay đổi nguồn supervision. Overview phân biệt được pairs cố định
  trong một round và renewal giữa các rounds. §4.2 có lý do rồi minh họa
  bằng số câu hỏi thiếu sample đúng. Mệnh đề “Among questions with at
  least one sample judged correct or incorrect” nên nói thẳng đây là
  các câu hỏi có ít nhất một sample gán được nhãn. Người đọc hiện phải
  giải mã mẫu số trước khi hiểu 4.035 và 2.698.
- **§4.3 đến §4.5.** “In Sample”, “In Execute” và “In Pair” bám theo nhãn
  Fig. 2, nên khi đọc liền giống lời dẫn quy trình. Đưa mục đích đã có
  lên trước thao tác. Sampling lấy lỗi của global model ở đầu round,
  execution đối chiếu kết quả với gold result, pairing đưa hai outputs
  khác nhãn của cùng câu hỏi vào DPO. Giữ phân biệt sample bị cắt không
  được gán nhãn, query chạy sai kết quả và query không chạy được. Phần
  cuối §4.5 giải thích giá trị của renewal bằng việc câu hỏi trước đó
  thiếu pair có thể tham gia ở round sau. Đây là câu có ích.
- **§4.6, §4.7 và Algorithm 1.** Đoạn giải thích vì sao preference loss
  có thể giảm khi likelihood của sample đúng giảm làm lý do có thêm NLL
  trở nên rõ. Giữ đoạn này và phân biệt SQL đã trích để gán nhãn với
  toàn bộ model output dùng tính loss. §4.7 nói rõ client gửi adapter
  và count, cùng cách server đổi đơn vị weighting từ câu hỏi sang
  pairs. Giữ cụm “per updating client” khi nói kích thước upload.

### 5. Experimental Setup, tr. 11 đến 13

- **§5.1.** RQ1 còn hỏi “Which kinds of errors change relative to
  FedAvg SFT?”. §6.1 của bản hiện tại chỉ báo tổng execution errors,
  vì vậy câu hỏi nên nói về mức thay đổi của nhóm lỗi này. RQ2 hiện hỏi
  đúng ba trục của phần kết quả, partitions, base models và Spider
  evaluation sets. RQ3 và RQ4 khớp nội dung được trả lời.
- **§5.2.** Hai câu đầu giải thích đúng vai trò khác nhau của BIRD và
  Spider. Đoạn chia client khá dày, nhưng trình tự dễ theo, từ đơn vị
  chia là database sang difficulty tiers và Dirichlet. Những thiết
  lập IID và non-IID có vai trò trực tiếp ở Table 3.
- **§5.3.** “No training evaluates the pretrained model” biến tên hàng
  thành chủ ngữ làm phép đánh giá. Nên diễn đạt theo vai trò của hàng
  pretrained model. Đoạn FedDPO làm tốt phần chỉ ra xuất phát điểm
  chung và cách dùng pairs của preference round đầu. Giữ câu chốt
  về khác biệt với FedExec-SQL ở đúng round đó.
- **§5.4, §5.5.** Câu về truy vấn trùng gold result trên một database
  dù trả lời sai dẫn sang TS rất tự nhiên. Giữ làm cầu nối với §6.3 và
  Discussion. §5.5 có giọng của mục tái lập, phù hợp chức năng. Có thể
  tách đoạn cuối ở chỗ chuyển từ decoding và training seeds sang
  phần cứng và phần mềm để người đọc dễ tìm thông số. Chỗ trỏ tới
  repository cần đọc liền với Availability ở cuối bài.

### 6. Results, tr. 13 đến 17

- **§6.1.** Bản trước nêu range nhưng thiếu trung bình ở đây. Bản mới đã
  nối được Table 2 với số **+5.02** dùng trong Abstract và Conclusion.
  Đoạn đầu lần lượt chứa seed 0, ba seeds, FedProx, FedDPO, đường học
  và kiểm định, nên thông điệp chính dễ chìm. Gom theo đối chứng,
  để câu mở mang phát hiện và đặt “seed 0” sát số **+6.19**. Giữ phân
  biệt seed của Table 2 với trung bình. Các đoạn về pooled gold SQL
  và preference round đầu đã có câu mở tốt. Cặp câu cuối về lỗi
  thực thi ngắn và đủ với RQ1 sau khi thu hẹp phạm vi câu hỏi.
- **§6.2.** Mạch chính dễ thấy khi đi lần lượt qua BIRD partitions,
  Spider base models và Spider evaluation sets. Câu “In the second
  preference round, every client ...” đang đặt giữa hai nửa Table 3.
  Nó chuyển từ EX trên tập đánh giá sang tỷ lệ nhãn trên samples lúc
  train, rồi quay lại EX ngay câu sau. Nếu giữ quan sát theo client,
  đặt sau ba kết quả chính và nói rõ đối tượng đo. Như vậy câu này
  hỗ trợ cách hiểu về supervision mà vẫn đọc được ba phép so sánh
  của RQ2 liền mạch.
- **§6.3.** Giữ điều kiện cùng warm-up adapter và cùng preference-round
  training settings, vì chỉ chúng mới xác định phép so sánh với
  continued SFT. Đoạn warm-up có phát hiện đáng kể là BIRD được lợi về
  EX, còn ba tập Spider có official suite được lợi về TS trong khi EX
  có thể tương đương hoặc cao hơn khi bỏ warm-up. Giữ rõ phạm vi ba
  tập khi giải thích chuyện đổi rows. Đoạn DPO so với học từ các
  sample đúng trả lời được vai trò của rejected outputs.
- **§6.3, đoạn “Renewing the pairs and reference”.** Đây vẫn là đoạn
  cần viết lại nhất trong Results. Table 5 cho thấy hai thành phần
  cộng mức tăng trên BIRD dev trong các cấu hình đã đo. Renewal thêm
  **2.61 điểm** dù có hay không có NLL, và NLL thêm **0.65 điểm** dù
  pairs và reference được giữ cố định hay làm mới. Trên Spider test,
  NLL với pairs và reference cố định thu hẹp **4.71 trong 4.89 điểm**
  cách FedDPO. Renewal khi bỏ NLL thu hẹp **3.54 điểm**, còn khi đã có
  NLL thì mức tăng thêm là **0.18 điểm**. Đưa khác biệt giữa hai
  benchmark lên đầu đoạn và dùng bảng cho các số lặp. Câu về one-site
  training ở cuối mục là đối chứng riêng, chỉ trên Spider test.
  [Claims B1, B10 và B7](../manuscript/CLAIMS.md#3-claims)
- **§6.4.** Hai phát hiện rõ là upload mỗi client cập nhật giữ nguyên
  và phần compute tăng nằm tại client. Giữ tách GPU time và CPU
  labeling time. Chi tiết 18.5 triệu tham số và dung lượng full model
  chen giữa hai phát hiện, trong khi đối chứng thực sự là FedAvg SFT
  gửi adapter cùng kích thước. Đoạn cuối có ích vì quay lại câu hỏi
  liệu cho baseline thêm training có xóa khoảng cách hay không.
  Giữ phạm vi Spider của phép so sánh round 5.

### 7. Discussion, tr. 17

Đoạn mở sau lượt cắt hiện chủ yếu nhắc lại kết quả. “The preference
term reduces execution errors ... removing it leaves more errors”
diễn đạt một quan sát hai lần. Có thể nối kết quả ablation với §4.6 ở
mức diễn giải mà dữ liệu cho phép, học từ cả rejected outputs hữu
ích hơn học từ correct samples alone trong phép so sánh này. Sau đó
chuyển sang điểm mạnh của mục, đoạn “Gold SQL serves a different
purpose at each stage”.

Đoạn đó phân biệt gold SQL làm target ở warm-up và gold result để
gán nhãn trong preference rounds. Nên gắn TS với điều đã quan sát là
nhiều dự đoán khớp gold result hơn khi thay rows trên các test-suite
variants. Cụm “learn query structures that generalize” là cách giải
thích kết quả TS, trong khi bài đo kết quả thực thi. Đoạn so với Zhai
et al. nối đúng từ làm ở một site sang client-side supervision.
Khi nói pooled data, giữ rõ centralized SFT là đối chứng khác với
chạy cùng preference training tại một site. Đoạn phạm vi đã nêu
đúng yêu cầu về gold SQL, database thực thi được, SQLite, English và
full participation. Hướng future work về test-suite labeling ở
Conclusion nối trực tiếp nhất với giới hạn một database mỗi label.

### 8. Conclusion và phần cuối bài, tr. 17 đến 21

Conclusion kết tốt bằng việc đối chiếu local execution supervision
với tập trung gold SQL. Đoạn đầu lặp phần lớn Abstract, từ hai mức
tăng EX đến lỗi và upload. Có thể gọn lại quanh phát hiện và trade-off
để dành trọng lượng cho ý nghĩa ở đoạn cuối. Mệnh đề future work về
đối chiếu qua nhiều phiên bản database đi ra từ chính giới hạn đã nói
ở Discussion.

Acknowledgment có giọng trực tiếp và nêu cụ thể vai trò công cụ.
Thông tin tác giả và bốn statement vẫn có placeholder. Chỗ cần khớp
khi hoàn thiện là §5.5 đã nói repository được dẫn trong Availability,
trong khi statement này còn trống. References có 44 mục, với mục cuối
chiếm ba dòng trên tr. 21. Đây là vấn đề dàn trang sau khi chốt chữ.

### Hình, bảng và lời dẫn

Fig. 1 làm rõ sự khác nhau giữa query chạy sai kết quả và query lỗi
thực thi. Fig. 2 và Algorithm 1 cho người đọc hai chỗ xem tổng thể lịch
training. Caption Fig. 1 hiện gánh cả ví dụ, phân bố 10 samples và
giải nghĩa chữ viết tắt, trong khi Fig. 3 chỉ giải thích đúng các dấu
người đọc cần để đọc đường học. Các caption Tables 2 đến 6 thường
cho đủ dataset, phạm vi so sánh và ý nghĩa các cột. Ưu tiên giữ điều
kiện có tác dụng khi đọc bảng, đặc biệt bốn rounds so với ba epochs
ở Table 2 và chung round-2 adapter ở Table 5.

## Đối chiếu với CMC

- **LESFT**, Abstract và §2.1 đến §2.2. Abstract gắn hạn chế của SFT
  trong few-shot với cơ chế supervision rồi mới đi vào kết quả.
  Related Work xếp công trình theo điểm nghẽn mỗi nhóm giải quyết.
  Cách dẫn này phù hợp với Abstract và §2.3 của FedExec-SQL.
  [LESFT](https://www.techscience.com/cmc/v87n1/66082/html)
- **FedCO**, Introduction và §3.1.1, cùng **FedCCM**, §4.1 và §5.3.
  Hai bài nêu lý do trước hoặc ngay cạnh lựa chọn thiết kế. Khi
  điều kiện như alpha quyết định cách hiểu kết quả, họ nhắc lại trong
  lời. FedExec-SQL có thể áp dụng cách đặt lý do sát quyết định và
  giữ các điều kiện có vai trò tương tự, như seed và shared adapter.
  [FedCO](https://www.techscience.com/cmc/v89n1/68400/html),
  [FedCCM](https://www.techscience.com/cmc/v86n3/65485/html)
- **Borovčak và cộng sự**, Abstract và Discussion, cùng **FedCGVR**,
  §6.2 đến §6.3. Bài SQL agent nói thẳng lợi ích của multi-agent phụ
  thuộc model và latency tăng. FedCGVR dùng Results để giải thích
  metric nào được lợi trong điều kiện nào. Đây là cách đọc phù hợp
  cho hai hiệu ứng khác nhau trên BIRD và Spider ở Table 5.
  [SQL agents](https://www.techscience.com/cmc/v88n2/67604/html),
  [FedCGVR](https://www.techscience.com/cmc/v90n1/70114/html)

## Thứ tự sửa đề xuất

1. Viết lại đoạn đề xuất trong Introduction và phần cơ chế ở Abstract.
   Hai đoạn cần cho thấy ngay client tạo supervision thế nào, vì sao
   dùng warm-up và broadcast model đảm nhiệm hai vai trò gì.
2. Sửa lời hứa RQ1 theo Table 2, đặt câu về client trong §6.2 đúng
   mạch và dẫn cách đọc Table 5 trước dãy số ablation. Làm rõ số BIRD
   một seed và trung bình ba seeds bằng vị trí của điều kiện ngay
   cạnh con số.
3. Chỉnh §2.3 đến §2.4, đưa mục đích lên đầu các bước §4.3 đến §4.5
   và cắt câu lặp ở đầu Discussion. Dùng đoạn tốt sẵn có của §5.4
   và §7 làm mẫu cho cách chuyển từ quan sát sang ý nghĩa.

Chưa có bản viết lại để đo ảnh hưởng tới số trang. Các nhận xét trên
là đánh giá của bản PDF, chưa chuyển thành yêu cầu cho writer.
