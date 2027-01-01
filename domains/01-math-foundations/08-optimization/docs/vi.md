---
kind: article
id: gradient-descent-and-feature-scale
title: Vì sao thang đo đặc trưng làm thay đổi gradient descent
lang: vi
status: ready
description: Theo dõi gradient descent trên bài toán khớp đường thẳng và dùng độ cong để giải thích vì sao đổi thang đo làm đổi learning rate ổn định.
derived_from: ["lesson:01.08"]
publish: false
publication:
  slug: gradient-descent-va-thang-do-dac-trung
  subtitle: Đối chiếu các bước gradient với nghiệm bình phương tối thiểu
---

# Vì sao thang đo đặc trưng làm thay đổi gradient descent

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/line_descent.py)

<!-- /cairn:repo-only -->

## Câu hỏi và kết quả cần hiểu

Ta đã giải trực tiếp bài toán hồi quy cho bốn quan sát. Hệ số chặn và hệ số góc đều bằng 1.5, với mất mát bình phương trung bình 0.375. Liệu cập nhật theo gradient nhiều lần có đưa ta đến cùng nghiệm? Hãy đổi đơn vị để giá trị đặc trưng lớn gấp mười rồi thử lại cùng learning rate. Khi quy về đơn vị ban đầu, đường thẳng giữ nguyên nhưng quá trình tìm nghiệm thay đổi.

## Khái niệm và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $\theta=(b,w)$, $\theta_t$ | theta, b và w, theta tại bước t | Hệ số chặn và hệ số góc, cùng giá trị của chúng sau $t$ bước cập nhật. |
| $x_i$, $y_i$, $e_i$ | x chỉ số i, y chỉ số i, e chỉ số i | Đặc trưng, mục tiêu và sai lệch có dấu $e_i=b+wx_i-y_i$ của hàng $i$. Phần dư trong bài phép chiếu là $-e_i$. |
| $n$, $L(\theta)$, $\nabla L$ | n, mất mát tại theta, gradient của L | Số hàng, mất mát bình phương trung bình và vector đạo hàm riêng của nó. |
| $\eta$, $H$, $\lambda_{\max}(H)$ | eta, H, trị riêng lớn nhất của H | Tốc độ học, ma trận độ cong Hessian và độ cong lớn nhất của hàm bậc hai. |

Hàm mục tiêu là $L(\theta)=\sum_i e_i^2/n$. Bộ tối ưu quy định cách thay đổi tham số. Gradient descent toàn bộ dữ liệu dùng mọi quan sát cho mỗi bước. Gradient descent ngẫu nhiên dùng một quan sát mỗi lần, hoặc một lô nhỏ trong biến thể mini-batch. Ở đây ta dùng cùng tập quan sát cho từng bước để thấy rõ tác động của độ cong và kích thước bước.

## Bước cập nhật gradient hoạt động thế nào

Khi đổi $b$, mọi sai lệch đổi với tốc độ 1. Khi đổi $w$, sai lệch thứ $i$ đổi với tốc độ $x_i$. Hai đạo hàm riêng do đó là

$$
\nabla L=\left(\frac{2}{n}\sum_i e_i,\ \frac{2}{n}\sum_i x_i e_i\right),
\qquad
\theta_{t+1}=\theta_t-\eta\nabla L(\theta_t).
$$

Cả hai tọa độ dùng gradient tính tại cùng điểm cũ. Với hàm bậc hai xác định dương này, gradient bằng Hessian nhân với độ lệch của tham số so với nghiệm đúng. Theo một vector riêng của $H$ với trị riêng $\lambda$, mỗi bước vì thế nhân sai lệch với $1-\eta\lambda$. Sai lệch theo mọi hướng riêng đều co lại khi $0<\eta<2/\lambda_{\max}(H)$. Bước vượt ngưỡng có thể đi quá nghiệm, còn tốc độ học chọn theo hướng có độ cong lớn nhất có thể làm những hướng ít cong tiến chậm.

## Ví dụ có tính toán và kiểm chứng

Tại $(b,w)=(0,0)$, gradient trên đặc trưng ban đầu là $(-4.5,-6)$ và mất mát bằng 8.25. Với $\eta=0.2$, bước đầu đưa tham số đến $(0.9,1.2)$ và giảm mất mát còn 1.05. Sau 80 bước, lab đạt nghiệm trực tiếp ở độ chính xác được hiển thị.

Hessian ban đầu có các hàng $(2,1)$ và $(1,3)$. Khi nhân đặc trưng với 10, hai hàng thành $(2,10)$ và $(10,300)$. Trị riêng lớn nhất tăng từ khoảng 3.62 lên 300.34. Tốc độ học 0.2 lúc này vượt ngưỡng ổn định, làm mất mát tăng lên hơn 20.000 ngay sau bước đầu. Tốc độ học 0.005 nằm trong ngưỡng mới và đưa kết quả tiến về cùng đường thẳng. Để báo cáo theo đơn vị đặc trưng ban đầu, nhân hệ số góc học trên đặc trưng đã đổi thang với 10.

## Diễn giải và giới hạn

Đổi thang đo đặc trưng làm thay đổi hình học mà bộ tối ưu gặp phải. Một phép đổi thang có thể đảo ngược vẫn cho phép mô hình biểu diễn cùng tập đường thẳng. Theo dõi mất mát qua các bước giúp nhận biết phân kỳ, hội tụ chậm hoặc mức độ khớp với nghiệm đối chiếu. Điều kiện chính xác về kích thước bước ở trên áp dụng cho hàm bậc hai cố định và gradient toàn bộ dữ liệu. Khi mô hình không lồi hoặc cập nhật bằng mini-batch có nhiễu, hãy quan sát quá trình huấn luyện rồi đánh giá kết quả trên dữ liệu giữ lại.
