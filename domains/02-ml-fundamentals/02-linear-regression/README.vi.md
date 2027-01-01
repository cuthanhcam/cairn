---
kind: lesson
id: "02.02"
title: Hồi quy tuyến tính
lang: vi
status: ready
description: Khớp đường thẳng từ các tác vụ train rồi đối chiếu với baseline hằng số trên cùng tập giữ lại.
---

# Hồi quy tuyến tính

[English](README.md)

## Kết quả học tập

- Suy dẫn hệ số chặn và hệ số góc bằng cách trừ trung bình đặc trưng và mục tiêu trên tập train.
- Kiểm tra nghiệm tự triển khai bằng hàm hồi quy trong thư viện chuẩn Python.
- So sánh MAE và RMSE trên tập giữ lại, xem một phần dư và nhận ra trường hợp ngoại suy.

## Đọc và chạy bài

Ôn [cách chia tập ở 02.01](../01-what-is-machine-learning/README.vi.md) và [hệ phương trình chuẩn ở 01.17](../../01-math-foundations/17-linear-systems/README.vi.md). Đọc [ví dụ có tính toán](docs/vi.md), dùng các hệ số dự đoán thời gian của tác vụ 9 rồi chạy lab từ thư mục gốc.

```shell
uv run --locked python domains/02-ml-fundamentals/02-linear-regression/code/runtime_regression.py
uv run --locked python -m pytest domains/02-ml-fundamentals/02-linear-regression/code/test_runtime_regression.py -q
```

Đường thẳng cho MAE `2.5011` giây và RMSE `2.6919` giây trên tập giữ lại. Baseline trên cùng các hàng cho lần lượt `7.6875` và `8.6395` giây.

## Sản phẩm tham khảo

Xem [bảng đối chiếu mô hình trên tập giữ lại](outputs/held-out-regression.md). Hai mô hình dùng [cùng tập train](../01-what-is-machine-learning/code/fixtures/runtime-train.csv) và [cùng tập đến sau](../01-what-is-machine-learning/code/fixtures/runtime-held-out.csv).

## Bằng chứng hoàn thành

1. Tính hệ số chặn `b` và hệ số góc `w` từ các trung bình và tổng sau khi trừ trung bình. Đối chiếu với thư viện rồi tính tay dự đoán cho tác vụ 9.
2. So sánh hai mô hình trên tập giữ lại cố định. Giải thích vì sao tác vụ 11 là ngoại suy và phân biệt phần dư của nó với phần dư của tác vụ 12.
3. Giải thích bốn tác vụ này cho thấy điều gì. Đề xuất một cách thu thập bằng chứng đánh giá tốt hơn mà vẫn dành riêng nhãn của tập giữ lại cho đánh giá.

Bài tiếp theo dự kiến là `02.03 Hồi quy logistic`.
