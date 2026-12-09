# Giọng văn của bản thảo so với bài CMC

Ngày 2026-12-09. Note để xử lý sau; chưa mục nào được chuyển cho writer.

## Đã đọc gì

- Bản thảo tại commit `1753b0b` (22 trang): abstract, Section 1 đến 4,
  6 đến 8 đọc hết; Section 5 đọc nửa đầu; không đọc supplement. Lúc viết
  note, working tree đang có thay đổi chưa commit (bỏ cross-reference,
  rút caption); các đoạn nêu dưới đây không nằm trong thay đổi đó.
- Bốn bài CMC: FedCO (89(1)), LESFT (87(1)), FedCCM (86(3)), bài LLM
  agent cho SQL (88(2)). Mỗi bài đọc abstract, intro, câu mở các mục,
  một mục kết quả, discussion, conclusion.

## Tóm tắt

Bài ta sạch và chính xác hơn cả bốn bài, không có rủi ro về ngôn ngữ.
Vấn đề nằm ở chiều ngược lại: bài ta đọc như bản đặc tả. Câu ngắn, mỗi
câu một dữ kiện, ít từ nối, lý do của một bước thường không được nói,
và điều kiện đo đứng trước phát hiện. Các bài CMC viết lỏng hơn nhưng
dắt người đọc: nêu vấn đề trước khi nêu cách làm, gắn mục đích vào từng
thành phần, và chốt ý nghĩa sau mỗi kết quả.

Nặng nhất là hai chỗ người đọc gặp đầu tiên: đoạn đề xuất trong
Introduction và abstract.

## Các vấn đề, theo thứ tự ưu tiên

Cột "Độ dài" là ước lượng, chưa build thử.

### 1. Đoạn đề xuất trong Introduction

- Chỗ: `01_intro.tex`, đoạn `%% P 1.4` thứ hai ("We propose ...").
- Hiện trạng: 10 câu. Ba khó khăn (client không có sẵn pair; đầu
  training nhiều câu hỏi không có sample đúng; pair và reference cố
  định thì bám vào model cũ) và ba lựa chọn thiết kế (tạo pair tại
  client; warm-up; làm lại pair và reference mỗi round) nằm xen nhau.
  Không có gì báo câu nào là khó khăn, câu nào là lời đáp. Ví dụ:
  "Clients start without preference pairs. Because their databases and
  execution results stay on site, we compute the labels and build the
  pairs at each client. Early in training, the model generates no
  correct sample for many questions, leaving them without pairs."
- Bài CMC: FedCO đánh số từng thành phần và kèm mục đích ("(i) First,
  we employ ... This allows ... (ii) Second, to further mitigate
  feature drift, we introduce ...").
- Hướng sửa: viết lại thành ba cặp khó khăn và lựa chọn thiết kế, có
  đánh dấu; nội dung giữ nguyên.
- Độ dài: bằng, hoặc thêm 1 đến 2 dòng.

### 2. Abstract

- Chỗ: `00_abstract.tex`.
- Hiện trạng:
  - Câu 2 và 3 nêu cái SFT không dùng và cái client làm được như hai dữ
    kiện đặt cạnh nhau; không có từ đánh dấu đây là khoảng trống.
  - Năm câu liền tả thủ tục (draws, labels, pairs, DPO, uploads).
  - Định nghĩa FedDPO ("This baseline uses a fixed set of pairs ...")
    đứng sau kết quả của nó, thành một câu lửng giữa hai câu kết quả.
- Bài CMC: bối cảnh, rồi "Although ..." hoặc "To address this, we
  propose", cơ chế gói trong 2 đến 3 câu kèm lợi ích, số chính, câu ý
  nghĩa.
- Giữ: câu cuối (so với gộp gold SQL để train tập trung) là câu kết
  mạnh.
- Hướng sửa: thêm bước chuyển ở câu 2 và 3; gộp phần thủ tục; đưa định
  nghĩa FedDPO vào chỗ nó được nhắc lần đầu.
- Độ dài: ngắn hơn.

### 3. Điều kiện đo lặp lại và đứng đầu câu

- Chỗ: `06_results.tex` đoạn 6.1.1, 6.3.1, 6.3.2; `07_discussion.tex`
  đoạn 7.1; `08_conclusion.tex` đoạn 8.1.
- Hiện trạng: "At equal rounds and with training seed ...", "From the
  round-2 adapter and using the same preference-round settings ...",
  "at equal total rounds". Trong phần chữ của Section 6 các cụm "at
  equal rounds" và "after T rounds" xuất hiện 5 lần, dù câu mở Section
  6 đã nêu quy ước T. Phát hiện bị đẩy ra sau điều kiện.
- Bài CMC: nêu điều kiện một lần ở setup hoặc caption.
- Hướng sửa: câu mở Section 6 nêu các điều kiện chung một lần và nói
  bốn mục con trả lời gì; trong đoạn chỉ giữ điều kiện khác với mặc
  định.
- Độ dài: ngắn hơn.

### 4. Đoạn kết quả dừng ở con số

- Chỗ: `06_results.tex`, ba đoạn mang id `%% P 6.2.2`.
  - Đoạn agreement giữa các client update: người đọc không được biết vì
    sao đo đại lượng này; ý nghĩa của nó chỉ xuất hiện ở đoạn 7.1.
  - Đoạn đổi trọng số aggregation: một câu, chỉ có số; không nói kết
    quả này cho thấy gì.
  - Đoạn về client: kết thúc bằng chi tiết về client 4 của Spider.
- Chỗ: đoạn `%% P 6.3.4` (tách đóng góp của renewal và NLL term): 8 số
  trong 4 câu, câu về Spider có ba mệnh đề số nối nhau.
- Bài CMC: mỗi đoạn kết quả kết bằng một câu ý nghĩa (thường nói quá;
  không lấy phần nói quá).
- Hướng sửa: mỗi đoạn trên thêm một mệnh đề nói kết quả cho thấy gì;
  đoạn 6.3.4 chỉ giữ các số mà bảng ablation chưa cho thấy.
- Độ dài: thêm 3 đến 4 mệnh đề; bù được bằng phần cắt ở 6.3.4.
- Các đoạn khác của Section 6 đã mở bằng phát hiện ("Pooling gold SQL
  yields a smaller gain than training with local execution labels") và
  không cần sửa theo mục này.

### 5. Mục con của Method vào thẳng thủ tục

- Chỗ: `04_method.tex`, đoạn 4.3.1 (sampling), 4.4.1 (labeling), 4.5.1
  (pairs).
- Hiện trạng: mở bằng "In *Sample* (Fig. 2), client k samples N
  outputs ..."; lý do của bước nằm cuối đoạn hoặc không có. Mục 4.2
  (warm-up) và đoạn 4.6.2 (hai loss term làm gì) có lý do và đọc dễ
  hơn.
- Bài CMC: mỗi mục con mở bằng vấn đề mà thành phần giải quyết, rồi mới
  tới công thức (FedCO 2.2, FedCCM 4.1).
- Hướng sửa: mỗi mục thêm một mệnh đề "vì sao" trước "làm thế nào".
- Độ dài: thêm 3 mệnh đề.

### 6. Related work có hai đoạn điểm danh

- Chỗ: `02_related.tex`, đoạn 2.3.1 và 2.4.3.
- Hiện trạng: 2.3.1 nêu FedAvg, non-IID, FedProx, FedCO, OpenFedLLM,
  LESFT, mỗi bài một câu, không có mạch; câu về FedCO và LESFT không
  nối vào câu nào. 2.4.3 dồn 9 bài vào một đoạn.
- Bài CMC: mỗi mục con có câu dẫn và câu cuối nối về bài mình (LESFT
  2.1).
- Giữ: các câu chốt khoảng trống cuối mỗi mục con và bảng positioning.
- Hướng sửa: cho 2.3.1 một mạch (FL cơ bản, non-IID và cách chia
  Dirichlet, federated fine-tuning với LoRA), đặt FedCO và LESFT vào
  đúng chỗ chúng có việc; tách 2.4.3 theo nguồn supervision.
- Độ dài: bằng hoặc ngắn hơn.

### 7. Việc nhỏ

- `07_discussion.tex`, câu cuối đoạn 7.1 ("The first-round agreement
  between clients' updates suggests that corrections of this kind,
  learned from ...") mang ba mệnh đề phụ; nên tách.

## Chỗ đang tốt, giữ nguyên

- Đoạn 1.1: chuỗi lý lẽ từ nhu cầu tới federated Text-to-SQL.
- Đoạn 1.2: động cơ bằng số của chính baseline, không bằng khẳng định.
- Câu nêu khoảng trống cuối đoạn 1.3.
- Câu mở đoạn của Results mang phát hiện.
- Discussion giải thích cơ chế và nối lại giả thuyết; câu kết của
  Conclusion.
- Câu mở mỗi section dài một câu, không theo khuôn "In this section,
  we ...".

## Không lấy từ các bài CMC

- Tính từ quảng cáo: "novel", "significantly", "remarkable", "firmly
  demonstrates", "extensive experiments".
- Câu mở mục "In this section, we will ..." và đoạn roadmap dài.
- Đoạn văn 500 từ; kết luận vượt quá dữ liệu ("This outcome validates
  the generalizability of our approach").

## Ảnh hưởng tới số trang

- Làm cả bảy mục: dài thêm khoảng 0,2 đến 0,5 trang.
- Gói không tăng trang: mục 1, 2, 3, 6 và phần cắt đoạn 6.3.4 của mục
  4. Gói này sửa được hai chỗ nặng nhất.
- Mục 5 và phần thêm ý nghĩa của mục 4 là phần tốn chỗ.

## So với bản đánh giá ngày 2026-12-08

`paper/manuscript/cold_reviews/2026-12-08_voice_proposal.md` (54 đề
xuất, tại commit `ea46500`) có cùng chẩn đoán gốc. Hai chỗ nó nêu thì
bản hiện tại đã có: thế kẹt ở đoạn 1.1 và câu chẩn đoán ở đoạn 1.2.
Note này không đối chiếu từng đề xuất trong 54 đề xuất đó.
