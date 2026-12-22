---
kind: article
id: linear-algebra-intuition-and-projections
title: Trực giác đại số tuyến tính
lang: vi
status: ready
description: Dùng hình học vector để suy dẫn phép chiếu trực giao rồi kiểm tra kết quả bằng tích vô hướng và bình phương tối thiểu.
derived_from: ["lesson:01.01"]
publish: false
publication:
  slug: truc-giac-dai-so-tuyen-tinh-va-phep-chieu
  subtitle: Từ độ dài vector và tích vô hướng đến phép chiếu trực giao
---

# Trực giác đại số tuyến tính

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md)

<!-- /cairn:repo-only -->

## Ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $v$, $u$ | v, u | Vector đầu vào và vector chỉ phương. Cần $u\ne0$ để $u$ sinh ra một đường thẳng. |
| $t$, $p$, $r$ | t, p, r | Hệ số vô hướng dọc theo $u$, vector hình chiếu $p=tu$ và vector phần dư $r=v-p$. |
| $u\cdot v$ | tích vô hướng của u và v | Tổng các tích của những tọa độ tương ứng. |
| $\lVert v\rVert$ | chuẩn của v | Độ dài Euclid, bằng căn bậc hai của tổng bình phương các tọa độ. |
| $\Longrightarrow$ | suy ra | Điều kiện bên trái dẫn tới kết luận bên phải. |

## Tọa độ, chuẩn và hướng

Vector là một dãy tọa độ có thứ tự. Thứ tự xác định ý nghĩa của từng thành phần. Chẳng hạn, đầu vào `(3, 4)` có thể biểu diễn hai đặc trưng với giá trị lần lượt là ba và bốn đơn vị. Xét về hình học, chuẩn Euclid của vector này là $\sqrt{3^2 + 4^2}=5$. Chia cho chuẩn cho ta vector đơn vị $(3/5, 4/5)$ cùng hướng.

Trong hệ tọa độ Euclid, tích vô hướng là tổng các tích theo từng thành phần. Hai vector khác không trực giao khi tổng đó bằng không. Tích vô hướng còn phụ thuộc vào độ dài. Chia nó cho tích hai chuẩn sẽ cho cosine của góc giữa hai vector.

## Suy dẫn phép chiếu

Cho vector đầu vào $v$ và hướng khác không $u$. Điểm gần $v$ nhất trên đường thẳng sinh bởi $u$ có dạng $p=tu$. Tại điểm đó, phần dư $r=v-tu$ vuông góc với đường thẳng. Nếu phần dư vẫn có thành phần dọc theo đường, ta có thể dịch một đoạn nhỏ theo thành phần đó để giảm bình phương khoảng cách. Vì vậy

$$
u\cdot(v-tu)=u\cdot v-t(u\cdot u)=0
\qquad\Longrightarrow\qquad
t=\frac{u\cdot v}{u\cdot u}.
$$

Mẫu số dương với mọi $u$ khác không. Khai triển $\lVert v-tu\rVert^2$ cũng cho một hàm bậc hai theo $t$ với hệ số bậc hai $u\cdot u$ dương. Do đó điểm dừng là cực tiểu duy nhất.

Với $v=(3,4)$ và $u=(2,1)$, tử số là $10$ và mẫu số là $5$. Vậy $t=2$, $p=(4,2)$ và $r=(-1,2)$. Hai cách kiểm tra độc lập là $p+r=v$ và $r\cdot u=-2+2=0$. Nhân vector hướng với một hệ số khác không sẽ đổi $t$, còn đường thẳng và điểm chiếu giữ nguyên.

Phép chiếu giúp tách phần của một vector nằm dọc theo vector khác. Chẳng hạn, trừ phép chiếu của $v$ lên $u$ ta có một ứng viên trực giao để làm vector cơ sở thứ hai. Trong số học chính xác, phần dư bằng không có nghĩa là $v$ đã nằm trong không gian sinh bởi $u$. Đây là ý tưởng của bước hai vector trong Gram–Schmidt.

## Liên hệ với một lớp ML

Với $v=(3,4)$, lấy ma trận có hai hàng $(1,2)$ và $(-1,1)$. Đầu ra là $(11,1)$ vì hàng đầu tính $1(3)+2(4)$ và hàng sau tính $-1(3)+1(4)$. Một lớp dense với đầu vào là vector cột thực hiện phép tính này với mỗi hàng trọng số cho một đơn vị đầu ra. Sau đó lớp có thể cộng bias và áp dụng hàm kích hoạt.

## Kiểm tra phần triển khai

<!-- cairn:repo-only -->

Đọc [mã nguồn](../code/projections.py), rồi chạy các lệnh ở trang bài học.

<!-- /cairn:repo-only -->

Phần đối chiếu NumPy giải bài toán bình phương tối thiểu với một cột theo cách độc lập với công thức hệ số tự triển khai. Khi so sánh quanh số không, dùng ngưỡng sai số tuyệt đối vì phần dư dấu phẩy động có thể rất nhỏ mà vẫn khác không. Bài demo dùng các số hữu hạn có độ lớn vừa phải và các vector cùng số chiều.
