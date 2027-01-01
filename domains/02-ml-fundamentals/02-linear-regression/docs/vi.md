---
kind: article
id: first-held-out-linear-regression
title: Khớp đường thẳng và kiểm tra trên các tác vụ đến sau
lang: vi
status: ready
description: Suy dẫn hồi quy tuyến tính đơn và đối chiếu sai số trên tập giữ lại với baseline hằng số.
derived_from: ["lesson:02.02"]
publish: false
publication:
  slug: hoi-quy-tuyen-tinh-tren-tap-giu-lai
  subtitle: Đưa nghiệm bình phương tối thiểu vào phép so sánh mô hình
---

# Khớp đường thẳng và kiểm tra trên các tác vụ đến sau

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/runtime_regression.py)

<!-- /cairn:repo-only -->

## Bài toán và baseline

Baseline hằng số dự đoán 23.625 giây cho mọi tác vụ build. Số file thay đổi có giúp dự đoán tốt hơn không? Khớp một đường thẳng trên tác vụ 1–8 rồi đối chiếu hai mô hình trên tác vụ 9–12 với cùng MAE và RMSE. Giữ nguyên quy tắc về thời điểm dự đoán. Đặc trưng đã có khi tác vụ được xếp hàng, còn thời gian chạy được quan sát sau khi tác vụ hoàn thành.

## Dữ liệu, mục tiêu và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $x_i$, $y_i$, $\hat y_i$ | x chỉ số i, y chỉ số i, y mũ chỉ số i | Số file thay đổi, thời gian quan sát tính theo giây và thời gian dự đoán của tác vụ $i$. |
| $b$, $w$ | b, w | Hệ số chặn theo giây và hệ số góc theo giây trên mỗi file. |
| $\bar x$, $\bar y$ | x gạch trên, y gạch trên | Trung bình đặc trưng và mục tiêu tính từ các tác vụ thuộc tập train. |
| $r_i=y_i-\hat y_i$ | phần dư của tác vụ i | Thời gian quan sát trừ thời gian dự đoán. |

## Khớp đường thẳng bằng cách trừ trung bình

Đường thẳng dự đoán là $\hat y_i=b+wx_i$. Bình phương tối thiểu chọn hệ số làm tổng bình phương phần dư trên tập train nhỏ nhất. Đặt tổng phần dư bằng 0 cho ta $b=\bar y-w\bar x$. Thế biểu thức này vào từng phần dư, rồi đặt tích vô hướng giữa đặc trưng đã trừ trung bình và phần dư bằng 0. Kết quả là

$$
w=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},
\qquad
b=\bar y-w\bar x.
$$

Các điều kiện bình phương tối thiểu này tương đương hệ phương trình chuẩn với hai cột. Trừ trung bình làm rõ vai trò của độ phân tán đặc trưng. Nếu mọi giá trị đặc trưng bằng nhau, mẫu số bằng 0 và dữ liệu chỉ xác định được một dự đoán hằng số. Bộ tối ưu dạng lặp cũng có thể khớp cùng hàm mục tiêu. Ở đây, phép tính trực tiếp cho ta một mốc đối chiếu độc lập.

## Đánh giá trên cùng các hàng

Với tám tác vụ train, $\bar x=3.875$ file và $\bar y=23.625$ giây. Tổng tích sau khi trừ trung bình bằng 82.625, và tổng bình phương của đặc trưng sau khi trừ trung bình bằng 28.875. Từ đó $w\approx2.861472$ giây mỗi file và $b\approx12.536797$ giây. Hàm hồi quy trong thư viện chuẩn Python cho khớp cả hai hệ số. Tác vụ 9 có hai file thay đổi nên giá trị dự đoán khoảng 18.260 giây. Thời gian quan sát 17 giây cho phần dư khoảng −1.260 giây.

| Mô hình | MAE trên tập giữ lại (giây) | RMSE trên tập giữ lại (giây) |
| --- | ---: | ---: |
| Baseline trung bình tập train | 7.6875 | 8.6395 |
| Đường thẳng đã khớp | 2.5011 | 2.6919 |

## Xem phần dư và giới hạn

Đường thẳng cải thiện cả hai chỉ số quan sát được trên tập mô phỏng này. Tác vụ 11 có tám file thay đổi, vượt mức tối đa là bảy trên tập train, nên dự đoán ở đây là ngoại suy. Tác vụ 12 có bốn file, nằm trong miền train, nhưng có phần dư tuyệt đối lớn nhất. Có thể kiểm tra loại tải và tình trạng hàng đợi để tìm lời giải thích trước khi bổ sung đặc trưng. Hệ số góc mô tả mối liên hệ theo mô hình. Muốn ước lượng tác động nhân quả của việc thêm một file thay đổi, cần một thiết kế đánh giá riêng.

Bốn hàng giữ lại minh họa cách so sánh. Để ước lượng mức cải thiện có khái quát ổn định đến đâu, cần thêm quan sát về sau và cách đánh giá có tính đến tác vụ lặp lại hoặc tải dùng chung. Thêm đặc trưng sẽ mở rộng ma trận thiết kế. Khi mô hình linh hoạt hơn, chọn mô hình và regularization trở thành một phần của kế hoạch đánh giá.
