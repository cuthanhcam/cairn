---
kind: article
id: matrix-shapes-and-dense-layers
title: Đọc kích thước ma trận để hiểu một lớp dense
lang: vi
status: ready
description: Đi từ phép tính từng ô đến lớp dense xử lý cả batch, rồi dùng nghịch đảo ma trận 2 × 2 để hiểu khi nào thông tin đầu vào bị mất.
derived_from: ["lesson:01.02"]
publish: false
publication:
  slug: kich-thuoc-ma-tran-va-lop-dense
  subtitle: Nhìn kích thước trước, tính tay một ví dụ rồi kiểm tra bằng Python
---

# Đọc kích thước ma trận để hiểu một lớp dense

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/matrices.py) · [Đối chiếu NumPy](../code/compare_numpy.py) · [Bài trước](../../01-linear-algebra-intuition/README.vi.md)

<!-- /cairn:repo-only -->

Một lớp dense gói nhiều phép tính trong `relu(X @ W + b)`. Kích thước cho biết giá trị nào tương tác với nhau, có bao nhiêu đầu ra và lỗi sai chiều phát sinh ở đâu. Hãy ghi kích thước ra trước khi tính từng số.

## Ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| `X`, `W`, `b` | X, W, b | Lô mẫu, ma trận trọng số và vector bias. Mỗi hàng của `X` là một mẫu, còn mỗi cột của `W` tạo ra một đặc trưng đầu ra. |
| `m`, `n`, `p` | m, n, p | Kích thước trục hàng, trục chung và trục cột đầu ra trong quy tắc kích thước của phép nhân ma trận. |
| `X[i, j]` | X ở hàng i, cột j | Một phần tử của mảng NumPy, với chỉ số bắt đầu từ 0. Lab dùng tuple lồng nhau nên viết `X[i][j]`. |
| $A$, $B$ và $a,b,c,d$ | A và B viết hoa, a đến d viết thường | Hai ma trận ví dụ và bốn phần tử của ma trận 2 × 2 tổng quát, đọc theo từng hàng. Trong công thức nghịch đảo, $b$ viết thường là một phần tử ma trận. |
| $A\odot B$, $AB$ | tích theo phần tử, tích ma trận | NumPy viết tương ứng là `A * B` và `A @ B`. |
| $A^{-1}$, $I$ | nghịch đảo của A, ma trận đơn vị | Khi nghịch đảo tồn tại, $AA^{-1}=I$. Ma trận đơn vị giữ nguyên vector khi nhân với nó. |
| $\max(0,z)$ | giá trị lớn hơn giữa 0 và z | Hàm ReLU áp dụng cho một giá trị $z$ trước kích hoạt. |

## 1. Gán ý nghĩa cho từng trục

Vector `(1, 2, -1)` có thể biểu diễn ba đặc trưng của một mẫu. Ma trận batch đặt mỗi mẫu trên một hàng. Với batch hai hàng và ba cột, `X[1, 2]` là đặc trưng thứ ba của mẫu thứ hai. Chuyển vị một ma trận có kích thước `(m, n)` sẽ hoán đổi hai trục và cho kích thước `(n, m)`.

| Phép toán | Quy tắc kích thước trong lab | Cách tính |
| --- | --- | --- |
| Cộng hoặc nhân theo phần tử | Hai đầu vào cùng kích thước → giữ nguyên kích thước | Kết hợp hai ô cùng hàng và cột. |
| Chuyển vị | `(m, n) → (n, m)` | Ô hàng `i`, cột `j` chuyển thành hàng `j`, cột `i`. |
| Nhân ma trận | `(m, n) @ (n, p) → (m, p)` | Lấy tích vô hướng của từng hàng bên trái với từng cột bên phải. |
| Cộng bias theo đặc trưng | `(m, p) + (p,) → (m, p)` | Cộng cùng một dãy `p` giá trị bias cho mọi mẫu. |

## 2. Tính một ô trước khi tính cả ma trận

Lấy $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$ và $B=\begin{bmatrix}2&0\\1&3\end{bmatrix}$. Tại ô trên cùng bên trái, phép nhân theo phần tử cho $1\cdot2=2$. Phép nhân ma trận cho $1\cdot2+2\cdot1=4$, là tích vô hướng của hàng đầu với cột đầu. Hai kết quả đầy đủ là

$$
A\odot B=\begin{bmatrix}2&0\\3&12\end{bmatrix},
\qquad
AB=\begin{bmatrix}4&6\\10&12\end{bmatrix}.
$$

Hai đầu ra có thể cùng kích thước mà giá trị vẫn khác nhau. Trong NumPy, `*` trên mảng là nhân theo phần tử, còn `@` là nhân ma trận. Lab Python yêu cầu hai đầu vào bằng kích thước cho phép toán theo phần tử để bạn thấy rõ sự khác biệt.

## 3. Theo dõi một mẫu qua lớp dense

Cho `X` có kích thước `(2, 3)`, `W` là `(3, 2)` và `b` là `(2,)`. Chiều chung 3 đếm số đặc trưng đầu vào. Hai cột của `W` chứa trọng số cho hai đặc trưng đầu ra. Lab dùng:

```text
X = [[ 1, 2, -1],       W = [[2, -1],      b = [1, -5]
     [-1, 1,  2]]            [0,  3],
                             [1,  1]]
```

- Phép nhân ma trận cho hai hàng `(1, 4)` và `(0, 6)`.
- Cộng bias cho `(2, -1)` và `(1, 1)`. Broadcasting áp dụng `(1, -5)` cho từng hàng. Các trục cuối cùng đều có độ dài 2, còn trục đầu ngầm định của bias có độ dài 1 nên có thể lặp qua batch.
- ReLU, tức $\max(0,z)$, cho kết quả `(2, 0)` và `(1, 1)`.

Với một mẫu ở dạng vector cột, trọng số cho mỗi đầu ra có thể được đặt trên một hàng. Ở đây, mỗi mẫu nằm trên một hàng và trọng số của mỗi đầu ra nằm trên một cột. Phép chuyển vị liên hệ hai cách biểu diễn trọng số.

## 4. Xem có thể đảo ngược phép biến đổi không

Ma trận 2 × 2 với hai hàng $(a,b)$ và $(c,d)$ có định thức $ad-bc$. Khi định thức khác không, nghịch đảo là

$$
A^{-1}=\frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}.
$$

Ma trận $A$ trong ví dụ có định thức $-2$. Hãy nhân để kiểm tra $AA^{-1}=I$. Ma trận có hai hàng $(1,2)$ và $(2,4)$ có định thức bằng không. Cả $(0,0)$ lẫn $(2,-1)$ đều bị biến đổi thành $(0,0)$, nên không thể suy ra duy nhất đầu vào ban đầu. Đó là lý do lab kiểm tra trường hợp suy biến.

Công thức này phù hợp với ví dụ nhỏ. Khi các hàng gần phụ thuộc tuyến tính, sai số làm tròn có thể bị khuếch đại. Với hệ tuyến tính thực tế, nên giải hệ bằng thuật toán số và kiểm tra điều kiện số khi cần. Phần đối chiếu NumPy kiểm tra nghịch đảo nhỏ và lớp dense xử lý batch với các phép toán của thư viện.
