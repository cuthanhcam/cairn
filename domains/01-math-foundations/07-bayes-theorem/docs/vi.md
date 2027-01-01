---
kind: article
id: bayes-theorem-and-the-base-rate
title: Một cảnh báo chất lượng cho biết gì về lỗi thật
lang: vi
status: ready
description: Suy dẫn định lý Bayes từ biến cố đồng thời và dùng bảng đếm để thấy tỷ lệ nền làm thay đổi ý nghĩa của cảnh báo.
derived_from: ["lesson:01.07"]
publish: false
publication:
  slug: dinh-ly-bayes-va-ty-le-nen
  subtitle: Dùng tần số tự nhiên để kiểm tra xác suất hậu nghiệm
---

# Một cảnh báo chất lượng cho biết gì về lỗi thật

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/bayes_alert.py)

<!-- /cairn:repo-only -->

## Câu hỏi và kết quả cần hiểu

Cảm biến báo cờ 90% sản phẩm lỗi. Nó cũng báo cờ 8% sản phẩm đạt. Nếu 2% sản phẩm có lỗi, bao nhiêu phần trăm cảnh báo là lỗi thật? Hãy xét nhóm sản phẩm có cảnh báo để tìm mẫu số thích hợp.

## Khái niệm và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $D$, $D^{c}$, $A$ | D, phần bù của D, A | Sản phẩm lỗi, sản phẩm đạt và cảm biến báo cờ. |
| $P(D)$ | xác suất D | Xác suất tiên nghiệm hay tỷ lệ nền của lỗi trong quần thể đang xét. |
| $P(A\mid D)$, $P(A\mid D^{c})$ | xác suất A khi biết D, hoặc khi biết phần bù của D | Tỷ lệ báo cờ có điều kiện trong nhóm sản phẩm lỗi và nhóm đạt. |
| $P(D\cap A)$ | xác suất D giao A | Xác suất một sản phẩm vừa lỗi vừa bị báo cờ. |
| $P(A)$, $P(D\mid A)$ | xác suất A, xác suất D khi biết A | Xác suất biên của cảnh báo và xác suất lỗi sau khi biết có cảnh báo. |

Điều kiện xác định nhóm đang xét. Trong nhóm bị báo cờ, phần sản phẩm lỗi là $P(D\cap A)/P(A)$. Trong nhóm sản phẩm lỗi, phần sản phẩm bị báo cờ là $P(D\cap A)/P(D)$. Tử số chỉ cùng một biến cố đồng thời. Mẫu số thay đổi theo câu hỏi.

## Suy dẫn phép cập nhật

Nhân $P(A\mid D)$ với $P(D)$ để có $P(D\cap A)$. Sau đó chia cho xác suất có cảnh báo để được định lý Bayes. Hai nhóm lỗi và đạt bao phủ toàn bộ quần thể, nên tổng đóng góp của hai nhóm cho ta xác suất cảnh báo.

$$
P(D\mid A)=\frac{P(A\mid D)P(D)}{P(A)},
\qquad
P(A)=P(A\mid D)P(D)+P(A\mid D^{c})P(D^{c}).
$$

$P(A\mid D)$ là likelihood của cảnh báo dưới giả thuyết sản phẩm lỗi. $P(A)$ chuẩn hóa phép cập nhật. Có thể dùng cùng công thức để tính xác suất sản phẩm đạt khi đã có cảnh báo, và tổng hai xác suất hậu nghiệm bằng 1. Khi tỷ lệ báo cờ dương và bằng nhau ở cả hai nhóm, cảnh báo giữ nguyên xác suất tiên nghiệm. Khi đó, cảnh báo độc lập với tình trạng lỗi.

## Ví dụ có tính toán và kiểm chứng

Giả sử có 10.000 sản phẩm. Với tỷ lệ lỗi 2%, ta có 200 sản phẩm lỗi và 9.800 sản phẩm đạt. Áp dụng hai tỷ lệ báo cờ cho ta 180 cảnh báo đúng và 784 cảnh báo sai. Xác suất có cảnh báo là $964/10000=0.0964$. Trong số cảnh báo, phần lỗi thật là $180/964$, khoảng 18.67%.

Tăng tỷ lệ lỗi lên 10% và giữ nguyên hai tỷ lệ báo cờ. Lúc này có 900 cảnh báo đúng và 720 cảnh báo sai, nên xác suất hậu nghiệm là $900/1620$, khoảng 55.56%. Hãy kiểm tra cả hai bằng công thức trong Python. Kiểm tra thêm hai trường hợp biên. Nếu sản phẩm đạt luôn qua kiểm tra và cảnh báo vẫn có thể xuất hiện, mọi cảnh báo đều là lỗi theo mô hình. Nếu xác suất cảnh báo bằng 0, xác suất có điều kiện không xác định.

## Diễn giải và giới hạn

Cảnh báo thay đổi xác suất lỗi vì tỷ lệ cảnh báo khác nhau giữa hai nhóm. Ý nghĩa của nó còn phụ thuộc vào tỷ lệ nền. Khi chuyển cảm biến sang dây chuyền khác, cả tỷ lệ nền lẫn các tỷ lệ có điều kiện có thể thay đổi. Hãy kiểm tra các đầu vào còn phù hợp. Khi có thêm tín hiệu thứ hai, likelihood tương ứng phải xét thông tin đã quan sát. Muốn nhân likelihood của hai tín hiệu trong một nhóm mà mỗi giá trị chỉ điều kiện theo nhóm, cần giả định hai tín hiệu độc lập có điều kiện theo nhóm đó. Sự khác biệt này quan trọng với bộ phân loại kết hợp nhiều đặc trưng.
