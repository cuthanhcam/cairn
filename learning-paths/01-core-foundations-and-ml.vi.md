---
kind: learning-path
id: core-foundations-and-ml
title: Nền tảng và machine learning
lang: vi
status: draft
---

# Nền tảng và machine learning

[English](01-core-foundations-and-ml.md)

Dùng [roadmap](../ROADMAP.vi.md#lộ-trình-học-đầu-tiên) để xem quan hệ tiên quyết và tiêu chí checkpoint. Học các bài đã có theo thứ tự dưới đây.

1. [00.01 Môi trường phát triển](../domains/00-setup-and-tooling/01-dev-environment/README.vi.md). Kiểm tra Git, uv và trình thông dịch Python của dự án. Dùng NumPy khi lab cần.
2. [01.01 Trực giác đại số tuyến tính](../domains/01-math-foundations/01-linear-algebra-intuition/README.vi.md). Suy dẫn phép chiếu, tự triển khai và kiểm tra phần dư.

3. [01.02 Vector, ma trận và các phép toán](../domains/01-math-foundations/02-vectors-matrices-operations/README.vi.md). Dự đoán kích thước rồi kiểm chứng một lớp dense trên cả batch.

4. [01.03 Phép biến đổi ma trận](../domains/01-math-foundations/03-matrix-transformations/README.vi.md). Dự đoán ảnh của các điểm, kiểm tra thứ tự biến đổi và liên hệ định thức với diện tích.

5. [01.04 Giải tích cho machine learning](../domains/01-math-foundations/04-calculus-for-ml/README.vi.md). Kiểm tra gradient hồi quy và so sánh hai learning rate.

6. [01.05 Quy tắc dây chuyền và vi phân tự động](../domains/01-math-foundations/05-chain-rule-and-autodiff/README.vi.md). Xây và kiểm tra lượt lan truyền ngược khi nhiều phép tính dùng chung đầu vào.

7. [01.06 Xác suất và các phân phối](../domains/01-math-foundations/06-probability-and-distributions/README.vi.md). So sánh xác suất và các moment của phân phối nhị thức với mô phỏng lặp lại.

8. [01.07 Định lý Bayes](../domains/01-math-foundations/07-bayes-theorem/README.vi.md). Tính xác suất hậu nghiệm từ tỷ lệ báo cờ của cảm biến và tỷ lệ lỗi của quần thể.

9. [01.15 Thống kê cho machine learning](../domains/01-math-foundations/15-statistics-for-ml/README.vi.md). So sánh độ rộng và độ bao phủ của khoảng tin cậy với mô hình lấy mẫu đã biết.

10. [01.17 Hệ phương trình tuyến tính và bình phương tối thiểu](../domains/01-math-foundations/17-linear-systems/README.vi.md). Khớp đường thẳng bằng phép khử và kiểm tra phần dư trực giao với cả hai cột thiết kế.

11. [01.08 Tối ưu hóa bằng gradient descent](../domains/01-math-foundations/08-optimization/README.vi.md). Đối chiếu các bước lặp với nghiệm trực tiếp và kiểm chứng đổi thang đo làm thay đổi learning rate ổn định thế nào.

12. [02.01 Machine learning là gì](../domains/02-ml-fundamentals/01-what-is-machine-learning/README.vi.md). Khớp baseline hằng số rồi đo sai số trên các tác vụ đến sau.

13. [02.02 Hồi quy tuyến tính](../domains/02-ml-fundamentals/02-linear-regression/README.vi.md). Khớp đường thẳng trên cùng tập train, kiểm tra bằng thư viện và đối chiếu hai mô hình trên tập giữ lại.

Tiếp theo là `02.03 Hồi quy logistic`. Dùng domain 20 cho các bài kiểm tra dữ liệu nhỏ song song với những lab đầu tiên của domain 02, và bổ sung [các chủ đề Toán](../domains/01-math-foundations/README.vi.md#các-bài-dự-kiến-cho-lộ-trình-đầu-tiên) khi cần.

## Checkpoint toán

Hoàn thành [checkpoint của domain 01](../domains/01-math-foundations/README.vi.md#checkpoint-toán). Chuẩn bị một phép suy dẫn, một phép kiểm tra số và các mô phỏng giải thích biến thiên do lấy mẫu và độ bao phủ của khoảng tin cậy.

## Checkpoint ML cổ điển

1. Khớp baseline hằng số và mô hình hồi quy. Kiểm tra hệ số hồi quy bằng thư viện trên cùng tập train.
2. Giải thích cách chia dữ liệu và chọn chỉ số. Báo cáo lỗi trên dữ liệu giữ lại, rồi giải thích phép đánh giá cho phép kết luận gì về khả năng khái quát và độ bất định.
3. Lưu phần đối chiếu có thể chạy lại, kiểm thử và tóm tắt đánh giá dưới dạng [bằng chứng học tập](../progress/README.md).
