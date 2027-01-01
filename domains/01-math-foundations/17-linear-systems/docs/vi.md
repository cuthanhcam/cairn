---
kind: article
id: linear-systems-and-least-squares
title: Từ giải hệ hai phương trình đến khớp một đường thẳng
lang: vi
status: ready
description: Dùng phép khử để giải một hệ nhỏ và liên hệ hệ phương trình chuẩn của bình phương tối thiểu với phần dư trực giao.
derived_from: ["lesson:01.17"]
publish: false
publication:
  slug: he-tuyen-tinh-va-binh-phuong-toi-thieu
  subtitle: Dùng hình học phép chiếu để hiểu nghiệm hồi quy
---

# Từ giải hệ hai phương trình đến khớp một đường thẳng

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/linear_fit.py)

<!-- /cairn:repo-only -->

## Câu hỏi và kết quả cần hiểu

Thử tìm một đường thẳng đi qua bốn điểm $(-1,0)$, $(0,2)$, $(1,2)$ và $(2,5)$. Mỗi điểm đặt một phương trình cho cùng hệ số chặn và hệ số góc. Hai điểm đầu buộc đường thẳng dự đoán 4 tại đầu vào 1, trong khi mục tiêu quan sát được là 2. Bình phương tối thiểu tìm vector dự đoán gần nhất bằng cách chiếu vector mục tiêu lên không gian sinh bởi các cột dữ liệu.

## Khái niệm và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $M\theta=q$ | M nhân theta bằng q | Hệ vuông gồm ma trận hệ số $M$, vector ẩn $\theta$ và vế phải $q$. |
| $\theta=(b,w)$ | theta, b và w | Chữ Hy Lạp theta chỉ vector tham số. Chữ Latin $b$ chỉ hệ số chặn, còn $w$ là hệ số góc. |
| $X$, $X^\top$ | X, X chuyển vị | Ma trận thiết kế có một quan sát mỗi hàng và ma trận chuyển vị của nó. Mỗi hàng là $(1,x_i)$. |
| $x_i$, $y_i$, $y$, $\hat y$ | x chỉ số i, y chỉ số i, y, y mũ | Đặc trưng và mục tiêu của hàng $i$, vector mục tiêu quan sát và vector dự đoán $X\theta$. |
| $r=y-\hat y$, $\lVert r\rVert^2$ | phần dư r, bình phương chuẩn của r | Giá trị quan sát trừ giá trị dự đoán, và tổng bình phương các sai lệch đó. |

Mỗi hàng của một hệ tuyến tính đặt một ràng buộc. Mỗi cột biểu diễn một hướng để các hệ số phối hợp. Khi khớp đường thẳng, hai cột là vector toàn số 1 và vector đặc trưng. Không gian sinh bởi hai cột chứa mọi dự đoán có thể tạo được. Nếu đặc trưng giữ nguyên, hai cột cùng phương và dữ liệu không đủ để xác định riêng từng hệ số.

## Khử một ẩn rồi áp dụng cho bình phương tối thiểu

Để giải hệ hai hàng, lấy hàng thứ hai trừ đi một bội của hàng thứ nhất. Thực hiện phép trừ tương tự ở vế phải. Phương trình thứ hai còn một ẩn. Giải ẩn đó rồi thế vào phương trình đầu. Đổi hàng để chọn phần tử trụ có trị tuyệt đối lớn hơn ở cột đầu giúp tránh chia cho 0 và giới hạn độ lớn của hệ số khử ban đầu.

Trong bình phương tối thiểu, dự đoán tốt nhất có phần dư vuông góc với cả hai cột thiết kế. Nếu phần dư còn thành phần trong không gian sinh bởi hai cột, dịch dự đoán một đoạn nhỏ theo thành phần đó sẽ giảm bình phương khoảng cách. Điều kiện vuông góc cho $X^\top(y-X\theta)=0$. Chuyển vế ta được

$$
(X^\top X)\theta=X^\top y.
$$

Đây là hệ phương trình chuẩn. Nó có số phương trình bằng số hệ số cần tìm, kể cả khi dữ liệu ban đầu có nhiều hàng hơn số ẩn. Nếu các cột độc lập tuyến tính, hệ phương trình chuẩn có nghiệm duy nhất.

## Ví dụ có tính toán và kiểm chứng

Với bốn quan sát, tổng đặc trưng là 2, tổng bình phương đặc trưng là 6, tổng mục tiêu là 9 và tổng tích đặc trưng với mục tiêu là 12. Ta có

$$
\begin{bmatrix}4&2\\2&6\end{bmatrix}
\begin{bmatrix}b\\w\end{bmatrix}
=\begin{bmatrix}9\\12\end{bmatrix}.
$$

Lấy phương trình thứ hai trừ nửa phương trình đầu để được $5w=7.5$. Thế ngược lại cho $b=w=1.5$. Các giá trị dự đoán là $(0,1.5,3,4.5)$, với phần dư $(0,0.5,-1,0.5)$. Tổng phần dư bằng 0 và tích vô hướng của nó với cột đặc trưng là $-1+1=0$. Hàm hồi quy trong thư viện chuẩn cho cùng hệ số. Phần dư và mất mát bình phương trung bình 0.375 là mốc để kiểm tra một cách giải bằng gradient.

## Diễn giải và giới hạn

Lab dùng hệ phương trình chuẩn và phép khử trực tiếp cho một bài toán nhỏ có thang đo vừa phải. Tạo $X^\top X$ làm bài toán nhạy với sai số hơn khi các cột gần phụ thuộc tuyến tính. Các hàm bình phương tối thiểu đã được kiểm chứng có thể dùng phân rã QR hoặc giá trị kỳ dị để giải và chẩn đoán hạng khi hệ số khó xác định. Phần dư nhỏ cho biết đường thẳng khớp đến đâu trên dữ liệu đang xét. Muốn biết nó dự đoán tốt thế nào trên dữ liệu mới, cần đánh giá trên một tập giữ lại.
