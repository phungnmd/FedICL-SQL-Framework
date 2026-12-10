# Voice proposal cho lượt viết lại FedExec-SQL

> **Bản ghi của một phiên bản cũ.** File này mô tả bản PDF 20 trang lúc 19:54 ngày 2026-12-09 (sau commit `8fa78dc` và `3c9828b`, tag `v3`), cùng đề xuất ngày 2026-12-08 ở cuối file. Lượt viết lại văn mà file đề xuất đã làm xong (commit `ccb2cc3`, `6b6996a`, `cc1b108`, `20accef`). Đây là bản ghi, không cập nhật theo bài: các nhận định về bài trong file (số trang, section, bảng, Supplementary, câu trích) có thể không còn đúng. Trạng thái hiện tại của bài: `paper/manuscript/OUTLINE.md`, mục 1.

Cập nhật ngày 2026-12-09. Căn cứ là [bản PDF 20 trang lúc 19:54:15](../build/main.pdf),
SHA-256 bắt đầu bằng 23ad61caf0aa, sau các commit 8fa78dc và 3c9828b.
Đọc lại Abstract và §1 đến §8, đối chiếu hình, bảng, claims và các đoạn
tương ứng trong bài CMC. Phần cập nhật này dùng cho lượt viết tiếp theo.
Đề xuất ngày 08/12 được lưu ở cuối file để tra lại.

## Đánh giá lại

Giọng bài phù hợp với nghiên cứu ứng dụng ML ở những đoạn có câu hỏi rõ
và đặt chi tiết sau phát hiện. Đoạn dùng 268 lỗi để đặt vấn đề, đoạn về
pooled gold SQL trong §6.1 và đoạn giải thích hai vai trò của gold SQL
trong §7 là ba mẫu ngay trong bài. Cảm giác đọc như báo cáo kỹ thuật có
thật ở Abstract, đoạn đề xuất, §2.3 và một phần Results. Ở đó, nhiều câu
đúng khi đứng riêng nhưng người đọc phải tự nối hạn chế với quyết định
thiết kế, hoặc tự đọc dãy số để rút ra phát hiện.

Humanizer giúp nhận ra danh sách tác giả thay cho tổng hợp, chủ ngữ thiếu
tự nhiên, lời dẫn lặp và nhịp câu gãy ở chỗ có quan hệ lập luận. Câu ngắn,
chủ ngữ cụ thể và động từ thông dụng đều có chỗ trong văn học thuật.
Thước đo ở đây là người đọc hiểu được quan hệ giữa các ý ngay lần đầu
và câu chữ giữ đúng phạm vi của bằng chứng.

### Đối chiếu năm nhận xét của agent

| Nhận xét | Đánh giá trên bản 19:54 |
|---|---|
| Nhịp câu rời | **Có, rõ ở Abstract và đoạn đề xuất.** “This baseline uses a fixed set of pairs” chặn mạch giữa các kết quả và để người đọc tự xác định đây là cấu hình FedDPO trong bài. Gắn phần định danh vào lần nêu phép so sánh. Ở đoạn mở Introduction, chỗ đáng nối là nhu cầu annotation, nguồn annotation phân tán và lý do dùng FL. Bối cảnh hospital hoặc bank và câu nói model updates được trao đổi đã giúp đoạn mở dễ đọc. |
| Related Work điểm danh | **Có, ở §2.3 và phần liên quan tới federated preferences ở §2.4.** Gom theo điều các bài giải quyết và nguồn supervision. FedAvg là mốc aggregation, Dirichlet là cách tổ chức partition, FedProx và FedCO có cơ chế riêng cho heterogeneity. Gộp cả bốn làm các cách *xử lý* Dirichlet sẽ làm sai vai trò của FedAvg. Ở nhóm thứ hai, mô tả adapter exchange trong OpenFedLLM và split fine-tuning trong LESFT theo đúng thiết kế của từng bài. |
| Từ quá đời thường | **Đúng cục bộ.** “pulls ahead of” có thể chuyển về mô tả mức EX tính từ cùng warm-up adapter. “better starting point” cần nói rõ warm-up giúp có sample đúng để pairing. “starts again” cần chỉ ra vòng mới thay gì và vì sao một câu hỏi có thể bắt đầu sinh pair. Các cụm “ask questions about its records” và “A next step is to” phù hợp với chức năng của đoạn. “leverages”, “establishes a clear margin” và “a promising direction” thêm sắc thái mà chưa thêm thông tin. |
| Preamble, Positioning và phần cuối mỏng | **Đúng ở chỗ Discussion lặp kết quả.** Câu mở §4 xác lập thay đổi về supervision. Câu §6 đặt quy ước về rounds, §5.2 nói vai trò của hai benchmark, §2.5 và Table 1 đã chốt nguồn nhãn và reference. Các đoạn dẫn ngắn này đang làm đúng việc. Discussion có thể dành câu mở để giải thích hệ quả của việc dùng gold SQL theo hai cách. Conclusion có câu kết rõ về local execution supervision và pooled gold SQL. |
| Results kể số và thiếu giải thích | **Đúng ở cách dẫn số, hai ví dụ về nguyên nhân cần giữ phạm vi.** +5.40 và +2.10 đến từ hai base models khác nhau trên Spider test. Chúng cho thấy mức tăng hiện diện ở cả hai cấu hình đã thử. 1.04 và 0.25 là **sample standard deviations** của EX trên ba training seeds BIRD dev. Bằng chứng ở đây là mức phân tán quan sát được, chưa xác định nguyên nhân. Phần có thể diễn giải rõ hơn bằng các đối chứng đang có là warm-up, renewal và NLL trong Tables 4 và 5. |

### Hai ví dụ viết lại cần hiệu chỉnh về kỹ thuật

- **Abstract.** Dùng quan hệ giữa giới hạn của FedAvg SFT và khả năng
  gán nhãn ở client để tổ chức đoạn. Cụm “execution equivalence with the
  gold SQL” trong bản mẫu có thể được hiểu là tương đương trên mọi dữ
  liệu. Nhãn của bài dựa trên kết quả của query và gold SQL trên database
  đang xét, theo benchmark rule. Cụm “for each question” cũng cần điều
  kiện. Pair được tạo khi câu hỏi có cả sample đúng lẫn sample sai và
  database chứa rows. Bản mẫu hữu ích ở cách gộp sampling, labeling
  và pairing về cùng một mục đích.
  [§4.3 đến §4.5](../sections/04_method.tex),
  [Các kiểm tra về nhãn và pairs](../checks/03_checks.md)
- **Related Work.** Giữ cách gom theo chủ đề, phân biệt cách chia dữ
  liệu, cách aggregate và cách regularize local training. Khi chuyển
  sang LLM, tách vai trò LoRA khỏi vai trò model splitting. Khi chuyển
  sang Zhang et al., nối vào đúng câu hỏi supervision của Text-to-SQL
  và cách đánh giá trong bài đó. [Các fact rows](../checks/02_related_rows.md)

## Các đoạn giao cho lượt viết lại

Các cụm được trích trong cột đầu là mốc tìm trong bản 19:54. Phần dưới
đây ghi việc mỗi đoạn cần làm và các dữ kiện phải giữ. Writer tự đặt
câu từ outline và bằng chứng. [Quy trình viết và gate](../../notes/WRITING_PLAN.md#4-checks-and-tools)

| Đơn vị viết lại | Chỗ người đọc vướng và việc đoạn mới cần làm | Căn cứ |
|---|---|---|
| **Abstract**, “Each client can judge” đến “This baseline uses” | Làm rõ vì sao giới hạn của SFT dẫn tới cách dùng database của client. Tóm quy trình theo nguồn supervision, round-wise sampling và cách dùng pairs. Cho phép mô tả upload ở mức tương đương FedAvg SFT. Tích hợp đặc điểm fixed pairs vào lần nêu FedDPO thực nghiệm. Giữ bốn rounds, +5.02 trên BIRD dev là trung bình ba training seeds, +3.49 trên Spider test, execution errors giảm khoảng một nửa và đối chứng với SFT trên pooled gold SQL. | PDF tr. 1, Tables 2 và 5, A1, A5, A6, C1 |
| **Introduction §1.1 và đoạn đề xuất**, “That training needs annotated questions” và “Clients start without preference pairs” | Ở §1.1, nối nhu cầu annotation, việc dữ liệu nằm ở nhiều tổ chức và lý do train một shared model. Đoạn đề xuất phải cho thấy vì sao labels và pairs sinh tại client, warm-up giúp chuẩn bị samples đúng thế nào, và broadcast model dùng làm nguồn samples cũng như common reference ra sao. Giữ động cơ bằng số và vai trò của Fig. 1. Việc có thêm câu hỏi sinh được sample đúng khác với việc số câu hỏi tạo được pair tăng ở mọi benchmark. | PDF tr. 1 đến 3, Fig. 1, §4.2, [kiểm tra Introduction](../checks/01_checks.md), [kiểm tra Method](../checks/03_checks.md) |
| **Related Work §2.3 và đoạn cuối §2.4**, “FedAvg weights updates” và “Federated value alignment starts” | Dẫn §2.3 từ heterogeneity sang federated LLM fine-tuning rồi đến federated Text-to-SQL. Dẫn §2.4 theo các nguồn supervision, gồm preference datasets có sẵn, correctness rewards và successful trajectories. Giữ phân biệt FedBiscuit train LLM ở server và Fed-SE học từ successful trajectories. Để §2.5 và Table 1 kết lại bằng thiết kế federated của bài. | PDF tr. 4 đến 6, [fact rows](../checks/02_related_rows.md), [Table 1](../checks/02_related_table1_rows.md) |
| **Method §4.1 đến §4.5**, “The client runs four steps locally” và “Pair construction starts again” | Viết lại các khối overview và bước local với trọng tâm là vai trò của mỗi bước. Nói rõ pairs và reference được làm mới giữa các communication rounds và giữ cố định trong một preference round. Khi diễn đạt lại execution labeling, giữ benchmark comparison, điều kiện sample bị cắt hoặc gold SQL thất bại, và việc loại câu hỏi trên database không có rows khỏi pairing. §4.6 đã giải thích được hai loss term và là mẫu để giữ độ cụ thể. | PDF tr. 7 đến 10, Fig. 2, Algorithm 1, [kiểm tra Method](../checks/03_checks.md) |
| **Setup §5.3 và §5.5**, “No training evaluates” và đoạn từ “We use a shared LoRA initialization” | Làm rõ “No training” là tên một hàng kết quả. Dùng shared adapter, first-round pairs, fixed reference và DPO-only loss để giải thích FedDPO. Khi chia lại đoạn implementation, nhóm cấu hình adapter, training và evaluation theo chức năng. Giữ các run parameters, quy tắc rating và time limits vừa được phục hồi ở bản 20 trang. | PDF tr. 11 đến 13, [kiểm tra Setup](../checks/04_checks.md), [kiểm tra kết quả](../checks/05_checks.md) |
| **Results §6.1 đến §6.3**, “At equal rounds and with training seed 0”, “In the second preference round” và “Renewing the pairs and reference” | Mở mỗi khối bằng điều đối chứng cho thấy. Tách kết quả Table 2 tại seed 0 khỏi hai hàng trung bình ba seeds đã có trong bảng. Nếu giữ nhận xét từng client, đặt sau ba nhóm kết quả của RQ2 và cho biết đó là samples trong training. Viết lại đoạn ablation theo hai cách đọc. Trên BIRD dev, hai mức tăng 2.61 và 0.65 cộng thành chênh lệch 3.26 trong các cấu hình đã đo. Trên Spider test, NLL khi giữ pairs và reference cố định thu hẹp 4.71 trong 4.89 điểm so với FedDPO, và renewal khi bỏ NLL thu hẹp 3.54 điểm. Giữ phân biệt gain về EX trên BIRD dev với gain về TS trên ba tập Spider có official suite. | PDF tr. 13 đến 16, Tables 2 đến 5, A1, B1, B5, B10, D1, D2, D4 |
| **Discussion và Conclusion**, đoạn “The preference term reduces execution errors” và đoạn “With FedExec-SQL, clients train” | Chuyển từ nhắc lại số sang giải thích vì sao gold SQL làm target lúc warm-up và gold result làm căn cứ gán nhãn trong preference training. Nối với kết quả về test-suite variants trong phạm vi đo được. Khi bàn hàm ý thực nghiệm, phân biệt so với centralized SFT và so cùng preference training tại một site trên Spider. §6.4 là chỗ trình bày chi phí, với GPU time và CPU labeling time tách riêng. Conclusion kết bằng ý nghĩa của local execution supervision và hướng dùng nhiều phiên bản của database để gán nhãn. | PDF tr. 16 đến 18, Tables 4 đến 6, A5, B4, B5, B7, E1, E2 |

Thứ tự đề nghị là viết Introduction và Related Work từ câu hỏi nghiên
cứu, rồi chỉnh các đoạn Method, Setup và Results có nêu ở trên. Viết
Discussion sau khi chốt cách đọc các đối chứng. Viết Conclusion và
Abstract cuối để đồng nhất thông điệp. Lượt này chuẩn bị proposal,
chưa sửa manuscript hoặc chuyển yêu cầu cho writer.
[Claims](../CLAIMS.md), [Outline](../OUTLINE.md), [Terms](../TERMS.md)

## Bài CMC dùng để so cách dẫn

- LESFT đưa điểm nghẽn SFT vào Abstract trước khi trình bày cơ chế và
  đi theo vấn đề trong §2.1 đến §2.2. Đây là tham chiếu cho Abstract
  và Related Work. [LESFT](https://www.techscience.com/cmc/v87n1/66082/html)
- FedCO gắn từng lựa chọn thiết kế với mục đích trong Introduction.
  FedCCM §4.1 dẫn từ hạn chế của một global momentum đến thiết kế
  theo cluster. Hai đoạn cho thấy cách đặt lý do cạnh quyết định.
  [FedCO](https://www.techscience.com/cmc/v89n1/68400/html),
  [FedCCM](https://www.techscience.com/cmc/v86n3/65485/html)
- Bài về LLM agents cho SQL phân biệt hiệu quả theo model và chi phí
  trong Discussion. Đây là tham chiếu cho việc nêu kết quả nào thay
  đổi theo điều kiện, rồi nói ý nghĩa ở mức thiết kế đã đo.
  [Evaluating Open-Source LLM Agents for SQL Generation](https://www.techscience.com/cmc/v88n2/67604/html)

<details>
<summary>Đánh giá ngày 08/12, bản 23 trang</summary>

# Đánh giá giọng văn toàn bài và đề xuất

Ngày 2026-12-08. Bản được đọc: `sections/00_abstract.tex` đến
`sections/08_conclusion.tex` tại commit `ea46500` (bản build 23 trang).

Phạm vi: giọng văn của thân bài, theo từng section và từng đoạn (id
`%% P`). Không xét Supplementary Materials, số liệu, claim, hình và
bảng, trừ chỗ một câu của thân bài dựa vào chúng.

Tài liệu này để một agent khác đánh giá từng đề xuất trước khi owner
quyết. Mỗi đề xuất có mã (V01 đến V54; V53 và V54 nằm trong bảng của
Introduction), câu được trích, điều người đọc
gặp, hướng sửa và loại. Chưa đề xuất nào được chuyển cho writer.

## 1. Căn cứ

Bài dùng để so:

| Bài | Nguồn đã đọc |
|---|---|
| OpenFedLLM (arXiv 2402.06954) | source LaTeX, toàn bài |
| CodeLutra (arXiv 2411.05199) | source LaTeX, toàn bài |
| LESFT (CMC 87(1)) | toàn văn |
| FedCO (CMC 89(1)), FedCCM (CMC 86(3)), TinySecGPT (CMC 87(2)), bài về LLM agent cho SQL (CMC 88(2)) | bản text từ trang HTML của tạp chí |

Nguồn về cách viết: ba guide của thầy (`paper/notes/WRITING_GUIDES.md`,
dẫn là G1, G2, G3) và Gopen và Swan, "The Science of Scientific
Writing" (đầu câu mang chủ đề, cuối câu và cuối đoạn là vị trí nhấn).

Sáu tiêu chí:

1. Ai đang nói: tác giả trình bày một ý, hay một bản đặc tả liệt kê dữ
   kiện.
2. Từ nối lập luận: "because", "therefore", "however" có mang mạch lý
   lẽ không.
3. Vị trí nhấn: cuối câu và cuối đoạn rơi vào ý chính hay vào pointer,
   định nghĩa, chi tiết phụ.
4. Tải của câu: một câu làm một việc; số, pointer và mệnh đề phụ chồng
   lên nhau thì người đọc phải đọc lại.
5. Từ vựng của field: động từ và cụm từ mà các bài cùng mảng dùng.
6. Người đọc một mảng: người chỉ biết federated learning, hoặc chỉ biết
   Text-to-SQL, có theo được không.

Các bài khác làm cùng việc đó thế nào:

| Việc | Bài khác | Bài ta |
|---|---|---|
| Mở bài bằng chuỗi lý lẽ | OpenFedLLM: "However, it has been estimated that high-quality public data will exhaust before 2026 [...], indicating a forthcoming bottleneck", rồi "Therefore, recently, ...", "However, in the real world, the data amount of each party could be limited", "Therefore, it becomes imperative ..." | Đoạn 1.1 có năm dữ kiện; từ nối là "and", "in particular", "though", "while" |
| Dẫn vào FL | OpenFedLLM: FL là lời giải của một thế kẹt đã nêu (mỗi bên ít data, không gộp được). FedCCM: định nghĩa trước, có lý do cô lập ("data isolation induced by regulatory or commercial restrictions") và kể một round FL chạy thế nào. FedCO: định nghĩa một câu, câu thứ ba đã vào vấn đề ("While standard FL methods like FedAvg can ideally achieve ..., in practice ...") | FL là dữ kiện thứ tư trong năm dữ kiện của 1.1; không có thế kẹt, không có lý do cô lập, không nói thứ gì rời client |
| Chẩn đoán | LESFT: "Consequently, the root cause of this limitation does not lie in the architecture itself, but rather in its incompatibility with the supervised fine-tuning paradigm" | 1.2 liệt kê ba điều SFT không làm; kết luận để người đọc tự rút |
| Vì sao SFT chưa đủ | CodeLutra: "This is because SFT alone cannot leverage the model's own mistakes" | "During training, the model generates no queries, the gold SQL query is not executed, and no execution result enters the loss." Mô tả, không nêu hệ quả |
| Câu kết quả | OpenFedLLM: "FL methods consistently outperform local training". LESFT: "consistently outperforms all baseline methods". CodeLutra: "exceeds GPT-4's 74.4%" | "is above every evaluated federated baseline" |
| Ý nghĩa của kết quả, tại chỗ | OpenFedLLM: "..., indicating the effectiveness of FL". LESFT: "This suggests that standard SFT struggles with catastrophic forgetting" | Để dành cho Section 7 |
| Chi phí | LESFT: "This design represents a deliberate tradeoff." | "The added cost of FedExec-SQL is client-side computation ..." |
| Tiêu đề đoạn kết quả | CodeLutra: "CodeLutra helps reduce the syntax errors across iterations." | Tiêu đề theo RQ; câu mở đoạn mang phát hiện |

Thứ không lấy từ các bài đó: LESFT viết "This outcome validates the
generalizability of our approach" sau một bảng; OpenFedLLM viết "the
first time in the literature showing that FL can outperform GPT-4 at
any dimension". Bài ta không có câu nào vượt quá dữ liệu như vậy, và
đó là điểm mạnh cần giữ.

## 2. Kết luận chung

Giọng văn của bài đạt mức các bài CMC đã đọc và chính xác hơn chúng.
Không section nào sai giọng của thể loại. Không đề xuất loại C nào dưới
đây là điều kiện để đạt mức của tạp chí; chúng phục vụ mục tiêu bài đọc
hay.

Khoảng cách với một bài đọc hay nằm ở ba chỗ:

1. Phần mở (Abstract, 1.1 đến 1.3) đọc như bản đặc tả: dữ kiện đặt cạnh
   nhau, tên cơ chế thay cho việc cơ chế làm.
2. Results đọc như mô tả bảng: động từ chỉ vị trí ("is above", "stays
   level"), "after 4 rounds" lặp 9 lần trong văn, pointer kép, đoạn kết
   bằng pointer.
3. Hai thứ thuyết phục nhất của bài không nằm ở vị trí nhấn nào: ví dụ
   của Fig. 1 (query `COUNT(*)` chạy được và trả về 1 thay vì 1129144)
   chỉ có trong hình, và cách đọc "execution label tính ở client thêm
   nhiều hơn việc gộp gold SQL" nằm giữa đoạn 7.3, mở bằng "Moreover".

| Section | Giọng hiện tại | Việc cần làm |
|---|---|---|
| Abstract | Đặc tả; ba câu cơ chế, năm viết tắt | Viết lại cả đoạn |
| 1 Introduction | Không đều: 1.1 và 1.3 đầu là liệt kê; ba challenge và 1.4 là giọng tốt nhất bài | Viết lại 1.1 đến 1.3; sửa lẻ phần còn lại |
| 2 Related work | Khảo cứu, mỗi subsection kết bằng điểm thiếu | Sửa lẻ, ưu tiên thấp |
| 3 Preliminaries | Định nghĩa, đúng thể loại | Hai sửa lẻ |
| 4 Method | Quy trình rõ; "vì sao" và ví dụ mỏng ở 4.1 đến 4.4 | Bù các phần outline yêu cầu |
| 5 Setup | Đặc tả, đúng thể loại | Hai sửa lẻ |
| 6 Results | Mô tả bảng | Bốn mẫu lặp; viết lại 6.1.2, 6.2.2, 6.3.2 |
| 7 Discussion | Lập luận tốt nhất bài; 7.2 nhắc kết quả hai lần | Viết lại 7.2; sửa lẻ |
| 8 Conclusion | Nhắc lại cơ chế của abstract; kết bằng chi tiết future work | Viết lại sau khi owner quyết D6 |

## 3. Cách đọc các bảng đề xuất

Loại của mỗi đề xuất, đối chiếu với gate ở
`paper/notes/WRITING_PLAN.md`, mục 4:

- **A**: văn thiếu thứ `OUTLINE.md` yêu cầu ở bước đó. Qua gate là
  **fix** (thông tin thiếu, dòng nêu thiếu gì).
- **B**: người đọc đọc nhầm hoặc phải đọc lại: lỗi ngữ pháp, thuật ngữ
  chưa giới thiệu, tiền ngữ ở xa, câu lặp một ý. Qua gate là **fix**.
- **C**: giọng và vị trí nhấn. Gate xếp loại này là taste (**no fix**)
  trừ khi owner nhận nó làm nguyên tắc ở `WRITING_PLAN.md`, mục 3.
- **D**: cần đổi `OUTLINE.md` hoặc một quyết định đã ghi trước khi
  viết. Gom ở mục 7.

Số sau loại là ưu tiên: 1 làm trước, 3 có thể bỏ.

Câu trích lấy từ bản PDF (macro đã thành giá trị). Cột "Đề xuất" nói
câu cần làm gì, không cho câu chữ. Mục 9 có bốn câu minh họa hướng
viết.

## 4. Từng section

### Abstract

Giọng hiện tại: đặc tả. Câu 4 đến 6 tả cơ chế ở mức implementation và
mở năm viết tắt (SFT, FedAvg, LoRA, DPO, EX). Ý của bài, database ở
client là supervision bị bỏ phí, tới câu 9 mới xuất hiện.

Giữ: câu 3 ("We propose ... trains on execution labels computed at the
clients"); thứ tự của G2 (vấn đề, method, kết quả, ý nghĩa); hai con số.

| Mã | Câu | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V01 | Câu 1: "Organizations hold databases and questions with gold SQL they cannot share; federated fine-tuning lets them ..." | Hai ý nối bằng chấm phẩy. "gold SQL" chưa giải thích cho người đọc FL. "they cannot share" đứng sau ba danh từ | Một câu một ý; lần đầu gọi là reference (gold) SQL | B, 1 |
| V02 | Câu 2: "... the model generates no queries, gold SQL is not executed, and no execution result enters the loss." | Ba phủ định, không có hệ quả. Bước 2 của outline có vế "nên query của chính model không bao giờ vào loss"; văn làm rơi vế đó | Một vế phủ định, rồi hệ quả; đặt cạnh việc client giữ database kiểm được | A, 1 |
| V03 | Câu 4: "After federated averaging (FedAvg) SFT warm-up rounds, in each preference round each client samples ..." | Hai trạng ngữ trước chủ ngữ; "preference round" dùng như từ đã biết | Chủ ngữ lên đầu; preference round được hiểu qua việc client làm trong nó | B, 1 |
| V04 | Câu 5: "... with a direct preference optimization (DPO) term plus a negative log-likelihood term." | Tên cơ chế, không nói cơ chế làm gì | Nói việc nó làm: model học ưu tiên query correct của chính nó hơn query incorrect; tên DPO một lần | C, 1 (bỏ NLL: D1) |
| V05 | Câu 6: "... as in FedAvg SFT, each client uploads a LoRA adapter and its number of training examples per round, and the server averages the adapters." | Ý người đọc cần (client không upload gì thêm) nằm sau chi tiết | Ý đó làm mệnh đề chính; chi tiết thành vế phụ | C, 2 |
| V06 | Câu 7: "With Qwen2.5-Coder-1.5B-Instruct, after the same 4 rounds, FedExec-SQL raises ..." | Hai trạng ngữ trước chủ ngữ; "the same" đứng trước đối tượng so sánh | Method và gain lên đầu; model và số round ở sau | C, 2 |
| V07 | Câu 8: "... and higher EX than centralized SFT on the pooled gold SQL of all clients." | Kết quả bất ngờ nhất của bài nằm ở vế đuôi của câu về FedDPO | Tách thành câu riêng | C, 1 (kèm cách đọc: D4) |
| V08 | Câu 9: "..., and federated training uses it without data leaving a client." | "uses it" mơ hồ; câu kết của abstract rơi vào "a client" | Kết ở "supervision that federated SFT leaves unused" | C, 2 |

### 1 Introduction

Giọng hiện tại: không đều. Tốt nhất bài: đoạn ba challenge, câu "Each
client, however, already holds executable databases ...", câu "Under
SFT, the model's own queries never enter the loss", chuỗi "To keep ...
To increase ... To keep ...". Yếu: đoạn 1.1 và câu đầu của 1.3.

Giữ: câu gap ("No federated method trains ..."); đoạn ba challenge
nguyên văn; contribution 1 và 2; roadmap. Bài toán của bài thuộc về
federation theo cách các bài so sánh không có: FedCO, FedCCM và
OpenFedLLM dẫn bằng lý do chung (non-IID, privacy), còn ở đây nguồn
supervision nằm sẵn ở client và ba challenge đều là lý do riêng của
federation. Phần yếu là đường dẫn tới bài toán, không phải bài toán.

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V09 | 1.1, cả đoạn | Năm dữ kiện, không có từ nối nhân quả. Người đọc không nghe được vì sao từ Text-to-SQL lại tới federated learning | Dựng 1.1 và 1.2 thành chuỗi năm bước: (1) tổ chức có database riêng cần model chạy tại chỗ; (2) model nhỏ cần training cho task, mà một tổ chức có ít câu hỏi đã annotate và không gộp được; (3) nên họ train chung bằng FL; (4) FL với SFT chỉ học từ gold SQL, kèm con số 268 trên 1,534; (5) trong khi client đã giữ database kiểm được query của model (câu hiện có, giữ nguyên). Chuỗi này không cần số mới | C, 1 |
| V53 | 1.1: "Federated learning lets multiple organizations (clients) train one shared model together while questions and databases stay at the clients." | Câu chỉ nói thứ ở lại. Thứ rời client (adapter) tới câu cuối 1.4 mới có; người đọc Text-to-SQL chưa biết FL không hình dung được FL trao đổi gì. OpenFedLLM và FedCCM đều kể một round trong một câu | Một vế nói thứ được gửi: chỉ model update rời client | B, 2 |
| V54 | 1.2, câu 1 đến 3 | Chất liệu của một chẩn đoán có đủ (SFT chỉ học từ gold SQL; 268 trên 1,534 vẫn lỗi), nhưng viết thành ba mô tả đặt cạnh nhau; người đọc tự rút kết luận. LESFT nói thẳng nguyên nhân là SFT | Một câu nối: nêu điều SFT bỏ lại rồi tới con số. Giữ hai giới hạn của outline: không viết "no query is executed", không viết rằng không gì phạt query incorrect; không nêu nguyên nhân như đã chứng minh | C, 1 |
| V10 | 1.1: "data isolation prevents pooling their databases or questions" | Nói vòng: cô lập thì không gộp được | Nêu loại lý do (bảo mật, quy định) | C, 2 |
| V11 | 1.1: "Fine-tuned open models ... ; in particular, small language models of 0.5 to 1.5 billion parameters can run on an organization's own hardware, though they require task-specific training" | Một câu ba ý; vế bắc cầu sang FL ("require task-specific training") ở đuôi, sau "though" | Tách; vế đó thành câu chính | C, 2 |
| V12 | 1.1, câu cuối: "We refer to ... as federated Text-to-SQL, a setting studied by Zhang et al." | Đoạn mở bài kết bằng định nghĩa thuật ngữ và citation | Định nghĩa vào giữa đoạn; đoạn kết bằng ý | C, 2 |
| V13 | 1.2: "On BIRD, one of the two standard cross-domain Text-to-SQL benchmarks alongside Spider, after 4 rounds of FedAvg SFT with Qwen2.5-Coder-1.5B-Instruct, 268 of the 1,534 predictions on BIRD dev still end in an execution error" | 20 từ và ba cụm trạng ngữ trước chủ ngữ; "BIRD" hai lần; người đọc phải tự chia 268 cho 1,534; người đọc FL chưa biết execution error là gì | Tỷ lệ lên đầu, số thô trong ngoặc; benchmark giới thiệu ở câu riêng hoặc vế sau; một vế nói execution error là query không chạy được | B, 1 |
| V14 | 1.3, câu 1: "Centralized Text-to-SQL methods use execution results at inference time [..] and in training [..], including as labels for preference pairs [..] in direct preference optimization (DPO) [..]; all of them ..." | Năm ngoặc citation trong một câu. Khái niệm trung tâm của bài (preference pair) được giới thiệu trong một cụm giới từ. Outline 1.3 yêu cầu "vài câu ngắn" | Ba câu ngắn (inference, reward, preference pair); một vế nói pair là gì: một query correct ghép với một query incorrect | A, 1 |
| V15 | 1.3, câu 2: "... with a fixed reference model and no NLL term." | Hai thuật ngữ chưa giới thiệu; người đọc chưa biết reference model là gì | Ở đây chỉ nói FedDPO giả định client đã có sẵn preference dataset; phần còn lại đã có ở 2.4.3 và 5.3 | D2 |
| V16 | 1.4: "(Fig. 1)" | Thân bài không kể ví dụ nào. Hình có một ví dụ mạnh: cho câu hỏi "How many Catalan-language Wikipedia pages are there overall?", SQL 2 (`SELECT COUNT(*) ...`) chạy được và trả về 1 thay vì 1129144; SQL 3 lỗi "no such column". G2 p. 17 yêu cầu giới thiệu bài toán bằng ví dụ cụ thể | Hai câu kể ví dụ trong thân bài: một query chạy được vẫn có thể sai, và chỉ database ở client cho thấy điều đó | C, 1 |
| V17 | 1.4: "Our hypothesis is that ... a DPO term can lower the probability of the model's own incorrect queries relative to its correct ones, which SFT on gold SQL cannot do." | Câu nêu một cơ chế mà bài centralized đã nêu; hypothesis của riêng bài (label tính ở client, chỉ gửi adapter, vẫn mang được lợi ích đó vào model chung) không được nói | Xem D3 | D3 |
| V18 | 1.4, câu cuối: "Per round, each client uploads one low-rank adaptation (LoRA) adapter and its number of training examples, as in FedAvg SFT." | Như V05: ý chính ("as in FedAvg SFT") ở đuôi | Ý "không upload gì thêm" làm mệnh đề chính | C, 2 |
| V19 | Contribution 3: "The gain over FedAvg SFT holds across ..., requiring additional client computation while keeping per-round communication volume unchanged" | "requiring" bổ nghĩa cho "The gain": lỗi ngữ pháp. Câu trước đó mang bốn kết quả trong khoảng 60 từ | Chi phí thành câu riêng có chủ ngữ là method; kết quả so với FedDPO và centralized SFT tách khỏi câu mang hai con số | B, 1 |

### 2 Related work

Giọng hiện tại: khảo cứu, mỗi câu một bài và việc bài đó làm. Đúng thể
loại và chặt hơn Related work của LESFT. Không cần viết lại.

Giữ: câu kết của từng subsection (2.1.2 "All of these fine-tuning
approaches assume ...", 2.2.2 "Overall, ...", 2.3.2 "Existing federated
Text-to-SQL therefore leaves client databases unused ...", 2.4.3 "None
of these federated methods ..."); câu mở của 2.2.1 và 2.2.2 (lý do đi
trước hướng nghiên cứu); câu ghi công ở 2.4.2.

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V20 | 2.3.1, câu 1: "Federated learning trains ...: FedAvg ... weights local updates ..., while FedProx ... adds a proximal penalty ... under non-independent and identically distributed (non-IID) partitions such as Dirichlet label-distribution skew" | Người đọc Text-to-SQL gặp FedAvg, FedProx, non-IID và Dirichlet trong một câu. non-IID chỉ được viết đầy đủ tên, không được nói nghĩa | Tách câu; một vế nói non-IID nghĩa là data của các client khác phân phối nhau | B, 2 |
| V21 | 2.1.1, câu 2: "... joint question-schema encoding with grammar-based decoding, incremental syntax- and schema-constrained decoding at inference, or schema-item ranking paired with skeleton-first decoding." | Chuỗi danh từ ghép; người đọc FL không lấy được gì, người đọc Text-to-SQL đã biết | Một vế nói điểm chung có liên quan tới bài: các method này học hoặc ràng buộc trên văn bản SQL | C, 3 |
| V22 | 2.2.2: "For SQL dialects beyond SQLite, ExeSQL ..." | Đầu câu là dialect, trong khi điều liên quan là lọc bằng execution và preference training | Đầu câu là việc ExeSQL làm với execution | C, 3 |

### 3 Preliminaries

Giọng hiện tại: định nghĩa, ký hiệu được giới thiệu bằng lời trước.
Đúng thể loại.

Giữ: 3.1.3 "Because decoding and EX are discrete, training uses
differentiable surrogates ..."; câu cuối của 3.3.1 ("Minimizing Eq. (5)
increases the relative likelihood of y+ over y−, measured against
π_ref.").

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V23 | 3.1.2: "For one model output y, the execution match EX(y, y*; d) compares ... taking value 1 on a match and 0 otherwise; execution accuracy (EX) on a dataset is the mean of this indicator over its questions." | Metric mà cả bài báo cáo được định nghĩa ở vế sau dấu chấm phẩy của một câu hơn 50 từ. Người đọc FL cần định nghĩa này nhất | Hai câu; EX của một tập là một câu riêng, nói bằng lời trước | B, 2 |
| V24 | 3.3.1, cuối section | Section dừng ở loss DPO, không có câu dẫn sang Method. Outline 3.3.1: "DPO cần pair và reference; Section 4 nói hai thứ này đến từ đâu" | Một câu cầu nối như outline nêu | A, 2 |

### 4 Method

Giọng hiện tại: quy trình. Mỗi subsection mở bằng "In step n (...),
client k ..."; người đọc tái hiện được. Phần "vì sao" rõ ở 4.5, 4.6.2
và 4.7; mỏng ở 4.1 đến 4.4. Ví dụ của Fig. 1 chỉ còn là ba pointer
("example in Fig. 1", "as in Fig. 1").

Giữ: câu tổ chức của 4.1 (hai loại round dùng gold SQL khác nhau);
4.5.1 "Because M is fixed, ..." và "The gold SQL does not enter a pair:
..."; 4.6.2; 4.7.1 "... as FedAvg does"; 4.7.2 "... remain local, so
each updating client uploads a payload of the same size as FedAvg SFT".

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V25 | 4.1.1 | Không câu nào nối ba challenge của Introduction với các bước. Outline ("Phải giữ" của Section 4) yêu cầu một câu: label ở client là 4.3 đến 4.5, ít sample correct là 4.2, pair và reference cũ đi là 4.6 | Một câu như outline nêu | A, 1 |
| V26 | 4.3.1: "... surfacing errors of π_θ^(t−1) rather than errors of an earlier model (example in Fig. 1)." 4.4.1: "as in Fig. 1". 4.5.1: "(example in Fig. 1)" | Lý do sample từ global model hiện tại nằm trong một phân từ ở đuôi câu mang temperature và token limit. Ví dụ chỉ là pointer; outline yêu cầu ví dụ đi qua ba bước, mỗi bước phần nó cần (10 sample; 8 correct, 1 incorrect result, 1 execution error; 2 pair) | Lý do thành câu riêng ở 4.3; ở mỗi bước một vế kể phần ví dụ của bước đó | A, 1 |
| V27 | 4.6.2 | Không câu nào nói vì sao train trên preference pair thay vì execution reward online. Outline 4.6.2 yêu cầu một câu (client sample và execute một lần mỗi round, execution nằm ngoài vòng training) | Một câu như outline nêu | A, 1 |
| V28 | 4.2.1: "Warm-up improves the availability of correct samples for pairing" | Danh từ hóa che lý do. Outline: "một pair cần một sample correct" | Nói thẳng: câu hỏi chỉ cho pair khi có ít nhất một sample correct; rồi tới con số | C, 2 |
| V29 | 4.6.1: "... using Eq. (5) plus an NLL term on the correct sample [..], normalized by token length [..], with π_ref = π_θ^(t−1), the round's global model shared by all clients and fixed in round t." Rồi: "Execution labeling (Section 4.4) uses only the SQL query extracted from an output." | Câu đầu mang loss, hai citation, chuẩn hóa và reference. Câu về execution labeling đứng một mình; người đọc không biết vì sao nó ở đây | Tách câu đầu; câu về labeling gắn với lý do của nó (label tính trên query được trích, loss tính trên cả output) hoặc chuyển về 4.4 | B, 2 |
| V30 | 4.5.1: "On the same BIRD training questions, 62.3% of questions ..." | Tiền ngữ của "the same" nằm ở 4.2, cách hai subsection | Gọi tên tập câu hỏi | B, 3 |

### 5 Experimental setup

Giọng hiện tại: đặc tả, đúng thể loại và đủ để tái hiện hơn các bài CMC
đã đọc. Không cần đổi giọng.

Giữ: 5.3.1 (mỗi baseline một câu, tên in nghiêng); 5.3.2 "Because the
clients hold no preference dataset, we train FedDPO on ..."; 5.4.1
"Because an incorrect query can still match the gold result on a single
database, we also report ...".

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V31 | 5.2.2: "... by question difficulty with Dirichlet concentration α = 0.1, following NIID-Bench" | Người đọc Text-to-SQL không biết α nhỏ nghĩa là gì; không có câu nào trong bài nói điều đó, nên không đọc được các hàng α = 0.1 và α = 0.5 của Table 3 | Một vế: α càng nhỏ thì các client càng khác nhau về độ khó của câu hỏi | B, 2 |
| V32 | 5.2.1, câu cuối: "BIRD is the main benchmark, on which we run every baseline and every client partition; Spider adds ..." | Câu tổ chức cả đoạn đứng sau bốn câu chi tiết | Đưa lên đầu đoạn | C, 3 |

### 6 Results

Giọng hiện tại: mô tả bảng, giới hạn phạm vi cẩn thận. Mỗi đoạn mở bằng
phát hiện, đúng outline. Điểm yếu là các mẫu lặp (mục 5) và ba đoạn khó
đọc: 6.1.2, 6.2.2, 6.3.2.

Giữ: câu mở của 6.1.3 ("Additional rounds of FedAvg SFT do not close
the gap"); 6.3.1 nguyên đoạn (câu mở nói điều phép so tách ra được);
câu cuối của 6.3.3 (preference round đầu không có NLL term rơi dưới
model xuất phát); 6.4.1; câu cuối của 6.4.2 (round thứ năm của FedAvg
SFT tốn GPU time hơn mà vẫn thấp hơn 4.28 điểm).

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V33 | 6.0 và chín chỗ trong văn | "after 4 rounds" xuất hiện 9 lần trong văn của Section 6 (6.1.1, 6.1.4, 6.2.3, 6.3.1, 6.3.2, 6.3.3 hai lần, 6.3.4, 6.3.5) và 6 lần trong caption | Nói một lần ở 6.0 rằng mọi kết quả là sau T = 4 round trừ khi ghi khác; giữ trong caption; bỏ trong văn | C, 1 |
| V34 | 6.1.1: "After 4 rounds, FedExec-SQL is above every evaluated federated baseline on both benchmarks" | "is above" tả vị trí trên biểu đồ, không nêu kết quả. "evaluated" rào một tập mà Table 2 đã định nghĩa | Động từ của field cho so sánh đã test (xem M1); gọi "all federated baselines" hoặc tên ba baseline | C, 1 |
| V35 | 6.1.1, câu cuối: "These overall EX differences ... are significant at the 0.05 level under the Holm-adjusted exact McNemar test (Section 5.4; Table S9 in Section S6 of the Supplementary Materials)." | Một câu khoảng 35 từ cho thống kê, ba pointer trong một ngoặc. G1 p. 62: giá trị chính trong câu, thống kê trong ngoặc | Thống kê thành một ngoặc ở câu mang chênh lệch; một pointer | C, 2 |
| V36 | 6.1.2: "Without federation, no client training alone with local SFT on its own part of BIRD train reaches the EX of FedAvg SFT on BIRD dev." | Bốn cách nói "một mình" trong một câu. Thứ tự đoạn ngược với thang kết quả: local SFT (thấp nhất) được kể cuối | Bỏ lặp; kể theo thang: local SFT dưới FedAvg SFT, centralized SFT sát FedAvg SFT, method trên cả hai | B, 1 |
| V37 | 6.1.2, cả đoạn | Đoạn không nói phép so này tách ra điều gì; cách đọc nằm ở 7.3 | Xem D4 | D4 |
| V38 | 6.1.3: "Over the rounds run, FedAvg SFT gains no EX after its third round on either benchmark, including a fifth round on Spider test." | "Over the rounds run" là một câu rào; phạm vi có thể nói như dữ kiện | Nêu phạm vi bằng chính các round: round 4 trên BIRD dev, round 4 và 5 trên Spider test | C, 1 |
| V39 | 6.1.3, câu cuối: "... (Spider test values in Table S6 of the Supplementary Materials)." | Bằng chứng gọn nhất của bài kết bằng pointer sang Supplementary | Xem D5 | D5 |
| V40 | 6.1.4, câu cuối: "Figure 4 also shows the execution-error count without the preference term, which Section 6.3 reports." | Đoạn mang kết quả "giảm một nửa" kết bằng một câu chỉ đường. Caption của Fig. 4 đã nói cột thứ ba là gì | Bỏ câu; đoạn kết ở các con số | C, 2 |
| V41 | 6.2.2, cả đoạn | Câu chủ đề mang ba phát hiện bằng danh từ trừu tượng ("the amount of execution-derived supervision", "its composition"). Thân đoạn đi theo thứ tự khác câu chủ đề (thành phần, thay đổi, lượng, weight). Bằng chứng ở ba bảng của Supplementary; văn chỉ có số cho client 4 và cho weight | Viết lại: gọi tên thứ được đo (tỷ lệ sample correct, tỷ lệ execution error, số pair); thân đoạn theo thứ tự câu chủ đề; có thể tách thành hai đoạn (supervision theo client; aggregation weight) | B, 1 (thêm khoảng giá trị: D5) |
| V42 | 6.2.4 | Một câu, không số. Outline 6.2.4 nêu hai khoảng: EX 2.51 đến 3.92, TS 2.42 đến 3.67 | Trả hai khoảng vào văn | A, 1 |
| V43 | 6.3.2, câu 3: "As an alternative to warm-up, we compare two runs of one preference round from the pretrained model on BIRD on the same samples and labels: adding pairs of the gold SQL query with an incorrect sample for questions without a correct sample lowers ..." | Khoảng 60 từ, bốn cụm giới từ nối nhau trước dấu hai chấm; người đọc không biết phép so trả lời câu hỏi nào cho tới cuối câu | Tách: câu đầu nêu lựa chọn thiết kế được thử (dùng gold SQL làm vế correct cho câu hỏi chưa có sample correct); câu sau nêu kết quả | B, 1 |
| V44 | 6.3.4: "whereas on Spider test the two are level (78.20% against 78.02%)"; 6.3.2: "EX on Spider test stays level across schedules" | "level" không phải từ của field; người đọc phải tự trừ | Nêu chênh lệch (0.18 điểm) | C, 2 |
| V45 | 6.4.2: "Execution labeling ... takes 65.6 minutes per client on BIRD and 1.1 minutes per client on Spider over the two preference rounds and is reported apart from GPU time." | "reported apart from" là cách nói của ghi chú; caption của Table 6 đã nói hai loại thời gian không cộng | Câu chỉ nói labeling chạy trên CPU và mất bao lâu | C, 2 |

### 7 Discussion

Giọng hiện tại: section lập luận tốt nhất bài. Câu mở của 7.1
("FedExec-SQL continues to improve execution accuracy where FedAvg SFT
stops") và của 7.3 ("Federated execution supervision retains most of
the benefit of preference training at one site while keeping all data
at the clients") là giọng nên có ở Abstract và Results.

Giữ: 7.1 (chuỗi "With it, ...; without it, ...; and at every client,
..."); 7.3 trừ V48; 7.4 nguyên đoạn.

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V46 | 7.2, câu 1 và 2: "Warm-up rounds and per-round renewal both raise BIRD dev EX, and warm-up also raises Spider TS." rồi "Running FedAvg SFT warm-up rounds first ... leads to higher EX on BIRD dev and higher TS on the Spider sets ..." | Cùng một kết quả được nói hai lần liền nhau, và cả hai đều đã ở 6.3. Lời giải thích hay nhất của section (gold SQL đúng trên mọi nội dung database, sample correct chỉ được kiểm trên một database) nằm giữa đoạn | Viết lại: mở bằng điều mỗi lựa chọn thiết kế đóng góp; kết quả là một vế có pointer | B, 1 |
| V47 | 7.1: "We read these findings as agreeing with the hypothesis of Section 1" | Cụm không phải của field; "consistent with" là chuẩn và vẫn đánh dấu đây là diễn giải | Dùng cụm chuẩn | C, 2 |
| V48 | 7.3: "Moreover, execution labels computed at the clients add more to accuracy than pooling the gold SQL queries does" | Câu đáng nhớ nhất của bài mở bằng "Moreover" ở giữa đoạn thứ ba của Discussion. Abstract, Introduction và Conclusion không có ý này | Cho ý này một vị trí nhấn: câu mở của một đoạn Discussion, và một vế ở Abstract (V07) | C, 1 |
| V49 | 7.1: "Under FedAvg SFT, the loss trains solely on gold SQL" | Loss không train | Chủ ngữ là FedAvg SFT hoặc client | B, 3 |

### 8 Conclusion

Giọng hiện tại: câu mở tốt ("... turns SQL execution at the clients
into training supervision" là câu tóm bài gọn nhất, gọn hơn câu 3 của
abstract). Câu 2 nhắc lại cơ chế của abstract gần như nguyên dạng. Đoạn
kết bằng một câu future work dài mang chi tiết kỹ thuật.

Giữ: câu mở; câu chi phí; câu bài học ("the clients' executable
databases are a source of supervision that federated SFT leaves
unused").

| Mã | Chỗ | Người đọc gặp gì | Đề xuất | Loại |
|---|---|---|---|---|
| V50 | Câu 2: "After FedAvg SFT warm-up rounds, in each preference round each client samples ..., executes ..., labels ..., and pairs ... before the server averages the adapters." | Người đã đọc bài gặp lại câu cơ chế của abstract. G3 p. 20: conclusion không phải abstract lần hai | Cơ chế rút thành một vế; chỗ trống dành cho bài học | C, 2 |
| V51 | Câu 3: "After the same 4 rounds, ..." | Như V06 | Như V06 | C, 3 |
| V52 | Câu cuối: "As future work, client-side execution labeling can check each sample ... so that a correct label requires more than a match on a single database content." | Vị trí nhấn cuối cùng của bài rơi vào một giới hạn kỹ thuật. Câu bài học đứng ngay trước và bị che | Xem D6 | D6 |

## 5. Mẫu lặp trên toàn bài

| Mã | Mẫu | Chỗ | Đề xuất | Loại |
|---|---|---|---|---|
| M1 | Động từ so sánh chỉ vị trí: "is above", "is also above", "finishes above", "stays level", "are level". Section 6 không có lần nào "outperforms", "exceeds" hay "improves over"; cả bài có một lần "outperforms", ở 2.4.1, nói về bài khác | Contribution 3; 6.1.1 (hai lần), 6.1.2, 6.2.3, 6.2.4, 6.3.2, 6.3.4; 7.3 | So sánh đã test (6.1.1, 6.1.2, 6.2.3) dùng động từ của field. Ablation giữ "lowers EX by" như hiện tại. `AGENTS.md`, Writing: bài viết "in the vocabulary and sentence patterns of the published papers of the field" | C, 1 |
| M2 | "after 4 rounds" lặp | V33 | Như V33 | C, 1 |
| M3 | Pointer kép và đoạn kết bằng pointer: "Table S9 in Section S6 of the Supplementary Materials"; Section 1 đến 8 nhắc "Supplementary Materials" 16 lần, tính cả caption (Section 5: 6, Section 6: 8) | 5.3.1, 5.4.2, 5.5.2; 6.1.1, 6.1.3, 6.1.4, 6.3.2 | Một pointer cho một chỗ (bảng hoặc section, không cả hai); pointer đứng trong ngoặc sau phát hiện, không ở cuối đoạn | C, 2 |
| M4 | Phạm vi viết thành câu rào thay vì dữ kiện: "Over the rounds run", "every evaluated federated baseline", "Among the federated methods compared", "We read these findings as agreeing with" | 6.1.3, 6.1.1, 2.5.1, 7.1 | Nêu phạm vi bằng chính nội dung của nó (round nào, baseline nào, bảng nào). `AGENTS.md`, Writing: "A limit decides which claim is made; it does not become a hedge inside the sentence" | C, 1 |
| M5 | Trạng ngữ chồng trước chủ ngữ | Abstract câu 4 và 7; 1.2 câu 3; 6.3.2 câu 3; 8 câu 2 và 3 | Chủ ngữ và động từ chính đến sớm; điều kiện ở sau | B hoặc C theo từng chỗ (V03, V06, V13, V43) |
| M6 | Vị trí nhấn rơi vào chi tiết phụ | 1.1 (định nghĩa), 1.4 (upload), 6.1.3 và 6.1.4 (pointer), 8 (future work) | Câu cuối đoạn mang ý của đoạn | C (V12, V18, V40), D (V39, V52) |

## 6. Phần giữ nguyên

Các chỗ sau là giọng tốt và không nên đổi khi sửa các chỗ khác:

- Introduction: câu gap; đoạn ba challenge; "Each client, however,
  already holds executable databases ..."; "To keep ... To increase ...
  To keep ...".
- Related work: bốn câu kết subsection.
- Method: các câu "vì sao" ở 4.5.1, 4.6.2, 4.7.
- Setup: 5.3 nguyên dạng.
- Results: 6.3.1; câu cuối 6.3.3; câu cuối 6.4.2.
- Discussion: câu mở 7.1 và 7.3; 7.4.
- Cả bài: không câu nào vượt quá dữ liệu.

## 7. Chỗ khác với outline và ghi chú, cần owner quyết

| Mã | Đề xuất | Khác với | Ghi chú |
|---|---|---|---|
| D1 | Abstract không nêu NLL term; chi tiết upload thành một vế | `OUTLINE.md`, Abstract, bước 3 (nêu "DPO term cộng NLL term" và phần upload) | Tên DPO vẫn giữ |
| D2 | 1.3 không nêu "fixed reference model and no NLL term" của FedDPO | `OUTLINE.md`, bước 1.3 | Bảng "Mỗi ý nói ở đâu" của cùng file đặt ý "FedDPO là gì" ở 2.4.3 và 5.3, không liệt kê 1.3: hai chỗ của outline không khớp nhau |
| D3 | Hypothesis của 1.4 nói điều thuộc về bài: label tính ở client, chỉ adapter được gửi, vẫn mang lợi ích của preference training vào model chung. Dòng "Preference rounds at one site" (6.3.5) là phép thử của nó | `OUTLINE.md`, bước 1.4 (hypothesis viết như cơ chế của DPO term) | Chính "Phải giữ" của Section 1 ghi: "Trực giác thuộc về setting, không thuộc về bước local". Đổi ý của một bước; 7.1 dẫn lại hypothesis nên đổi theo |
| D4 | Cách đọc "execution label ở client thêm nhiều hơn việc gộp gold SQL" được nói ở 6.1.2, nơi có số, và một vế ở Abstract; 7.3 dùng lại | `OUTLINE.md`: "Cách đọc phép so này thuộc về 7.3"; "Diễn giải thuộc về Section 7" | `WRITING_PLAN.md`, mục 3, lại viết: "the text gives the direction and size of the differences that matter and what they mean". Hai ghi chú không khớp. 6.3.1 đã làm đúng kiểu này (nói điều phép so tách ra) và đọc tốt. Cách đọc nằm trong limit của A5 ở `CLAIMS.md` |
| D5 | 6.1.3 in cặp số của Spider (+3.36 so với +0.61) thay cho pointer; 6.2.2 in khoảng tăng của tỷ lệ sample correct (18.0 đến 22.9 điểm trên BIRD, 10.5 đến 13.8 trên Spider) | `OUTLINE.md`, Section 6: văn chỉ đưa các giá trị outline nêu; 6.2.2 ghi "bằng lời" | Các số là của A4 và C6 trong `CLAIMS.md` |
| D6 | Conclusion kết bằng bài học; future work đứng trước nó. Thêm bài học thứ hai (D4) | `OUTLINE.md`, Section 8: "Câu kết là một hướng future work" (owner, 2026-12-08) | G3 p. 20: conclusion nêu bài học và việc còn lại |
| D7 | Tiêu đề 6.2 và RQ2: "extent of gains" đổi thành cụm của field (gains across partitions, models, and evaluation sets) | `OUTLINE.md`, mục 3 (câu chữ của RQ) và tên subsection | Ưu tiên thấp |
| D8 | Chuỗi mở bài mạnh hơn V09: thêm hai dữ kiện bằng lời, có pointer tới 6.1 (không client nào train riêng mà đạt FedAvg SFT; gộp gold SQL chỉ thêm dưới một điểm) | `OUTLINE.md`, Section 1: số của section chỉ gồm 268 trên 1,534 và hai gain | V09 không cần D8. Nếu nhận, dữ kiện về local SFT đứng ở 1.2: outline không cho nhắc BIRD ở 1.1 |

Một quyết định không bị đề xuất nào ở đây đụng tới: vế "the number of
incorrect results does not fall" ở 6.1.4 giữ là một vế, một lần
(`CLAIMS.md`, C2).

## 8. Thứ tự làm

Writer viết cả đơn vị, không vá câu qua nhiều lượt (`WRITING_PLAN.md`,
mục 1), nên các đề xuất gom theo đơn vị:

1. Loại A và B, không cần quyết định nào: 4.1, 4.3 đến 4.5, 4.6 (V25
   đến V27, V29); 6.2.4 (V42); 6.2.2 (V41); 6.3.2 (V43); 6.1.2 phần
   thứ tự (V36); 7.2 (V46); contribution 3 (V19); 1.1 đến 1.3 (V13,
   V14, V53); các sửa lẻ ở Section 2, 3, 5 (V20, V23, V24, V31).
2. Bốn mẫu lặp, nếu owner nhận làm nguyên tắc: M1, M2, M3, M4. Đây là
   thay đổi người đọc thấy rõ nhất ở Section 6.
3. Abstract và 1.1 đến 1.2 (V01 đến V12, V54): viết lại cả đơn vị, sau khi có D1 và
   D2; Abstract viết sau cùng như `WRITING_PLAN.md` quy định.
4. Các mục D còn lại theo quyết định của owner: D3 và D4 đổi mạch của
   bài; D5 đến D8 là chi tiết.

Ước lượng về độ dài: nhóm A trả lại khoảng nửa trang (ước lượng từ diff
`v2..HEAD`); M2, M3 và V36, V40, V46, V50 cắt bớt phần lặp. Chưa đo
trên bản build.

## 9. Câu minh họa

Bốn câu dưới đây chỉ cho thấy hướng giọng. Chúng không phải câu của bài
và không chuyển cho writer: writer lấy câu chữ của prompt vào văn
(`WRITING_PLAN.md`, mục 1). Số trong đó là số đã commit.

- V01 và V02: "Organizations that cannot share their databases can
  still train one Text-to-SQL model together through federated
  fine-tuning. Federated supervised fine-tuning (SFT), however, learns
  only from the reference (gold) SQL of each question: the model's own
  queries never enter the loss, although every client holds databases
  that could check them."
- V07 với D4: "FedExec-SQL also outperforms centralized SFT on the
  pooled gold SQL of all clients: execution labels computed at the
  clients add more than pooling the data does."
- V13: "After four rounds of FedAvg SFT, more than one in six
  predictions on BIRD dev (268 of 1,534) still ends in an execution
  error."
- V36 với D4: "Pooling the gold SQL of all clients at one site adds
  less than one EX point over FedAvg SFT on either benchmark;
  execution labels computed at the clients add 6.19 and 3.49."

## 10. Chưa kiểm

- Supplementary Materials, caption và chữ trong hình không được đánh
  giá, trừ các caption và hình được dẫn ở trên.
- Bốn bài CMC ngoài LESFT chỉ được đọc ở bản text từ HTML, không xem
  bản dàn trang.
- Các câu minh họa chưa qua `make lint` và `make overlap`.
- Chưa kiểm macro cho cặp số Spider của D5 có sẵn trong `generated/`
  hay không.
- Không build lại bài; không sửa file nào của `sections/`.
- Ngoài phạm vi giọng văn, ghi lại để người kiểm xem: caption của
  Fig. 1 viết "no query is executed" và hình ghi "Database not
  queried" cho FedAvg SFT, trong khi "Phải giữ" của Section 1 cấm hai
  cách nói này (prompt của Spider đọc ba row mẫu bằng SELECT). Ví dụ
  của hình là một câu hỏi BIRD, prompt của BIRD không có row mẫu
  (5.5.1), nên câu đúng với ví dụ; nó lệch câu chữ outline quy định.

</details>
