---
kind: lesson
id: "01.01"
title: Trực giác đại số tuyến tính
lang: vi
status: ready
description: Suy dẫn phép chiếu trực giao, triển khai bằng Python và kiểm tra ý nghĩa hình học của phần dư.
---

# Trực giác đại số tuyến tính

[English](README.md)

## Kết quả học tập

- Giải thích chuẩn vector, hướng đơn vị, tích vô hướng và tính trực giao trong hai chiều.
- Tự suy dẫn và triển khai phép chiếu một vector lên đường thẳng qua gốc tọa độ.
- Diễn giải phép nhân ma trận–vector thành nhiều tổng có trọng số trên cùng các đặc trưng đầu vào.

## Đọc và chạy bài

Xác minh [00.01 Môi trường phát triển](../../00-setup-and-tooling/01-dev-environment/README.vi.md), rồi đọc [giải thích và ví dụ tính tay](docs/vi.md). Dự đoán phép chiếu và phần dư trước khi chạy code.

Từ thư mục gốc của repo:

```shell
uv run --locked python domains/01-math-foundations/01-linear-algebra-intuition/code/projections.py
uv run --locked python -m pytest domains/01-math-foundations/01-linear-algebra-intuition/code/test_projections.py -q
```

Với vector đầu vào `(3, 4)` và hướng `(2, 1)`, kết quả lần lượt là phép chiếu `(4.0, 2.0)`, phần dư `(-1.0, 2.0)`, tích vô hướng giữa phần dư và hướng bằng `0.0`, và đầu ra của phép nhân ma trận bằng `(11.0, 1.0)`. Phần triển khai dùng thư viện chuẩn Python.

Để đối chiếu với thư viện, chạy trong môi trường tách riêng với phiên bản NumPy đã dùng để xác minh bài:

```shell
uv run --no-project --python 3.15 --with numpy==2.5.5 python domains/01-math-foundations/01-linear-algebra-intuition/code/compare_numpy.py
```

## Sản phẩm tham khảo

Sau khi dự đoán, đối chiếu với [bảng kiểm tra phép chiếu](outputs/projection-reference.md).

## Bằng chứng hoàn thành

1. Tự suy ra hệ số chiếu từ điều kiện phần dư trực giao với hướng. Giải thích vì sao hướng là vector không thì phép tính hệ số không xác định.
2. Dự đoán kết quả với `--vector 1 4 --onto 2 1`. Thêm các tham số này vào lệnh chạy đầu tiên, ghi kết quả có khớp dự đoán không và kiểm tra tích vô hướng của phần dư với hướng.
3. Dự đoán điều gì xảy ra nếu đổi `--onto 2 1` thành `--onto -4 -2`. Giải thích vì sao đổi độ lớn hoặc dấu của một vector hướng khác không vẫn cho cùng vector chiếu.
4. Dựa vào ví dụ ma trận để giải thích cách mỗi hàng tạo ra một tổng có trọng số. Ghi lại lệnh, kết quả quan sát và lời giải thích.

Tiếp tục với [01.02 Vector, ma trận và các phép toán](../02-vectors-matrices-operations/README.vi.md).
