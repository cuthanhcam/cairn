---
kind: lesson
id: "01.17"
title: Hệ phương trình tuyến tính và bình phương tối thiểu
lang: vi
status: ready
description: Dùng phép khử Gauss để giải hệ hai ẩn và kiểm tra nghiệm bình phương tối thiểu qua phần dư.
---

# Hệ phương trình tuyến tính và bình phương tối thiểu

[English](README.md)

## Kết quả học tập

- Dùng phép biến đổi hàng và phần tử trụ để giải hệ hai ẩn.
- Suy dẫn hệ phương trình chuẩn từ điều kiện phần dư trực giao.
- Khớp đường thẳng, đối chiếu với thư viện và giải thích trường hợp hệ suy biến.

## Đọc và chạy bài

Ôn [phép chiếu ở 01.01](../01-linear-algebra-intuition/README.vi.md) và [phép toán ma trận ở 01.02](../02-vectors-matrices-operations/README.vi.md). Đọc [bài giải thích](docs/vi.md), dự đoán giá trị khớp ở bốn điểm rồi chạy lab từ thư mục gốc.

```shell
uv run --locked python domains/01-math-foundations/17-linear-systems/code/linear_fit.py
uv run --locked python -m pytest domains/01-math-foundations/17-linear-systems/code/test_linear_fit.py -q
```

Hai cách cho `intercept=1.5`, `slope=1.5` và mất mát bình phương trung bình `0.375`. Tổng phần dư bằng 0, và tích vô hướng với cột đặc trưng cũng bằng 0.

## Sản phẩm tham khảo

Xem [bảng nghiệm và phần dư](outputs/line-fit-reference.md) và [dữ liệu đầu vào dùng chung](code/regression-points.csv).

## Bằng chứng hoàn thành

1. Suy dẫn hai phương trình từ bốn quan sát rồi giải bằng tay. Kiểm tra hai tích vô hướng của phần dư.
2. Giải hệ có các hàng `(0, 2)` và `(1, 3)` với vế phải `(4, 8)`. Giải thích việc đổi hàng.
3. Thay đặc trưng bằng một giá trị cố định. Giải thích tổ hợp hệ số nào vẫn xác định được và tái hiện trường hợp hệ suy biến.

Tiếp tục với [01.08 Tối ưu hóa bằng gradient descent](../08-optimization/README.vi.md) và dùng nghiệm trực tiếp làm mốc đối chiếu.
