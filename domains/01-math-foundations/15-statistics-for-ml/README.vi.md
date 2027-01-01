---
kind: lesson
id: "01.15"
title: Thống kê cho machine learning
lang: vi
status: ready
description: Dựng và kiểm tra khoảng tin cậy cho trung bình quần thể rồi giải thích biến thiên mẫu và độ bao phủ.
---

# Thống kê cho machine learning

[English](README.md)

## Kết quả học tập

- Phân biệt tham số quần thể, ước lượng mẫu, độ lệch chuẩn và sai số chuẩn.
- Suy dẫn khoảng hai phía cho trung bình của phân phối chuẩn khi đã biết độ lệch chuẩn quần thể.
- Đo độ bao phủ qua nhiều mẫu rồi giải thích có thể kết luận gì từ kết quả.

## Đọc và chạy bài

Ôn biến thiên do lấy mẫu trong [01.06](../06-probability-and-distributions/README.vi.md). Đọc [bài giải thích](docs/vi.md), dự đoán tỷ lệ giữa hai độ rộng rồi chạy lab từ thư mục gốc.

```shell
uv run --locked python domains/01-math-foundations/15-statistics-for-ml/code/mean_coverage.py
uv run --locked python domains/01-math-foundations/15-statistics-for-ml/code/mean_coverage.py --sample-size 100
uv run --locked python domains/01-math-foundations/15-statistics-for-ml/code/mean_coverage.py --seed 2028
uv run --locked python -m pytest domains/01-math-foundations/15-statistics-for-ml/code/test_mean_coverage.py -q
```

Hai lần chạy với seed 2027 cho độ rộng khoảng `12.3959` và `3.9199` ms. Quy trình 95% tạo khoảng chứa trung bình của mô hình trong lần lượt `1901/2000` và `1892/2000` lần thử.

## Sản phẩm tham khảo

Đối chiếu phiên chạy với [bảng độ bao phủ của khoảng tin cậy](outputs/mean-interval-coverage.md).

## Bằng chứng hoàn thành

1. Tính khoảng cho trung bình `52` ms từ `25` quan sát, độ lệch chuẩn quần thể `10` ms và mức tin cậy `0.95`. Trình bày sai số chuẩn và nửa độ rộng.
2. Chạy lab ở hai cỡ mẫu và thêm một seed. So sánh riêng độ rộng và độ bao phủ. Giải thích đại lượng nào có thể dao động khi mô hình và mức tin cậy giữ nguyên.
3. Giải thích vì sao các lần chạy tương quan ảnh hưởng đến sai số chuẩn. Nêu một giả định cần kiểm tra trước khi diễn giải kết quả đánh giá ML.

Tiếp tục với [01.17 Hệ phương trình tuyến tính và bình phương tối thiểu](../17-linear-systems/README.vi.md).
