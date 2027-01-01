---
kind: domain
id: "01"
title: Nền tảng toán học
lang: vi
status: draft
---

# Nền tảng toán học

[English](README.md)

Xây nền toán để giải thích, triển khai và đánh giá các phương pháp machine learning. Phạm vi dự kiến gồm đại số tuyến tính, giải tích, xác suất, thống kê, tối ưu hóa và phương pháp số. Xem [bản đồ kiến thức](../../docs/learning-overview.vi.md#01-nền-tảng-toán-học) để tra các cụm bài.

## Bài học đã có

| ID | Bài học | Kết quả cần đạt |
| --- | --- | --- |
| 01.01 | [Trực giác đại số tuyến tính](01-linear-algebra-intuition/README.vi.md) | Suy dẫn và triển khai phép chiếu, kiểm tra phần dư và diễn giải phép biến đổi ma trận–vector. |
| 01.02 | [Vector, ma trận và các phép toán](02-vectors-matrices-operations/README.vi.md) | Dự đoán kích thước và triển khai lớp dense xử lý batch với broadcasting bias. |
| 01.03 | [Phép biến đổi ma trận](03-matrix-transformations/README.vi.md) | Ghép các phép biến đổi và giải thích diện tích, hướng cùng vector riêng. |
| 01.04 | [Giải tích cho machine learning](04-calculus-for-ml/README.vi.md) | Suy dẫn và kiểm tra gradient hồi quy, rồi kiểm chứng ảnh hưởng của kích thước bước. |
| 01.05 | [Quy tắc dây chuyền và vi phân tự động](05-chain-rule-and-autodiff/README.vi.md) | Theo dõi các đường gradient dùng chung và triển khai lượt lan truyền ngược vô hướng. |
| 01.06 | [Xác suất và các phân phối](06-probability-and-distributions/README.vi.md) | Suy dẫn phân phối nhị thức và giải thích biến thiên do lấy mẫu bằng mô phỏng lặp lại. |
| 01.07 | [Định lý Bayes](07-bayes-theorem/README.vi.md) | Suy dẫn xác suất hậu nghiệm và kiểm chứng ảnh hưởng của tỷ lệ nền. |
| 01.08 | [Tối ưu hóa bằng gradient descent](08-optimization/README.vi.md) | Đối chiếu nghiệm lặp với nghiệm trực tiếp và giải thích đổi thang đo ảnh hưởng đến kích thước bước thế nào. |
| 01.15 | [Thống kê cho machine learning](15-statistics-for-ml/README.vi.md) | Đo biến thiên mẫu và giải thích độ bao phủ của khoảng tin cậy cho trung bình. |
| 01.17 | [Hệ phương trình tuyến tính và bình phương tối thiểu](17-linear-systems/README.vi.md) | Khớp đường thẳng bằng phép khử và kiểm tra phần dư trực giao với các cột thiết kế. |

Bắt đầu sau khi xác minh [môi trường phát triển](../00-setup-and-tooling/01-dev-environment/README.vi.md).

## Các bài dự kiến cho lộ trình đầu tiên

Theo [lộ trình học đầu tiên](../../learning-paths/01-core-foundations-and-ml.vi.md) để chuyển sang ML cổ điển. Bổ sung những chủ đề nền tảng dưới đây khi lab cần. Mã bài giữ nguyên khi thứ tự học thay đổi.

| Khi nào | Mã bài và chủ đề | Năng lực cần đạt |
| --- | --- | --- |
| Khi lab sau cần | 01.16 Phương pháp lấy mẫu, 01.13 Ổn định số, 01.09 Lý thuyết thông tin, 01.10 Giảm chiều, 01.11 Phân rã giá trị kỳ dị | Mở rộng kiến thức nền với phương pháp Monte Carlo, chẩn đoán sai số số học, diễn giải cross-entropy hoặc giải thích PCA và xấp xỉ hạng thấp. |

## Checkpoint toán

1. Suy dẫn phép chiếu trực giao cho một cặp vector mới và kiểm tra phần dư vuông góc với hướng chiếu.
2. Suy dẫn gradient của bài toán hồi quy, kiểm tra bằng tính toán số tại bộ tham số mới và đối chiếu nghiệm lặp với nghiệm trực tiếp. Giải thích tác động của kích thước bước khi đổi thang đo đặc trưng.
3. So sánh các mẫu lặp lại từ một mô hình xác suất rời rạc với kỳ vọng lý thuyết. Ghi lại giả định, cỡ mẫu, seed và mức biến thiên quan sát được.
4. So sánh độ rộng và độ bao phủ của khoảng tin cậy với hai cỡ mẫu. Giải thích tỷ lệ bao phủ mô tả điều gì.

Ghi lại phép suy dẫn và kết quả kiểm tra dưới dạng [bằng chứng học tập](../../progress/README.md). [Checkpoint ML cổ điển](../../learning-paths/01-core-foundations-and-ml.vi.md#checkpoint-ml-cổ-điển) áp dụng các nền tảng này vào đánh giá trên dữ liệu giữ lại.
