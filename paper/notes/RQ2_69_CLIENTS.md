# RQ2 với 69 client, mỗi client giữ một database

12/12/2026, sau hai round FedAvg SFT. Chưa có EX của hai nhánh preference.

**Giữ pilot để trả lời một câu hỏi cụ thể.** Khi mỗi tổ chức chỉ có một
database và được trao đổi model với server ít lần, dùng một round để học
từ execution có hiệu quả hơn dùng round đó để tiếp tục SFT không?
Đây là trường hợp biên của RQ2. Bằng chứng hiện tại cho thấy SFT tiến
chậm trong hai round đầu. Còn thiếu đối chứng để kết luận về FedExec-SQL.

## Đọc kết quả ở cùng ngân sách

BIRD train có 9.428 câu trên 69 database. Mỗi round SFT dùng toàn bộ
client, một local epoch, 16 ví dụ mỗi optimizer update. EX (%) trên
BIRD dev, 1.534 câu, Qwen2.5-Coder-1.5B-Instruct, training seed 0,
split seed 42. Base đạt 29.47%.

| Partition | SFT R1 | SFT R2 | SFT R3 | 2 SFT + 1 preference | Gain tại R3 |
|---|---:|---:|---:|---:|---:|
| 5 client, α = 0.1 | 38.85 | 42.70 | 43.68 | 46.22 | +2.54 |
| 5 client, IID | 38.46 | 41.40 | 42.76 | 46.41 | +3.65 |
| 5 client, α = 0.5 | 38.59 | 42.96 | 44.46 | 47.20 | +2.74 |
| 10 client, α = 0.5 | 34.68 | 39.90 | 40.68 | 45.76 | +5.08 |
| 69 client, một database mỗi client | 30.12 | 31.03 | Chưa chạy | Chờ kết quả | Chưa xác định |

Ở 5 và 10 client cùng α = 0.5, gain tăng từ 2.74 lên 5.08 điểm tại
R3, nhưng tại R4 chỉ tăng từ 4.57 lên 5.28. Cần đọc cả mốc cuối của
bài trước khi kết luận lợi thế tăng theo số client. Tách hàng 69 client
khỏi dãy α = 0.5 vì cách phân chia đã đổi.

Cùng số round và local epoch cho biết mỗi phương pháp đạt gì trong lịch
train của bài. Khi tăng số client, số database và số bước mỗi client đều
thay đổi. Muốn biết thêm local training có khôi phục EX không, cần một
đối chứng trên chính split 69 client. Tăng epoch làm tăng số lần đọc
dữ liệu, tăng round còn làm tăng số lần trao đổi. Riêng tổng upload
adapter mỗi round SFT đã tăng từ 0.37 GB ở 5 client lên 5.10 GB ở 69.

## Một local epoch có hợp lý khi client nhỏ?

**Có, nếu câu hỏi là model học được bao nhiêu sau ít lần trao đổi.**
Điểm cần kiểm tra ở pilot là FedAvg SFT còn cải thiện bao nhiêu nếu
tiếp tục train. EX 31.03% sau hai round chưa cho biết mức hội tụ.

| Nghiên cứu | Client tham gia mỗi round | Local training mỗi lần tham gia | Số lần cập nhật global model |
|---|---:|---:|---:|
| [FL4SP, phần thiết lập thí nghiệm](https://aclanthology.org/2023.acl-long.678.pdf#page=12) | 8/8 | 6 epoch cho ATIS và Advising, 12 cho 6 client còn lại | 60 |
| [OpenFedLLM, FedDPO, §4.1 và §4.7](https://arxiv.org/pdf/2402.06954#page=8) | 2/5 | 10 step | 100 |
| [FedIT, §4.1](https://arxiv.org/pdf/2305.05644#page=9) | 5/100 | 1 epoch, batch size 32 | 20 |
| [FedPETuning, cross-device, §4.7](https://arxiv.org/pdf/2212.10025#page=9) | 10/1.000 | 1 epoch | 100 |
| Pilot 69 client, phần SFT đã đo | 69/69 | 1 epoch, effective batch size 16 | 2 |

FedIT chia Dolly-15k cho 100 client, gần quy mô trung bình 137 câu/client
của pilot. FedIT có 20 × 5 = 100 lượt client train, trung bình một lượt
mỗi client. FedPETuning cũng trung bình một lượt. Pilot đã có 138 lượt,
hai lượt mỗi client, nhưng server mới cập nhật model hai lần. Cần phân
biệt lượng dữ liệu mỗi client xử lý với số lần client nhận được kết quả
học chung từ round trước.

FL4SP gần nhất về bài toán và dùng lịch dài hơn nhiều. Tăng local epoch
là một giả thuyết cần thử riêng. [FedPETuning, §4.6](https://arxiv.org/pdf/2212.10025#page=8)
ghi nhận FedLR và FedAP giảm điểm trên RTE khi tăng epoch với ít dữ liệu.

## Số bước và độ lớn của update

| FedAvg SFT | Tổng bước mỗi round | Median bước/client | Bước/client có trọng số | Norm global update R1 | R2 |
|---|---:|---:|---:|---:|---:|
| 5 client, α = 0.1 | 591 | 126 | 137.9 | 4.43 | 3.21 |
| 5 client, IID | 591 | 106 | 124.7 | 4.16 | 3.00 |
| 69 client | 622 | 8 | 12.5 | 1.21 | 0.59 |

Ở 69 client, mỗi client có 6 đến 474 câu. Các client cùng xuất phát từ
một adapter, cập nhật riêng rồi mới lấy trung bình. Vì vậy 622 bước phân
tán không có tác dụng như 622 bước nối tiếp. Số bước có trọng số còn
khoảng 1/11 so với 5 client α = 0.1, trong khi norm của global update
còn 27% ở R1 và 18% ở R2. Mean pairwise cosine ở R1 là 0.339 so với
0.223. Giả thuyết đáng kiểm tra là mỗi client đi được quá ít bước trước
khi lấy trung bình. Chưa tách được ảnh hưởng của số bước và độ đa dạng
schema tại mỗi client.

### Chi phí nếu thay đổi số bước SFT

Với 69 client, 42 client có dưới 10 bước mỗi round. Các phương án dưới
đây tính theo split hiện có. Chỉ hàng đầu đã chạy.

| Lịch local | Tổng optimizer update/round | So với hiện tại |
|---|---:|---:|
| 1 epoch | 622 | 1.00× |
| Đúng 10 bước/client | 690 | 1.11× |
| Hết 1 epoch và thêm bước nếu chưa đủ 10 | 801 | 1.29× |
| Đúng 30 bước/client | 2.070 | 3.33× |
| Đúng 100 bước/client | 6.900 | 11.09× |

Cố định 10 bước sẽ bỏ bớt ví dụ ở 21 client có hơn 10 bước. Đặt tối
thiểu 10 bước giữ đủ dữ liệu nhưng buộc client nhỏ nhất lặp lại 6 câu
nhiều lần. Chưa có lý do chọn 100 bước làm chuẩn. Các tỷ lệ trên đo
số update, thời gian GPU còn phụ thuộc độ dài chuỗi và chi phí nạp model.

## Hai kết quả cần đọc tiếp

1. **Sau warm-up** (`bird_iid69_k2/round_1`, tổng 3 round). So với
   31.03% để đo tiến bộ sau một preference round. Nếu mức phục hồi đáng
   kể, đề xuất bổ sung **FedAvg SFT R3** từ cùng checkpoint R2 để đo
   lợi thế của preference training ở cùng số round.
   So EX, số câu chỉ một bên đúng và execution errors. Nếu gain lớn,
   kiểm tra nó còn giữ ở R4 trước khi đưa 69 client vào Bảng 4.
2. **Từ base** (`bird_iid69_k0/round_1`, tổng 1 round). So với SFT R1
   30.12%. So thêm với nhánh sau warm-up để biết hai round SFT đầu mua
   được gì khi cùng thực hiện một preference round. Để chọn lịch warm-up
   ở cùng ngân sách, cần so hai lịch ở cùng tổng số round.

Warm-up tăng 1.56 điểm EX, từ 452 lên 476 câu đúng. Trong đó 83 câu
chuyển từ sai sang đúng và 59 câu chuyển ngược lại. Execution errors
giảm từ 646 xuống 555. Hai điểm EX gần nhau vẫn có thể đi kèm nguồn
pair khác nhau. Trên **BIRD train**, so số câu có cả hai nhãn, số câu
không có sample đúng, số client không có pair và phân bố số pair/client
ở hai nhánh. Chỉ dùng thống kê tổng hợp tại client. EX trên dev đo
chất lượng model sau train.

**Định hướng cho bài.** Giữ 5 và 10 client cùng thí nghiệm partial
participation làm trọng tâm RQ2. Trước mắt dùng 69 client để chẩn đoán.
Chỉ cân nhắc đưa vào Bảng 4 khi có so sánh cùng số round ở mốc cuối
của bài. Báo cả EX tuyệt đối và gain. Nếu muốn kết luận về scalability
ngoài lịch train đã chọn, cần kiểm tra độ nhạy với local training hoặc
số round, vì baseline có thể còn đang học. Chưa đổi method hay thêm run.

**Row 65 đã park** (`cd071d2b`) đến khi có kết quả preference của pilot. Với 20 client
α = 0.5, 180 đến 940 câu/client tương ứng 12 đến 59 bước, median 28
theo cách tính làm tròn lên từng client. Đây là dự kiến từ split.
Nếu khảo sát cùng training recipe ở 5, 10 và 20 client, giữ một local
epoch cho cả ba. Tăng riêng epoch ở 20 client sẽ thay đổi đồng thời
quy mô federation và lượng dữ liệu mỗi client đọc.

## Nguồn và cách tính

- Repo `fedicl-sql` tại `0fcb9856`. Training và evaluation 69 client
  lần lượt là `098acf73` và `359326ac` ở R1, `e3d89758` và `0fcb9856`
  ở R2. Ghép prediction trong `experiments/eval_arms/results/` theo
  `(db_id, row_id)`, so cột `ex` của `zs_bird_ddl` và
  `fedavg_bird_ddl_iid69_r2`. Các mốc 5 và 10 client có trong
  [bảng kết quả, mục 4 và 6](../manuscript/generated/results.md).
- Từ `experiments/federated/results/*/metrics.json`, dùng trọng số
  FedAvg để tính trung bình số bước. Với `v_i = weight_i × delta_norm_i`,
  bình phương norm của global update là tổng `v_i²` cộng hai lần tổng
  `v_i × v_j × cosine_ij` trên mọi cặp `i < j` trong
  `aggregation.delta_stats`. Norm đo thay đổi của các factor LoRA.
- Số bước dự kiến lấy từ cột `questions` trong `clients.csv` của
  `federated/iid/k69` và `federated/alpha_0.5/k20` trên BIRD train.
  Với client có `n` câu, tính `ceil(n / 16)` cho một epoch và
  `max(10, ceil(n / 16))` cho phương án tối thiểu 10 bước, rồi cộng
  qua các client.
