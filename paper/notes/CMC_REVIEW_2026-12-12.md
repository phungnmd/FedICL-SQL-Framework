# FedExec-SQL trước khi gửi CMC

Đánh giá bản 22 trang ngày 12/12/2026, nội dung manuscript đến
`51557c7`. Kết quả trong repo `fedicl-sql` đến `0fcb9856`, queue tại
`f9a12458`. Đây là đề xuất nghiên cứu, chưa đổi method hoặc lịch chạy.

**Giữ trọng tâm ở cách các client dùng database riêng để cùng cải thiện
một global model.** RQ1 đã có gain trên BIRD dev trung bình ba seed
(+5.02 điểm EX) và Spider test (+3.49). Câu hỏi quan trọng nhất còn mở
là khi từng tổ chức cũng có thể tự tạo preference pair, việc học chung
mang lại bao nhiêu. Pilot 69 client giúp xác định giới hạn của lịch train.

## Phần nào đã có bằng chứng?

| Vấn đề trong review | Hiện có | Việc đáng làm |
|---|---|---|
| Novelty, §1 và §2.5 | §2.4 đã ghi nguồn cho vòng lặp preference tại một site. Bảng 1 phân biệt nguồn supervision của các phương pháp federated. | Làm rõ cách các client dùng cùng global model để sinh SQL và làm reference, tự xác minh tại chỗ rồi chỉ gửi adapter và số lượng. Gắn đóng góp này với đối chứng ở Bảng 7. |
| Giá trị của federation, RQ4 | Sau cùng warm-up, hai preference round federated so với pooled chênh +0.65 trên BIRD dev và −0.75 trên Spider test. | Row 64 so global model với trung bình, khoảng EX và local model tốt nhất trên BIRD dev. Local model dùng local warm-up nên phép so bao gồm cả hai giai đoạn. Muốn tách riêng aggregation ở preference stage phải giữ nguyên warm-up. |
| Heterogeneity, RQ2 | BIRD dev, seed 0, FedAvg SFT R4 đạt 42.50 ở IID và 42.57 ở α = 0.1 với 5 client. | Nêu mức skew quan sát được. Tỷ lệ hard và extra-hard mỗi client là 40–43% ở IID và 25–58% ở α = 0.1. Kết quả hỗ trợ gain qua nhiều partition. Chưa có bằng chứng method khắc phục client drift. |
| Robustness theo database | Extended §S6 đã có bootstrap theo database. Khi ghép prediction R4 theo database, FedExec-SQL thắng 10, hòa 1, thua 0 trên BIRD dev ở từng seed 0, 1, 2. | Ưu tiên đưa số database thắng/hòa vào RQ1. Nếu dùng cả ba seed, thêm số đếm từng seed vào phần sinh bảng trước khi viết. |
| Execution filter | Đã chạy, [kết quả mục 14](../manuscript/generated/results.md). Trên Spider test, FedAvg SFT có retry đạt 78.25 so với FedExec-SQL greedy 78.20. Khi cả hai cùng có retry, gain là +3.85 trên BIRD dev và +1.44 trên Spider test, seed 0. | Đề xuất thêm đối chứng cùng decoding vào extended results, giữ greedy làm chính. Việc đưa vào bài còn chờ quyết định. |
| Lỗi SQL và warm-up, §4.8 | Extended §S5 cho thấy lỗi gắn column sai table hoặc alias giảm từ 220 xuống 91 trên BIRD dev và 153 xuống 46 trên Spider test. Trong 268 lỗi execution của FedAvg SFT trên BIRD dev, 75 chuyển thành đúng, 107 chạy được nhưng sai, 86 vẫn lỗi. | Dùng chuyển đổi loại lỗi để giải thích gain. Bảng 3 đã cho thấy warm-up tăng TS 3.20–5.11 điểm trên Spider dev và các biến thể dù EX Spider test chỉ tăng 0.18. |
| Ablation và cosine | Ở R3, FedDPO có cosine 0.34 trên cả hai benchmark, cao hơn 0.31 và 0.27 của FedExec-SQL. Bảng 7 thay pairs và reference cùng lúc. | Dùng cosine để mô tả hướng update. Giới hạn kết luận về renewal ở hiệu ứng chung của hai thay đổi. |
| Protocol và baseline | Warm-up chọn trên Spider dev, đã xem Spider test qua các round. Lorar đang để ngoài kế hoạch. | Ghi rõ split dùng chọn setting, giữ BIRD dev làm kết quả chính. Chưa cần thêm baseline trước khi đọc các đối chứng đang chờ. |

## Điều thay đổi sau hai round SFT ở 69 client

FedAvg SFT đạt 31.03% trên BIRD dev, thấp hơn 10.37 điểm so với 5
client IID. Cùng một local epoch, median số bước/client giảm từ 106
xuống 8. Kết quả đo hiệu quả trong một lịch train cụ thể. Mỗi client
cũng chỉ còn một database, nên chưa tách được tác động của số bước và
độ đa dạng schema. Xem [phân tích 69 client](RQ2_69_CLIENTS.md).

- **R3 sau warm-up.** Đọc mức tiến bộ so với 31.03 và số câu tạo được
  pair tại từng client. Nếu muốn dùng pilot để kết luận về gain tại R3,
  cần thêm FedAvg SFT R3 từ cùng checkpoint. Đối chứng này chưa vào queue.
- **R1 từ base.** So với SFT R1 ở 30.12. Hai nhánh preference của pilot
  có tổng số round khác nhau. Chưa dùng chênh lệch giữa chúng để chọn
  adaptive warm-up.
- **Quyết định về bài.** Giữ 5 client làm setup chính. Tại α = 0.5,
  gain của 5 và 10 client là 2.74 và 5.08 điểm ở R3, nhưng là 4.57 và
  5.28 ở R4. Đọc cả EX tuyệt đối và gain ở cùng round trước khi nâng
  client scaling thành đóng góp chính. Chờ preference rồi mới quyết định
  về row 65.

## Pipeline và thứ tự xử lý

Theo [kế hoạch GPU](PIPELINE_NEXT.md) và `queues/active.toml`, các block
còn việc theo thứ tự ưu tiên trên một GPU như sau.

| Row | Mục tiêu | Cách đọc |
|---|---|---|
| 68 | Pilot 69 client, còn hai nhánh preference | Đọc cả EX và độ phủ pair. Hai SFT round đã có kết quả. |
| 63 | Bảng 4, R14, 5/10 client mỗi round | So hai method trên cùng danh sách client từng round. So thêm với 10/10 để mô tả mức giảm. |
| 65 | Bảng 4, R16, 20 client | Đang active, không có điều kiện chờ. Cần chốt trước khi worker đi hết row 63 nếu muốn giữ quyền quyết định sau pilot. |
| 64 | Bảng 7, R15, local preference | Có giá trị trực tiếp cho RQ4. Nếu chưa chốt 65 khi xong 63, đề xuất ưu tiên 64 để dùng thời gian GPU cho đối chứng này. |

**Chi tiết cần giữ khi đọc row 63.** Với seed 0, lịch 4 round chọn
9/10 client ít nhất một lần. Client 1 (320 câu, 3 database) vắng cả
bốn round. Client 4 và 7 chỉ tham gia sau warm-up. Hai method dùng cùng
lịch nhờ `participation-offset 2`. Đây là phép so hợp lệ giữa hai
method. Chênh lệch với 10/10 còn bao gồm khác biệt về dữ liệu đã thấy.
Đối chiếu danh sách thực tế trong round records khi có kết quả.

## Việc không cần thêm GPU

1. Chuẩn bị số liệu theo database, lỗi SQL và filter từ
   [kết quả đã commit](../manuscript/generated/results.md). Đối chiếu
   [giới hạn claim](../manuscript/CLAIMS.md) và
   [outline](../manuscript/OUTLINE.md) trước khi sửa bài.
2. Khi chốt R14–R16, xử lý các ô chờ ở Bảng 4 và 7, đồng bộ Abstract,
   §4.2, §4.6–4.8 và Conclusion với phạm vi thực nghiệm thực tế. Rà
   độ dày Bảng 1, hai hàng trung bình Bảng 2, Bảng 7 và khoảng trắng
   trước Algorithm 1. Giữ Hình 1–3.
3. Hoàn thiện tác giả, funding, contributions, data availability, conflicts
   và kiểm tra disclosure. Đồng bộ bản extended công bố với bản build cuối,
   gồm SFT R5 trên BIRD dev và tham chiếu section. Bản trong repo code
   ngày 09/12 còn theo cấu trúc cũ.

[Rebuttal notes](REBUTTAL_NOTES.md) lưu lịch sử các câu hỏi C1, C28,
R3, R13 và R16. Dùng queue hiện hành để xác định việc còn chờ, vì trạng
thái thí nghiệm trong tài liệu đó thuộc bản cũ.
