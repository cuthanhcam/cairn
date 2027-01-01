---
kind: lesson
id: "01.06"
title: Xác suất và các phân phối
lang: vi
status: ready
description: Tính xác suất rời rạc và dùng nhiều lần mô phỏng để giải thích biến thiên do lấy mẫu.
---

# Xác suất và các phân phối

[English](README.md)

## Kết quả học tập

- Giải thích cách dùng biến cố và biến ngẫu nhiên để chuyển từ chuỗi kết quả sang số lần xảy ra.
- Suy dẫn xác suất nhị thức, kỳ vọng và phương sai khi các phép thử độc lập.
- Mô phỏng nhiều lô rồi đối chiếu phân phối và trung bình với lý thuyết.

## Đọc và chạy bài

Xác minh [môi trường phát triển](../../00-setup-and-tooling/01-dev-environment/README.vi.md). Đọc [bài giải thích](docs/vi.md) và tính xác suất có ít nhất hai cờ trước khi chạy lab từ thư mục gốc.

```shell
uv run --locked python domains/01-math-foundations/06-probability-and-distributions/code/binomial_lab.py
uv run --locked python domains/01-math-foundations/06-probability-and-distributions/code/binomial_lab.py --batches 100
uv run --locked python domains/01-math-foundations/06-probability-and-distributions/code/binomial_lab.py --seed 2028
uv run --locked python -m pytest domains/01-math-foundations/06-probability-and-distributions/code/test_binomial_lab.py -q
```

Kỳ vọng lý thuyết là `1.0` và phương sai là `0.75`. Mô phỏng mặc định dùng 10.000 lô với seed `2027`. So sánh với 100 lô và với seed `2028`. Lab dùng thư viện chuẩn của Python.

## Sản phẩm tham khảo

Đối chiếu kết quả với [bảng số đếm và biến thiên](outputs/binomial-counts.md).

## Bằng chứng hoàn thành

1. Tính xác suất có ít nhất hai cờ trong bốn phép thử với `p=0.25`. Chỉ rõ các giá trị PMF được cộng.
2. Mô phỏng với hai số lượng lô và ít nhất hai seed. Ghi trung bình rồi giải thích sai số chuẩn theo mô hình phụ thuộc vào số lô thế nào.
3. Thay `p` bằng `0` và `1`. Dự đoán bảng tần số trước khi chạy. Giải thích điều gì thay đổi nếu các phép thử cùng chịu tác động của một nguyên nhân.

Tiếp tục với [01.07 Định lý Bayes](../07-bayes-theorem/README.vi.md).
