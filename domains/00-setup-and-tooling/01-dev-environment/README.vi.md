---
kind: lesson
id: "00.01"
title: Môi trường phát triển
lang: vi
status: ready
description: Xác minh Git, uv và trình thông dịch Python rồi ghi lại một phép kiểm tra có thể tái lập.
---

# Môi trường phát triển

[English](README.md)

## Kết quả học tập

- Xác định thư mục gốc và trình thông dịch Python mà Cairn dùng.
- Đồng bộ môi trường theo lockfile và chạy lại được một phép tính nhỏ trong đó.
- Giải thích vai trò riêng của tệp chọn phiên bản Python và tệp khóa thư viện.

## Chạy kiểm tra

Mở terminal ở thư mục gốc của repo, nơi có [`.python-version`](../../../.python-version) và [`uv.lock`](../../../uv.lock). Dùng Git và uv đã có trên máy.

```shell
git --version
uv --version
git rev-parse --show-toplevel
uv sync --locked
uv run --locked python --version
uv run --locked python -c "import sys; from math import hypot; assert sys.prefix != sys.base_prefix; assert hypot(3, 4) == 5.0; print('Environment check passed')"
```

Git cần trả về đúng thư mục gốc, Python báo `3.15.x`, và lệnh cuối in `Environment check passed`. Trong PowerShell, chạy `$LASTEXITCODE` ngay sau lệnh cuối để kiểm tra mã thoát `0`. Trong shell POSIX, dùng `echo $?`.

`.python-version` chọn dòng Python mặc định của repo. `uv.lock` lưu các phiên bản thư viện đã được giải quyết. `uv sync --locked` dựng môi trường từ lockfile và báo lỗi nếu tệp khóa cần đổi. Hãy kiểm tra thư mục hiện tại và đọc thông báo lỗi trước khi sửa cấu hình.

## Sản phẩm tham khảo

Dùng [checklist kiểm tra môi trường](outputs/environment-checklist.md) khi làm việc với bản checkout mới hoặc đổi trình thông dịch Python.

## Bằng chứng hoàn thành

Ghi lại thư mục gốc, phiên bản Python và uv, lệnh kiểm tra, kết quả và mã thoát. Giải thích vì sao hai bản checkout vẫn có thể dùng cùng phiên bản thư viện dù bản vá Python khác nhau. Dự đoán `hypot(5, 12)` trước khi đổi đầu vào và chạy lại.

Sau khi xác minh môi trường, sang [01.01 Trực giác đại số tuyến tính](../../01-math-foundations/01-linear-algebra-intuition/README.vi.md).
