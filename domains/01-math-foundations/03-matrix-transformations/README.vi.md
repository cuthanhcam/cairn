---
kind: lesson
id: "01.03"
title: Phép biến đổi ma trận
lang: vi
status: ready
description: Dự đoán cách ma trận biến đổi không gian, ghép các phép biến đổi và liên hệ định thức với trị riêng, vector riêng.
---

# Phép biến đổi ma trận

[English](README.md)

## Kết quả học tập

- Đọc một phép biến đổi 2D qua ảnh của các vector cơ sở, rồi áp dụng phép quay, co giãn, trượt và phản xạ.
- Dự đoán thứ tự hợp thành và dùng định thức để giải thích diện tích, hướng và trường hợp hình bị ép xuống ít chiều hơn.
- Suy ra trị riêng của ma trận nhỏ, kiểm tra vector riêng và giải thích khi nào có cơ sở gồm các vector riêng.

## Đọc và chạy bài

Ôn lại phép nhân và định thức ở [01.02](../02-vectors-matrices-operations/README.vi.md). Sau đó đọc [bài giải thích có ví dụ tính tay](docs/vi.md) và dự đoán mỗi phép biến đổi sẽ đưa điểm `(2, 1)` đến đâu.

Từ thư mục gốc của repo:

```shell
uv run --locked python domains/01-math-foundations/03-matrix-transformations/code/transformations.py
uv run --locked python -m pytest domains/01-math-foundations/03-matrix-transformations/code/test_transformations.py -q
uv run --no-project --python 3.15 --with numpy==2.5.5 python domains/01-math-foundations/03-matrix-transformations/code/compare_numpy.py
```

Lab co giãn `(2, 1)` theo hệ số 3 trên trục x và 2 trên trục y, rồi quay 90° ngược chiều kim đồng hồ. Co giãn trước cho kết quả xấp xỉ `(-2, 6)`. Quay trước cho `(-3, 4)`. Định thức của phép hợp thành là `6`. Bước cuối đối chiếu các phép biến đổi và trị riêng với NumPy trong môi trường riêng.

## Sản phẩm tham khảo

Sau khi tự dự đoán, hãy đối chiếu với [kết quả mẫu khi biến đổi hình vuông đơn vị](outputs/transformed-unit-square.md).

## Bằng chứng hoàn thành

1. Vẽ hoặc liệt kê ảnh của hai vector cơ sở sau khi co giãn rồi quay. Dựng lại ma trận từ hai cột đó và dùng nó để dự đoán ảnh của `(2, 1)`.
2. Giải thích vì sao đảo thứ tự cho kết quả khác. Tính diện tích và hướng của hình vuông đơn vị sau biến đổi. Dự đoán điều gì xảy ra khi hệ số co giãn theo x bằng không.
3. Với ma trận tam giác trong bài, suy ra hai trị riêng và kiểm tra một vector riêng khác không cho mỗi trị bằng `Av = λv`. Giải thích vì sao phép quay 90° trong mặt phẳng không có vector riêng thực.

Ghi lại dự đoán, lệnh và kết quả. Tiếp tục với [01.04 Giải tích cho machine learning](../04-calculus-for-ml/README.vi.md).
