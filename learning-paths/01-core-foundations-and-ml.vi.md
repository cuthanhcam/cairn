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

Tiếp theo là `01.06 Xác suất và các phân phối`. Lộ trình sau đó sẽ dùng domain 20 cho các bài kiểm tra dữ liệu nhỏ và domain 02 cho baseline hồi quy và phân loại.

Checkpoint đầu tiên gồm một phép suy dẫn đúng, phần triển khai có kiểm thử và đánh giá trên dữ liệu giữ lại kèm giải thích độ bất định.
