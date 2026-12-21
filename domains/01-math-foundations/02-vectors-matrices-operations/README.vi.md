---
kind: lesson
id: "01.02"
title: Vector, ma trận và các phép toán
lang: vi
status: ready
description: Theo dõi kích thước ma trận, phân biệt nhân theo phần tử với nhân ma trận và tự triển khai lớp dense có broadcasting bias.
---

# Vector, ma trận và các phép toán

[English](README.md)

## Kết quả học tập

- Dự đoán kích thước đầu ra của phép toán theo phần tử, chuyển vị, nhân ma trận và một lớp xử lý cả batch.
- Triển khai phép nhân ma trận rồi cộng một bias cho mỗi đặc trưng đầu ra trên toàn bộ batch.
- Dùng định thức và nghịch đảo của ma trận 2 × 2 đơn giản để giải thích khi nào có thể đảo ngược một phép biến đổi.

## Đọc và chạy bài

Ôn lại tích vô hướng và ví dụ ma trận–vector ở [01.01](../01-linear-algebra-intuition/README.vi.md). Đọc [bài giải thích và ví dụ](docs/vi.md), rồi dự đoán từng kích thước trước khi chạy lab.

Từ thư mục gốc của repo:

```shell
uv run --locked python domains/01-math-foundations/02-vectors-matrices-operations/code/matrices.py
uv run --locked python -m pytest domains/01-math-foundations/02-vectors-matrices-operations/code/test_matrices.py -q
uv run --no-project --python 3.15 --with numpy==2.5.5 python domains/01-math-foundations/02-vectors-matrices-operations/code/compare_numpy.py
```

Ví dụ lớp dense cho `((2.0, 0.0), (1.0, 1.0))` với kích thước `(2, 2)`. Lab chính dùng thư viện chuẩn Python. Lệnh cuối chạy phần đối chiếu với thư viện trong môi trường riêng.

## Sản phẩm tham khảo

Sau khi tự tính một hàng, dùng [bảng đối chiếu từng bước của lớp dense](outputs/dense-layer-trace.md) để kiểm tra các mảng trung gian.

## Bằng chứng hoàn thành

1. Tính tay một phần tử của tích theo phần tử và vị trí tương ứng trong tích ma trận. Giải thích vì sao chúng khác nhau.
2. Suy ra kích thước đầu ra của lớp dense và tính tay hàng đầu. Đổi bias thứ hai từ `-5` thành `-3`, dự đoán ô nào thay đổi rồi chạy kiểm chứng.
3. Tạo ma trận có hai hàng tỷ lệ với nhau. Giải thích vì sao không thể tính nghịch đảo và so với ví dụ khả nghịch.

Ghi lại kích thước dự đoán, lệnh, kết quả quan sát và lời giải thích cho một trường hợp sai dự đoán hoặc bị từ chối. Tiếp tục với [01.03 Phép biến đổi ma trận](../03-matrix-transformations/README.vi.md).
