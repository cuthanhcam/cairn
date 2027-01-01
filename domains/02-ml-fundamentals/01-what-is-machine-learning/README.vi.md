---
kind: lesson
id: "02.01"
title: Machine learning là gì
lang: vi
status: ready
description: Xác định bài toán dự đoán có giám sát và đo baseline chỉ học từ tập train trên các quan sát đến sau.
---

# Machine learning là gì

[English](README.md)

## Kết quả học tập

- Xác định thời điểm dự đoán, một đặc trưng có sẵn và nhãn.
- Giải thích cách chia tập theo thời gian và nhận ra một nguồn rò rỉ.
- Khớp baseline hằng số rồi tính sai số trên các tác vụ giữ lại.

## Đọc và chạy bài

Xác minh [môi trường phát triển](../../00-setup-and-tooling/01-dev-environment/README.vi.md). Đọc [ví dụ có tính toán](docs/vi.md) rồi tính trung bình tập train trước khi chạy lab từ thư mục gốc.

```shell
uv run --locked python domains/02-ml-fundamentals/01-what-is-machine-learning/code/runtime_baseline.py
uv run --locked python -m pytest domains/02-ml-fundamentals/01-what-is-machine-learning/code/test_runtime_baseline.py -q
```

Thí nghiệm khớp tám tác vụ mô phỏng và đánh giá trên bốn tác vụ đến sau. Kết quả dự kiến là dự đoán `23.625` giây, MAE `7.6875` giây và RMSE `8.6395` giây.

## Sản phẩm tham khảo

Dùng [bảng sai số trên tập giữ lại](outputs/runtime-baseline.md) để đối chiếu. Hai tập cố định nằm trong [dữ liệu train](code/fixtures/runtime-train.csv) và [dữ liệu giữ lại](code/fixtures/runtime-held-out.csv).

## Bằng chứng hoàn thành

1. Nêu dữ liệu nào đã có khi tác vụ được xếp hàng và giá trị nào trở thành nhãn sau khi hoàn tất. Chỉ ra một trường có thể làm lộ đáp án.
2. Tính trung bình tập train và sai số tuyệt đối của tác vụ 9 bằng tay. Giải thích vì sao baseline giữ nguyên khi thay một quan sát trong tập giữ lại.
3. Chạy baseline, tìm tác vụ có sai số tuyệt đối lớn nhất và giải thích vì sao đánh giá theo thứ tự thời gian phù hợp với bài toán.

Tiếp tục với [02.02 Hồi quy tuyến tính](../02-linear-regression/README.vi.md) trên cùng cách chia dữ liệu.
