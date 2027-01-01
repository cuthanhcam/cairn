---
kind: lesson
id: "01.05"
title: Quy tắc dây chuyền và vi phân tự động
lang: vi
status: ready
description: Tính tay gradient trên đồ thị có nút dùng chung, triển khai vi phân tự động chế độ ngược và kiểm tra bằng sai phân hữu hạn.
---

# Quy tắc dây chuyền và vi phân tự động

[English](README.md)

## Kết quả học tập

- Nhân các đạo hàm cục bộ dọc từng đường đi trên đồ thị và cộng đóng góp tại nơi nhiều đường gặp nhau.
- Giải thích cách truyền thông tin đạo hàm theo chiều xuôi và chiều ngược.
- Triển khai chế độ ngược cho phép cộng và nhân vô hướng rồi kiểm tra bằng sai phân hữu hạn.

## Đọc và chạy bài

Ôn gradient tính bằng phương pháp số ở [01.04](../04-calculus-for-ml/README.vi.md). Khi đọc [ví dụ có lời giải](docs/vi.md), hãy dự đoán đóng góp của từng đường từ `x` đến đầu ra trước khi xem code.

```shell
uv run --locked python domains/01-math-foundations/05-chain-rule-and-autodiff/code/autodiff.py
uv run --locked python -m pytest domains/01-math-foundations/05-chain-rule-and-autodiff/code/test_autodiff.py -q
```

## Sản phẩm tham khảo

Sau khi tính tay gradient, đối chiếu với [bảng lan truyền xuôi và ngược](outputs/backward-trace.md).

## Bằng chứng hoàn thành

1. Chỉ ra vì sao bước ngược của `s * s` cộng hai đóng góp vào `s`, và vì sao cả hai đường đến `x` đều đóng góp.
2. Đổi `y` từ `3` thành `-1`, dự đoán đầu ra và gradient mới rồi chạy kiểm tra. Giải thích kết quả.
3. So sánh đạo hàm chế độ ngược với sai phân trung tâm tại một điểm khác không. Giải thích vì sao cần dùng ngưỡng sai số khi so sánh số dấu phẩy động.

Tiếp tục với [01.06 Xác suất và các phân phối](../06-probability-and-distributions/README.vi.md).
