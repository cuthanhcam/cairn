---
kind: article
id: sampling-variation-and-confidence-intervals
title: Lấy mẫu lặp lại giúp hiểu khoảng tin cậy thế nào
lang: vi
status: ready
description: Suy dẫn khoảng tin cậy cho trung bình của phân phối chuẩn rồi so sánh độ rộng và độ bao phủ qua nhiều mẫu.
derived_from: ["lesson:01.15"]
publish: false
publication:
  slug: bien-thien-lay-mau-va-khoang-tin-cay
  subtitle: Kiểm tra khoảng tin cậy 95% khi biết độ lệch chuẩn quần thể
---

# Lấy mẫu lặp lại giúp hiểu khoảng tin cậy thế nào

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/mean_coverage.py)

<!-- /cairn:repo-only -->

## Câu hỏi và kết quả cần hiểu

Giả sử bạn ước lượng thời gian chạy trung bình của một tác vụ mô phỏng từ mười lần chạy. Mỗi mẫu cho một trung bình, và mẫu khác có thể cho trung bình khác. Nếu lấy mẫu lại, ước lượng sẽ dao động bao nhiêu? Hãy dựng một khoảng cho trung bình rồi đo xem quy trình tạo khoảng bao phủ giá trị thật với tần suất nào.

## Khái niệm và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $\mu$, $\sigma$ | mu, sigma | Trung bình và độ lệch chuẩn của quần thể. Cả hai dùng đơn vị của phép đo gốc. |
| $X_i$, $n$, $\bar X$ | X chỉ số i, n, X gạch trên | Thời gian của lần chạy $i$, số lần chạy trong một mẫu và trung bình mẫu. |
| $\sigma/\sqrt n$ | sigma chia căn bậc hai của n | Sai số chuẩn của trung bình mẫu khi các quan sát độc lập và có cùng phương sai. |
| $\alpha$, $z_{1-\alpha/2}$ | alpha, z tại một trừ alpha chia hai | Tổng xác suất ngoài vùng giữa và ngưỡng trên tương ứng của phân phối chuẩn tắc. |

Trung bình mẫu mô tả các lần chạy đã quan sát. Nó cũng là ước lượng của trung bình quần thể, tức giá trị trung bình của quá trình tạo ra các lần chạy. Độ lệch chuẩn quần thể mô tả mức phân tán của từng lần chạy. Sai số chuẩn mô tả mức phân tán của các trung bình mẫu nếu ta lấy nhiều mẫu độc lập cùng kích thước. Với các lần chạy độc lập có cùng phương sai, phương sai của trung bình mẫu là $\sigma^2/n$, nên lấy căn bậc hai cho ta $\sigma/\sqrt n$.

## Suy dẫn khoảng cho trung bình

Giả sử các quan sát độc lập và có phân phối chuẩn với $\sigma$ đã biết. Khi đó, $(\bar X-\mu)/(\sigma/\sqrt n)$ có phân phối chuẩn tắc. Để dựng khoảng 95%, đặt 2.5% vào mỗi đuôi. Ta có $\alpha=0.05$ và $z_{1-\alpha/2}\approx1.96$. Biến đổi vùng giữa của trung bình đã chuẩn hóa cho ta khoảng

$$
\bar X\ \pm\ z_{1-\alpha/2}\frac{\sigma}{\sqrt n}.
$$

Trước khi lấy mẫu, hai đầu khoảng có thể thay đổi theo mẫu sẽ thu được. Qua nhiều mẫu, theo mô hình sẽ có 95% các khoảng dựng bằng cách này chứa cùng một giá trị $\mu$ cố định. Khi đã có một khoảng cụ thể, nó hoặc chứa giá trị thật hoặc bỏ sót giá trị đó. Khoảng dự đoán cho một lần chạy mới trả lời câu hỏi khác.

## Ví dụ có tính toán và kiểm chứng

Mô phỏng thời gian chạy với $\mu=50$ ms và $\sigma=10$ ms. Với $n=10$, nửa độ rộng bằng $1.96(10/\sqrt{10})\approx6.20$ ms. Mẫu đầu tiên theo seed 2027 có trung bình 51.6436 ms. Khoảng tương ứng xấp xỉ [45.4457, 57.8416] ms và chứa 50 ms.

Lab dựng 2.000 khoảng cho mỗi cấu hình. Với seed 2027, có 1.901 khoảng chứa 50 ms khi $n=10$ và 1.892 khoảng chứa 50 ms khi $n=100$. Các ước lượng này dao động quanh 95%. Tăng $n$ từ 10 lên 100 làm độ rộng giảm từ khoảng 12.40 ms xuống 3.92 ms. Độ bao phủ mục tiêu vẫn là 95% vì khoảng hẹp hơn phản ánh trung bình mẫu ít phân tán hơn.

## Diễn giải và giới hạn

Mô phỏng kiểm tra quy trình dưới một mô hình đã biết. Trong dữ liệu thật, $\sigma$ thường phải được ước lượng, và các lần chạy có thể tương quan do dùng chung phần cứng hoặc bộ nhớ đệm. Khoảng ở trên phụ thuộc vào giả định của mô hình và cách lấy mẫu. Một khoảng hẹp quanh ước lượng bị lệch vẫn có thể bỏ sót giá trị thật. Khi so sánh hai mô hình ML trên các ví dụ giống nhau, hãy dùng chênh lệch theo từng cặp và xét cách chọn ví dụ. Báo cáo độ lớn và ý nghĩa thực tế của hiệu ứng cùng với độ bất định.
