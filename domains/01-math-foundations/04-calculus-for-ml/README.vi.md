---
kind: lesson
id: "01.04"
title: Giải tích cho machine learning
lang: vi
status: ready
description: Suy dẫn gradient của hàm mất mát bình phương, kiểm tra bằng sai phân trung tâm và đo tác động của kích thước bước cập nhật.
---

# Giải tích cho machine learning

[English](README.md)

## Kết quả học tập

- Giải thích đạo hàm là tốc độ thay đổi tại một điểm, còn đạo hàm riêng đo thay đổi khi giữ các đầu vào khác cố định.
- Tự suy dẫn gradient theo trọng số và bias khi khớp đường thẳng bằng sai số bình phương trung bình.
- Kiểm tra gradient bằng tính toán số và giải thích vì sao bước cập nhật lớn hơn có thể làm loss tăng.

## Đọc và chạy bài

Ôn tổng có trọng số và bias ở [01.02](../02-vectors-matrices-operations/README.vi.md). Sau đó đọc [bài giải thích về giải tích](docs/vi.md) và dự đoán dấu của hai thành phần gradient tại `(w, b) = (1, 0)`.

Chạy từ thư mục gốc của repo:

```shell
uv run --locked python domains/01-math-foundations/04-calculus-for-ml/code/calculus.py
uv run --locked python -m pytest domains/01-math-foundations/04-calculus-for-ml/code/test_calculus.py -q
```

## Sản phẩm tham khảo

Đối chiếu dự đoán với [bảng kiểm tra đạo hàm và bước cập nhật](outputs/gradient-check.md).

## Bằng chứng hoàn thành

1. Suy dẫn hai thành phần gradient từ từng phần dư. Dùng sai phân trung tâm kiểm tra ở một bộ tham số khác.
2. Giải thích vì sao giảm bước sai phân giúp ví dụ hàm bậc ba chính xác hơn lúc đầu, rồi phép trừ dấu phẩy động có thể mất độ chính xác khi bước quá nhỏ.
3. Ghi loss trước cập nhật và sau khi dùng learning rate `0.1` và `1.0`. Giải thích kết quả dựa trên hướng và quãng đường đã đi.

Tiếp tục với [01.05 Quy tắc dây chuyền và vi phân tự động](../05-chain-rule-and-autodiff/README.vi.md).
