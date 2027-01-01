---
kind: lesson
id: "01.08"
title: Tối ưu hóa bằng gradient descent
lang: vi
status: ready
description: Đối chiếu nhiều bước gradient với nghiệm bình phương tối thiểu và giải thích tác động của kích thước bước cùng thang đo đặc trưng.
---

# Tối ưu hóa bằng gradient descent

[English](README.md)

## Kết quả học tập

- Suy dẫn hai thành phần gradient của mất mát bình phương trung bình và tính một bước dùng toàn bộ dữ liệu.
- Kiểm tra quá trình hội tụ về nghiệm trực tiếp trên bộ dữ liệu dùng chung.
- Giải thích đổi thang đo làm thay đổi độ cong thế nào và so sánh bước mất ổn định với bước ổn định.

## Đọc và chạy bài

Ôn [01.04 Giải tích](../04-calculus-for-ml/README.vi.md) và [nghiệm trực tiếp ở 01.17](../17-linear-systems/README.vi.md). Dùng [bài giải thích](docs/vi.md) để dự đoán bước đầu. Chạy ba phép so sánh từ thư mục gốc.

```shell
uv run --locked python domains/01-math-foundations/08-optimization/code/line_descent.py
uv run --locked python domains/01-math-foundations/08-optimization/code/line_descent.py --feature-scale 10 --steps 6
uv run --locked python domains/01-math-foundations/08-optimization/code/line_descent.py --feature-scale 10 --rate 0.005 --steps 800
uv run --locked python -m pytest domains/01-math-foundations/08-optimization/code/test_line_descent.py -q
```

Trên đặc trưng gốc, mất mát từ `8.25` giảm còn `1.05` sau một bước và tiến về `0.375`. Nhân đặc trưng với 10 khiến cùng tốc độ học bị phân kỳ. Với tốc độ `0.005`, phiên dùng thang đo mới tiến về cùng nghiệm khi quy về đơn vị gốc.

## Sản phẩm tham khảo

Xem [bảng đối chiếu tối ưu hóa](outputs/descent-comparison.md). Mọi lần chạy đọc [cùng bộ quan sát](../17-linear-systems/code/regression-points.csv).

## Bằng chứng hoàn thành

1. Bắt đầu từ 0, tính gradient đầu tiên và bước cập nhật với tốc độ `0.2`. Tính mất mát sau bước đó bằng tay.
2. Ghi mất mát ban đầu, sau một bước và ở cuối phiên cho cả hai thang đo với tốc độ `0.2`. Giải thích vì sao phiên đổi thang phân kỳ dù vẫn biểu diễn được cùng tập đường thẳng.
3. Chạy bài toán đã đổi thang với tốc độ `0.005`. Quy hệ số góc về đơn vị gốc rồi so với nghiệm ở 01.17.

Tiếp tục với [02.01 Machine learning là gì](../../02-ml-fundamentals/01-what-is-machine-learning/README.vi.md) để xây baseline và đánh giá các quan sát đến sau.
