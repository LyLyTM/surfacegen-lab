# surfacegen-lab

Kiểm toán exact-Fraction abstract arXiv:2612.46196 — *SurfaceGen:
Surface-by-Surface Lens Design and Continuation with Ray-Tracing
Feedback* (Yanghan Zhou, Weijian Hu, Xiaolong Qian, Yao Gao, Kaiwei
Wang, nộp 29/12/2026). Chỉ đọc abstract, không tái lập thí nghiệm gốc.

SurfaceGen thiết kế thấu kính từng bề mặt: Transformer điều kiện hóa
theo trạng thái dự đoán khoảng cách, độ cong và vật liệu của bề mặt
tiếp theo từ thông số mục tiêu, lịch sử prescription và trạng thái
quang học ray-trace hiện tại; lookahead đầu cuối hoàn thiện tạm toàn
bộ thấu kính để chấm bề mặt ứng viên, tìm kiếm cục bộ đa neo tinh
chỉnh tham số hứa hẹn. So với mô hình chỉ dùng lịch sử, phản hồi
trạng thái quang học giảm bán kính spot RMS đa sắc trung vị 23,9% và
nâng tỉ lệ continuation hợp lệ từ 27% lên 73% ở nhiễu độ cong 0,5σ,
từ 2% lên 35% ở 1,0σ. Giảm 20% tổng chiều dài track cho phép vẫn giữ
85% hợp lệ vật lý. Trên 100 specification kiểm tra: thành công 96%,
RMS trung vị 10,12 µm, được nói là vượt rõ LensNet và DeepLens;
ablation và data-scaling xác nhận đóng góp từng module. Abstract
không nêu điểm số của LensNet/DeepLens, mẫu số của các tỉ lệ
continuation, định nghĩa thành công/hợp lệ, khẩu độ F, dải bước
sóng, điểm trường, hay số liệu ablation/data-scaling.

## Phát hiện

- **Nhiễu 0,5σ: 27% → 73% là hoán đổi đúng phần hợp lệ/không hợp
  lệ**: tỉ lệ hợp lệ mới bằng đúng tỉ lệ không hợp lệ cũ (73 =
  100 − 27), gain +46 điểm, gấp 73/27 ≈ 2,70 lần, cắt 46/73 ≈
  63,01% thất bại. Ở 1,0σ, 2% → 35% là +33 điểm, gấp 17,5 lần nhưng
  chỉ cắt 33/98 ≈ 33,67% thất bại và **65% vẫn không hợp lệ** —
  đa số vẫn hỏng ở nhiễu gấp đôi.
- **Gain điểm phần trăm co lại trong khi bội số phình ra**: nhân đôi
  σ, gain tuyệt đối giảm 46 → 33 điểm nhưng bội số tăng 2,70 →
  17,50 lần vì nền sụp về 2%. Đọc theo điểm thì phản hồi yếu đi khi
  nhiễu lớn, đọc theo bội số thì mạnh lên; cả hai đều đúng trên cùng
  số liệu. SurfaceGen giữ 35/73 ≈ 47,95% tỉ lệ hợp lệ khi σ nhân
  đôi, mô hình lịch sử chỉ giữ 2/27 ≈ 7,41% — nhưng điểm tuyệt đối
  mất đi của SurfaceGen (38 điểm) lớn hơn của nền (25 điểm).
- **23,9% và 10,12 µm có thể không cùng tập kiểm tra**: câu giảm
  23,9% so với mô hình lịch sử, câu 10,12 µm gắn với 100
  specification. Nếu cùng một trung vị thì trung vị nền là
  10120/761 ≈ 13,30 µm, tiết kiệm tuyệt đối ≈ 3,18 µm; abstract
  không khẳng định cùng tập nên con số nền này là hàm ý có điều
  kiện, không phải số đã báo cáo.
- **96/100 là đúng 4 ca hỏng, độ phân giải 1 điểm**: SE binomial đồ
  chơi ≈ 1,96 điểm nên 96% tương thích với tỉ lệ thật quanh
  92–100% ở mức ±2SE thô. Trung vị 10,12 µm che đuôi: nửa số
  specification có RMS trên 10,12 µm, trung bình không bị chặn bởi
  trung vị, và abstract không nói trung vị tính trên mọi ca hay chỉ
  ca thành công, cũng không định nghĩa ngưỡng thành công.
- **85% hợp lệ sau khi rút 20% chiều dài không có nền cùng metric**:
  abstract không cho tỉ lệ hợp lệ ở chiều dài đầy đủ, nên không tính
  được độ dốc đánh đổi. Đồ chơi: nền 100% → mất 0,75 điểm hợp lệ
  cho mỗi 1% chiều dài cắt; nền 96% (mượn tỉ lệ thành công, khác
  metric) → 0,55 điểm/%; nền 85% → không mất gì. Ba metric khác
  nhau trong abstract — thành công 96%, hợp lệ vật lý 85%,
  continuation hợp lệ 73/35% — không so trực tiếp được.
- **10,12 µm tuyệt đối chưa nói chất lượng quang học**: không khẩu
  độ F, bước sóng hay kích thước pixel trong abstract. So đồ chơi
  với bán kính Airy 1,22λF/# tại λ = 0,55 µm: trung vị bằng
  5060/671 ≈ 7,54 lần Airy ở F/2, ≈ 3,77 lần ở F/4 và 1265/671 ≈
  1,89 lần ở F/8 — cùng một con số 10,12 µm đọc rất khác tùy hệ
  quang không được nêu.
- **Khẳng định chính không có số đối chứng**: "vượt rõ LensNet và
  DeepLens" không kèm bất kỳ điểm số nào của hai baseline; ablation
  "xác nhận đóng góp từng module" và data-scaling "gain nhất quán"
  cũng không số, nên không tách được phản hồi ray-tracing, lookahead
  đầu cuối và tìm kiếm đa neo đóng góp bao nhiêu, cũng không biết
  chi phí ray-tracing mỗi thiết kế.

## Chạy

```bash
python3 benchmark.py
python3 -m unittest test_surfacegen_lab -v
```

Thư viện chuẩn thuần, số học exact `Fraction`.

---

*English summary: exact-Fraction audit of the SurfaceGen abstract
(arXiv:2612.46196). The 0.5σ continuation gain 27%→73% exactly swaps
the valid/invalid shares (+46 pp, 2.70x, 63.01% of failures cut),
while at 1.0σ the 2%→35% gain is 17.5x yet leaves 65% invalid;
doubling σ shrinks the pp gain (46→33) while inflating the multiple
(2.70→17.50). The 23.9% median-RMS reduction and the 10.12 µm median
may not share a test set (same-set implication: 13.30 µm baseline).
96/100 success is 4 failures at 1 pp resolution; the 85% validity
after a 20% track cut has no same-metric baseline; 10.12 µm spans
7.54x/3.77x/1.89x the toy Airy radius at F/2, F/4, F/8; and the
LensNet/DeepLens comparison carries no baseline numbers at all.*
