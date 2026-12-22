---
kind: article
id: calculus-from-slopes-to-gradients
title: Từ độ dốc tại một điểm đến bước cập nhật gradient
lang: vi
status: ready
description: Suy dẫn gradient trong một ví dụ hồi quy và xem sai phân trung tâm, kích thước bước trả lời hai câu hỏi khác nhau thế nào.
derived_from: ["lesson:01.04"]
publish: false
publication:
  slug: tu-do-doc-den-cap-nhat-gradient
  subtitle: Tính gradient bằng tay rồi dùng nó để điều chỉnh đường hồi quy
---

# Từ độ dốc tại một điểm đến bước cập nhật gradient

<!-- cairn:repo-only -->

[English](en.md) · [Bài học](../README.vi.md) · [Lab Python](../code/calculus.py)

<!-- /cairn:repo-only -->

Giả sử đường hồi quy thường xuyên dự đoán thấp hơn số đo. Đạo hàm cho biết loss thay đổi ra sao khi bạn dịch một tham số một chút. Gradient gom các tốc độ thay đổi này để bạn điều chỉnh nhiều tham số cùng lúc.

## Ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $f(x)$, $h$ | f tại x, h | Giá trị hàm tại $x$ và một bước nhỏ khác 0 trên trục đầu vào. Sai phân trung tâm lấy giá trị tại $x+h$ và $x-h$. |
| $\hat y$, $w$, $b$ | y mũ, w, b | Giá trị dự đoán, hệ số góc và hệ số chặn của đường thẳng $\hat y=wx+b$. |
| $x_i$, $y_i$, $r_i$, $n$ | x chỉ số i, y chỉ số i, r chỉ số i, n | Đầu vào, giá trị mục tiêu và phần dư của mẫu $i$, với tổng cộng $n$ mẫu. |
| $L$, $\sum_i$ | hàm mất mát L, tổng theo i | Mất mát bình phương trung bình và phép cộng qua tất cả các mẫu. |
| $\partial L/\partial w$, $\nabla L$ | đạo hàm riêng của L theo w, gradient của L | Ký hiệu đầu theo dõi mức thay đổi khi thay $w$ và giữ $b$ cố định. Ký hiệu sau gom các đạo hàm riêng theo thứ tự tham số $(w,b)$. |
| $\theta$, $\eta$, $\Delta$ | theta, eta, delta hoa | Các chữ Hy Lạp biểu thị vector tham số $(w,b)$, tốc độ học và độ dịch chuyển của tham số. Bước sai phân $h$ dùng để ước lượng đạo hàm. |
| $\approx$, $\lVert\nabla L\rVert$ | xấp xỉ bằng, chuẩn của gradient | Quan hệ xấp xỉ và độ dài Euclid của vector gradient. |

## 1. Từ cát tuyến đến độ dốc tại một điểm

Thương $(f(x+h)-f(x))/h$ là độ dốc giữa hai điểm. Đạo hàm là giới hạn của thương này khi $h$ tiến về không, nếu giới hạn tồn tại. Với $f(x)=x^3$, đạo hàm tại $x=2$ là $12$. Sai phân trung tâm lấy giá trị hàm ở hai phía:

$$
\frac{f(x+h)-f(x-h)}{2h}=3x^2+h^2.
$$

Với hàm bậc ba này, giảm $h$ mười lần làm sai số trong số học chính xác giảm một trăm lần. Trong tính toán dấu phẩy động, phép trừ hai giá trị quá gần nhau có thể làm mất chữ số có nghĩa. Khi bước quá nhỏ, giảm thêm $h$ có thể khiến kết quả kém chính xác. Dùng sai phân để kiểm tra đạo hàm tại một điểm.

## 2. Giữ một tham số cố định

Với đường thẳng $\hat y=wx+b$, gọi phần dư là $r_i=wx_i+b-y_i$ và loss bình phương trung bình là $L=\frac{1}{n}\sum_i r_i^2$. Khi thay đổi $w$, phần dư $r_i$ thay đổi với tốc độ $x_i$. Khi thay đổi $b$, tốc độ là 1. Đạo hàm của bình phương phần dư bằng tốc độ này nhân với $2r_i$:

$$
\frac{\partial L}{\partial w}=\frac{2}{n}\sum_i r_i x_i,
\qquad
\frac{\partial L}{\partial b}=\frac{2}{n}\sum_i r_i.
$$

Với các mẫu $(0,1), (1,3), (2,5)$ và tham số $(1,0)$, phần dư là $(-1,-2,-3)$. Gradient theo thứ tự $(w,b)$ là $(-16/3,-4)$. Khi kiểm tra bằng tính toán số, thay đổi từng tọa độ và giữ tọa độ kia cố định.

## 3. Dùng gradient và chọn kích thước bước

Gradient descent trừ $\eta\nabla L$ khỏi vector tham số. Với dịch chuyển nhỏ $\Delta$, xấp xỉ Taylor bậc nhất là $L(\theta+\Delta)\approx L(\theta)+\nabla L(\theta)\cdot\Delta$. Vì vậy, $\Delta=-\eta\nabla L$ dự đoán loss giảm cục bộ một lượng $\eta\lVert\nabla L\rVert^2$ khi gradient khác không và bước đủ nhỏ.

Trong ví dụ, learning rate 0.1 làm loss giảm từ khoảng 4.67 xuống 1.28. Với rate 1.0, tham số đi xa đến mức loss tăng lên khoảng 66.30. Hai bước cùng hướng lúc xuất phát. Độ cong giải thích vì sao kết quả cuối khác nhau. Hessian của loss có hai hàng $(10/3,2)$ và $(2,2)$, ghi tốc độ thay đổi của các thành phần gradient. Xấp xỉ Taylor bậc hai tính thêm độ cong này.

Khi có nhiều đầu ra, gom các đạo hàm riêng thành Jacobian với mỗi hàng tương ứng một đầu ra và mỗi cột tương ứng một đầu vào. Tích phân mô tả sự tích lũy. Chẳng hạn, tích phân mật độ xác suất trên một khoảng cho xác suất của khoảng đó. Bài sau dùng quy tắc dây chuyền để tính đạo hàm qua nhiều phép toán liên tiếp.
