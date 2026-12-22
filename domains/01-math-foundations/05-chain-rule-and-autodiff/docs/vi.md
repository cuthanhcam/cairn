---
kind: article
id: autodiff-through-shared-computations
title: Gradient truyền qua các phép tính dùng chung như thế nào
lang: vi
status: ready
description: Theo quy tắc dây chuyền qua hai đường đến cùng một đầu vào rồi xây bộ vi phân tự động chế độ ngược nhỏ.
derived_from: ["lesson:01.05"]
publish: false
publication:
  slug: gradient-qua-phep-tinh-dung-chung
  subtitle: Theo dõi từng đạo hàm cục bộ trong lượt lan truyền ngược
---

# Gradient truyền qua các phép tính dùng chung như thế nào

<!-- cairn:repo-only -->

[English](en.md) · [Bài học](../README.vi.md) · [Lab Python](../code/autodiff.py)

<!-- /cairn:repo-only -->

Bạn có thể tính đạo hàm của một phép toán trên giấy. Một mô hình gồm nhiều phép toán nối tiếp nhau và có thể dùng cùng một đầu vào nhiều lần. Vi phân tự động ghi lại cách từng kết quả được tính rồi kết hợp các đạo hàm cục bộ.

## Ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $x,y,m,s,L$ | x, y, m, s, L | Hai đầu vào $x,y$, tích trung gian $m$, tổng trung gian $s$ và đầu ra vô hướng $L$. |
| $\partial L/\partial x$ | đạo hàm riêng của L theo x | Độ nhạy của đầu ra đối với $x$ khi giữ $y$ cố định. |
| $\bar{s}$ | s gạch trên | Trong chế độ ngược, độ nhạy tích lũy của $L$ đối với $s$, bằng $\partial L/\partial s$. |
| $\dot{x}$, $\dot{s}$ | x chấm, s chấm | Trong chế độ thuận, đây là giá trị tangent tại $x$ và giá trị được truyền đến $s$. Giá trị khởi tạo $(\dot{x},\dot{y})=(1,0)$ đo thay đổi theo hướng $x$ khi $y$ giữ nguyên. |
| $xy$, $s\cdot s$ | x nhân y, s nhân s | Các phép nhân số vô hướng. Lab viết phép thứ hai là `s * s`, với hai cạnh toán hạng trỏ tới cùng một nút. |

## 1. Tách hàm số thành các phép toán

Đặt $m=xy$, $s=m+x$ và $L=s^2$. Tại $(x,y)=(2,3)$, lượt tính xuôi cho $m=6$, $s=8$ và $L=64$. Đồ thị ghi các phép toán và liên kết từ chúng về đầu vào tương ứng.

Quy tắc dây chuyền nhân các đạo hàm dọc mỗi đường. Với $\bar{s}=\partial L/\partial s=2s=16$, đường trực tiếp từ $s$ về $x$ đóng góp $16\cdot 1=16$. Đường qua $m$ đóng góp $16\cdot 1\cdot y=48$. Cộng lại được $\partial L/\partial x=64$. Đường duy nhất từ $s$ về $y$ đi qua $m$ và đóng góp $16\cdot 1\cdot x=32$.

## 2. Duyệt ngược đồ thị

Khởi tạo đạo hàm tại đầu ra bằng 1 vì $\partial L/\partial L=1$. Xử lý mỗi phép toán sau khi đã nhận đủ đóng góp từ các bước dùng kết quả của nó. Với mỗi cạnh về một đầu vào, nhân đạo hàm đã tích lũy tại kết quả với đạo hàm cục bộ trên cạnh đó, rồi cộng vào đạo hàm của đầu vào.

Trong lab, $s^2$ được viết thành `s * s`. Phép nhân có một cạnh cho mỗi toán hạng. Mỗi cạnh đóng góp 8 về cùng nút $s$, tổng cộng $16$. Duyệt một nút một lần và giữ cả hai cạnh để tính đủ hai đóng góp.

## 3. Chọn chiều truyền đạo hàm

Chế độ xuôi truyền giá trị cùng tốc độ thay đổi theo một hướng. Khởi tạo $(\dot{x},\dot{y})=(1,0)$ để đo độ nhạy theo trục x. Khi đó $\dot{m}=y\dot{x}+x\dot{y}=3$, $\dot{s}=4$ và $\dot{L}=2s\dot{s}=64$. Khởi tạo $(0,1)$ ở một lượt riêng sẽ cho đạo hàm theo y.

Chế độ ngược bắt đầu từ đầu ra đã chọn và cho cả hai đạo hàm đầu vào sau một lượt đi ngược trên đồ thị này. Đó là lý do nó hữu ích với một loss vô hướng có nhiều tham số. Chế độ xuôi phù hợp khi chỉ quan tâm đến ít hướng đầu vào. Cả hai dùng quy tắc dây chuyền và tính với độ chính xác số hữu hạn.

## 4. Đối chiếu bằng một phương pháp khác

Ta có thể tính biểu thức $[x(y+1)]^2$ trực tiếp mà không dựng đồ thị. Thay đổi nhẹ từng đầu vào rồi so sánh sai phân trung tâm với đạo hàm từ đồ thị. Cách này kiểm tra cả số học lẫn cách xử lý đầu vào dùng chung. Lab hỗ trợ phép cộng và nhân vô hướng. Hệ thống lớn hơn dùng cùng quy tắc cộng đóng góp cho các phép toán tensor và theo dõi cách kích thước của chúng thay đổi.
