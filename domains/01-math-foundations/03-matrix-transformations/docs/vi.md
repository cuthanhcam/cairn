---
kind: article
id: matrix-transformations-and-eigenvectors
title: Ma trận biến đổi không gian như thế nào
lang: vi
status: ready
description: Theo dõi vector cơ sở qua phép quay, co giãn, trượt và phản xạ rồi đọc diện tích và hướng riêng từ cùng một ma trận.
derived_from: ["lesson:01.03"]
publish: false
publication:
  slug: ma-tran-bien-doi-khong-gian
  subtitle: Từ các cột của ma trận đến diện tích, hướng và vector riêng
---

# Ma trận biến đổi không gian như thế nào

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/transformations.py) · [Đối chiếu NumPy](../code/compare_numpy.py)

<!-- /cairn:repo-only -->

Một ma trận 2D mô tả cách cả mặt phẳng được biến đổi. Để hình dung, hãy bắt đầu với hai trục tọa độ. Sau đó xem hướng nào vẫn nằm trên đường thẳng cũ và khi nào có thể tìm lại hình ban đầu.

## Ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $A$, $v$, $Av$ | A, v, A nhân v | Ma trận biến đổi, vector cột đầu vào và ảnh của vector đó. Các chữ $x,y,z$ chỉ các tọa độ. |
| $e_1$, $e_2$ | e chỉ số 1, e chỉ số 2 | Vector cơ sở chuẩn dọc theo trục x và trục y. |
| $R$, $S$, $RS$ | R, S, R nhân S | Phép quay, phép co giãn và phép hợp thực hiện co giãn trước. |
| $\theta$ | theta | Chữ Hy Lạp biểu thị góc quay. Lab nhận góc theo đơn vị độ. |
| $\det(A)$ | định thức của A | Trong hai chiều, trị tuyệt đối cho hệ số thay đổi diện tích. Khi định thức khác 0, dấu của nó cho biết hướng được giữ hay đảo. |
| $\lambda$, $I$ | lambda, ma trận đơn vị | Chữ Hy Lạp biểu thị trị riêng và ma trận giữ nguyên mọi đầu vào khi nhân. |
| $P$, $\operatorname{diag}(2,1)$ | P, ma trận đường chéo có các phần tử 2 và 1 | Các cột của $P$ là các vector riêng. Ma trận đường chéo chứa các trị riêng tương ứng theo cùng thứ tự. |
| $i$ | đơn vị ảo | Số phức thỏa mãn $i^2=-1$. |

## 1. Đọc các cột như ảnh của vector cơ sở

Ta dùng quy ước vector cột. Gọi $e_1=(1,0)$ và $e_2=(0,1)$. Với mọi $(x,y)$,

$$
A(xe_1+ye_2)=xAe_1+yAe_2.
$$

Cột đầu của $A$ là $Ae_1$, cột thứ hai là $Ae_2$. Khi biết hai vector cơ sở đi đâu, ta tính ảnh của mọi đầu vào bằng tổng có trọng số của hai cột. Chẳng hạn, phép trượt theo x đưa $e_1$ đến $(1,0)$ và $e_2$ đến $(1,1)$, nên $(2,1)$ được đưa đến $2(1,0)+(1,1)=(3,1)$.

| Phép biến đổi | Hai hàng của ma trận | Ảnh của `(2, 1)` | Tác động hình học |
| --- | --- | --- | --- |
| Co giãn x theo 3, y theo 2 | `(3, 0), (0, 2)` | `(6, 2)` | Co giãn riêng theo từng trục. |
| Quay 90° ngược chiều kim đồng hồ | `(0, -1), (1, 0)` | `(-1, 2)` | Giữ độ dài và góc. |
| Trượt theo x | `(1, 1), (0, 1)` | `(3, 1)` | Dịch tọa độ x một lượng bằng y và giữ diện tích. |
| Phản xạ qua trục x | `(1, 0), (0, -1)` | `(2, -1)` | Giữ độ dài và đảo hướng. |

Với góc $\theta$ bất kỳ, ảnh của vector cơ sở thứ nhất là $(\cos\theta,\sin\theta)$ và ảnh của vector thứ hai là $(-\sin\theta,\cos\theta)$. Dùng hai ảnh này làm hai cột sẽ được ma trận quay. Trong 3D, quay quanh trục z áp dụng phép quay đó cho $(x,y)$ và giữ $z$ cố định. Ở góc 90°, điểm $(2,1,3)$ trở thành $(-1,2,3)$.

## 2. Thực hiện ma trận gần vector nhất trước

Gọi $S$ là phép co giãn theo $(3,2)$ và $R$ là phép quay 90° ngược chiều kim đồng hồ. Co giãn trước tương ứng với $R(Sv)=(RS)v$. Với $v=(2,1)$, điểm trung gian là $(6,2)$ và kết quả là $(-2,6)$. Đảo thứ tự thành $S(Rv)$ sẽ đi qua $(-1,2)$ và cho kết quả $(-3,4)$.

Để dựng các cột của $RS$ bằng tay, theo dõi từng vector cơ sở qua hai bước. Vector thứ nhất đi từ $(1,0)$ đến $(3,0)$ rồi đến $(0,3)$. Vector thứ hai đi từ $(0,1)$ đến $(0,2)$ rồi đến $(-2,0)$. Áp dụng ma trận thu được cho $(2,1)$ sẽ cho $2(0,3)+(-2,0)=(-2,6)$.

## 3. Dùng định thức để đo diện tích và xác định hướng

Ảnh của hai vector cơ sở tạo thành hai cạnh của hình vuông đơn vị sau biến đổi. Nếu các cột đó là $(a,c)$ và $(b,d)$ thì diện tích có dấu là $ad-bc$. Với $RS$, kết quả là $0\cdot0-(-2)\cdot3=6$.

- Giá trị tuyệt đối cho hệ số thay đổi diện tích. Định thức 6 nghĩa là diện tích gấp sáu lần ban đầu.
- Dấu cho biết hướng được giữ hay đảo. Phản xạ qua trục x có định thức $-1$.
- Định thức bằng không nghĩa là hai cột sinh ra một không gian ít hơn hai chiều. Chẳng hạn, co giãn x theo hệ số 0 đưa $(2,1)$ và $(8,1)$ đến cùng một điểm, nên tọa độ x ban đầu bị mất.

## 4. Tìm những hướng vẫn nằm trên đường thẳng cũ

Vector khác không $v$ là vector riêng nếu $Av=\lambda v$. Trị riêng $\lambda$ là hệ số co giãn có dấu dọc theo đường thẳng do $v$ sinh ra. Khi $\lambda=0$, phép biến đổi đưa cả đường thẳng về gốc tọa độ. Muốn tìm các giá trị $\lambda$, giải $\det(A-\lambda I)=0$ để phương trình $(A-\lambda I)v=0$ có thể có nghiệm khác không.

Với $A=\begin{bmatrix}2&1\\0&1\end{bmatrix}$, phương trình đặc trưng là $(2-\lambda)(1-\lambda)=0$. Với $\lambda=2$, chọn $v=(1,0)$. Với $\lambda=1$, chọn $v=(-1,1)$. Nhân trực tiếp cho $A(1,0)=(2,0)$ và $A(-1,1)=(-1,1)$. Hai vector riêng độc lập tạo thành một cơ sở. Nếu $P$ nhận hai vector ấy làm cột, ta viết được $A=P\operatorname{diag}(2,1)P^{-1}$.

Hai phép biến đổi khác cho thấy giới hạn của cách nhìn này. Phép trượt theo x có trị riêng 1 lặp lại và chỉ có một hướng vector riêng độc lập. Phép quay 90° có trị riêng $i$ và $-i$ trên trường số phức. Trong mặt phẳng thực, mọi đường thẳng qua gốc đều bị quay 90°, nên không có vector riêng thực.

Trong PCA, ta áp dụng cách nhìn này cho ma trận hiệp phương sai. Vector riêng cho các hướng chính, còn trị riêng tương ứng cho phương sai dọc theo từng hướng. Lab tính nghiệm của đa thức đặc trưng 2 × 2 cho các ví dụ nhỏ rồi đối chiếu với NumPy. Với ma trận lớn hoặc có thang số chênh lệch mạnh, dùng các thuật toán số đã được kiểm chứng.
