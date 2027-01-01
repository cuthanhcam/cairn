---
kind: lesson
id: "01.07"
title: Định lý Bayes
lang: vi
status: ready
description: Tính xác suất hậu nghiệm từ tỷ lệ nền và hai tỷ lệ cảnh báo có điều kiện, rồi kiểm chứng bằng bảng đếm.
---

# Định lý Bayes

[English](README.md)

## Kết quả học tập

- Suy dẫn phép cập nhật Bayes từ hai cách viết xác suất đồng thời.
- Dùng bảng đếm để phân biệt xác suất có cảnh báo khi biết sản phẩm lỗi và xác suất lỗi khi biết có cảnh báo.
- Triển khai phép cập nhật và kiểm chứng tỷ lệ nền ảnh hưởng đến xác suất hậu nghiệm thế nào.

## Đọc và chạy bài

Ôn lại biến cố và mô hình xác suất trong [01.06](../06-probability-and-distributions/README.vi.md). Đọc [bài giải thích](docs/vi.md) và lập bảng hai hàng, hai cột cho 10.000 sản phẩm trước khi chạy lab từ thư mục gốc.

```shell
uv run --locked python domains/01-math-foundations/07-bayes-theorem/code/bayes_alert.py
uv run --locked python domains/01-math-foundations/07-bayes-theorem/code/bayes_alert.py --prior 0.10
uv run --locked python -m pytest domains/01-math-foundations/07-bayes-theorem/code/test_bayes_alert.py -q
```

Hai lần chạy cho xác suất hậu nghiệm khoảng `0.186722` và `0.555556`. Hai tỷ lệ báo cờ có điều kiện của cảm biến giữ ở `0.90` và `0.08`.

## Sản phẩm tham khảo

Đối chiếu phép suy dẫn với [bảng cảnh báo chất lượng](outputs/alert-posterior.md).

## Bằng chứng hoàn thành

1. Suy ra xác suất có cảnh báo bằng cách cộng đóng góp của nhóm lỗi và nhóm đạt. Tính xác suất hậu nghiệm ở trường hợp tỷ lệ lỗi 2%.
2. Đổi tỷ lệ nền lên 10%, dự đoán kết quả bằng bảng đếm rồi kiểm tra với Python. Giải thích vì sao chỉ biết hai tỷ lệ báo cờ thì chưa đủ để tính hậu nghiệm.
3. Đặt cả hai tỷ lệ báo cờ là `0.35`, sau đó đặt cả hai là `0`. Giải thích kết quả hoặc lỗi trong từng trường hợp.

Trong lộ trình đầu tiên, tiếp tục với [01.15 Thống kê cho machine learning](../15-statistics-for-ml/README.vi.md).
