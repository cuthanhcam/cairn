---
kind: article
id: counting-events-with-probability-distributions
title: Từ kết quả riêng lẻ đến phân phối xác suất
lang: vi
status: ready
description: Suy dẫn xác suất cho số lần thành công trong bốn phép thử rồi dùng mô phỏng lặp lại để kiểm tra kỳ vọng và độ biến thiên.
derived_from: ["lesson:01.06"]
publish: false
publication:
  slug: dem-bien-co-bang-phan-phoi-xac-suat
  subtitle: Xây mô hình nhị thức và kiểm tra qua nhiều mẫu
---

# Từ kết quả riêng lẻ đến phân phối xác suất

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/binomial_lab.py)

<!-- /cairn:repo-only -->

## Câu hỏi và kết quả cần hiểu

Một lô gồm bốn sản phẩm được tạo độc lập và kiểm tra chất lượng. Mỗi lần kiểm tra có xác suất 0.25 báo cờ. Bao nhiêu lô sẽ có ít nhất hai cờ? Hãy tính xác suất trước, rồi mô phỏng nhiều lô để thấy vì sao trung bình mẫu vẫn dao động khi mô hình giữ nguyên.

## Khái niệm và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $\Omega$, $A$ | omega hoa, A | Không gian mẫu gồm mọi kết quả có thể xảy ra, và một biến cố là tập con của không gian đó. |
| $X$, $k$, $P(X=k)$ | X, k, xác suất X bằng k | Biến ngẫu nhiên đếm số cờ, một số cờ cụ thể và xác suất thu được số cờ đó. |
| $n$, $p$, $\binom{n}{k}$ | n, p, tổ hợp chập k của n | Số phép thử trong một lô, xác suất báo cờ mỗi lần và số cách đặt $k$ cờ vào $n$ vị trí. |
| $E[X]$, $\operatorname{Var}(X)$ | kỳ vọng và phương sai của X | Trung bình lý thuyết của số cờ mỗi lô và kỳ vọng của bình phương độ lệch so với trung bình đó. |
| $m$, $\bar X$ | m, X gạch trên | Số lô đem mô phỏng và trung bình số cờ qua các lô đó. |

Một kết quả trong $\Omega$ ghi thứ tự các phép thử. Chẳng hạn, `1010` và `0011` là hai kết quả khác nhau. Biến ngẫu nhiên $X$ ánh xạ cả hai sang cùng số cờ là 2. Biến cố $A$ gồm mọi kết quả có $X\ge2$. Với biến rời rạc, hàm khối xác suất (PMF) cho biết xác suất tại từng giá trị. Tổng các xác suất bằng 1. Cộng các xác suất tại 2, 3 và 4 để có $P(A)$.

## Phân phối số cờ được hình thành thế nào

Mỗi biến chỉ báo cờ có phân phối **Bernoulli**. Nó nhận 1 với xác suất $p$ và 0 với xác suất $1-p$. Khi các phép thử độc lập và có cùng $p$, tổng của chúng có phân phối **nhị thức** (binomial). Mỗi chuỗi có đúng $k$ cờ có xác suất $p^k(1-p)^{n-k}$. Có $\binom{n}{k}$ chuỗi như vậy vì khi chọn xong các vị trí báo cờ thì toàn bộ chuỗi đã được xác định. Do đó

$$
P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}.
$$

Một biến chỉ báo cờ có kỳ vọng $p$ và phương sai $p(1-p)$. Cộng kỳ vọng cho ta $E[X]=np$. Tính độc lập làm các hiệp phương sai từng cặp bằng 0, nên phương sai tổng là $\operatorname{Var}(X)=np(1-p)$. Ở đây, kỳ vọng bằng 1 và phương sai bằng 0.75 cờ bình phương.

## Ví dụ có tính toán và kiểm chứng

Muốn có đúng hai cờ, có sáu cách chọn hai trong bốn vị trí. Mỗi cách có xác suất $(1/4)^2(3/4)^2$. Vậy $P(X=2)=54/256$. Cộng $12/256$ cho ba cờ và $1/256$ cho bốn cờ để được $P(A)=67/256$, khoảng 26.17%.

Với mỗi lô, mô phỏng đếm các số lấy từ phân phối đều mà nhỏ hơn $p$, rồi lập bảng tần số qua nhiều lô. Seed `2027` cho trung bình `0.8900` với 100 lô và `1.0155` với 10.000 lô. Theo mô hình, sai số chuẩn của trung bình mẫu bằng $\sqrt{\operatorname{Var}(X)/m}$ khi các lô độc lập. Nó giảm từ khoảng `0.0866` xuống `0.0087`. Thí nghiệm lớn hơn thường ước lượng kỳ vọng chính xác hơn. Từng lần chạy vẫn có thể lệch, nên hãy so nhiều seed. Tại $p=0$ hoặc $p=1$, số cờ mỗi lô cố định và phương sai bằng 0. Có thể dùng hai trường hợp này để kiểm tra phần triển khai với kết quả biết trước.

## Diễn giải và giới hạn

Mô hình nhị thức giả định số phép thử cố định, xác suất báo cờ giữ nguyên và các phép thử độc lập. Một lỗi chung của máy có thể khiến nhiều cờ xuất hiện cùng lúc, làm phân phối số cờ thay đổi. Hãy chọn phân phối dựa trên quá trình đo. **Poisson** có thể mô hình hóa số biến cố trong một khoảng cố định khi tốc độ xảy ra không đổi và số biến cố trong các khoảng rời nhau độc lập. **Phân phối chuẩn** mô tả được một số phép đo liên tục. Với biến liên tục, hàm mật độ xác suất (PDF) cho xác suất qua diện tích trên một khoảng. Hàm phân phối tích lũy (CDF) cho $P(X\le x)$ với cả hai loại biến, bằng cách cộng khối xác suất hoặc tích phân mật độ.

Công thức trực tiếp ở đây phù hợp với $n$ nhỏ. Khi $n$ lớn hoặc xác suất rất sát biên, hãy dùng hàm thống kê đã được kiểm chứng để tính các xác suất rất nhỏ. Khi phép kiểm tra thứ hai cung cấp thông tin mới, xác suất có điều kiện cho phép cập nhật đánh giá ban đầu.
