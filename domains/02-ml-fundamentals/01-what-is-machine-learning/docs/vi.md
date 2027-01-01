---
kind: article
id: from-prediction-task-to-baseline
title: Bắt đầu bài toán machine learning bằng baseline
lang: vi
status: ready
description: Xác định bài toán dự đoán thời gian chạy và đánh giá baseline học từ các tác vụ trước trên các tác vụ đến sau.
derived_from: ["lesson:02.01"]
publish: false
publication:
  slug: tu-bai-toan-du-doan-den-baseline
  subtitle: Xác định mục tiêu, thời điểm dự đoán, cách chia và chỉ số trước khi khớp mô hình
---

# Bắt đầu bài toán machine learning bằng baseline

<!-- cairn:repo-only -->

[English](en.md) · [Bài học và lab](../README.vi.md) · [Mã Python](../code/runtime_baseline.py)

<!-- /cairn:repo-only -->

## Bài toán và baseline

Trước khi một tác vụ build bắt đầu, hãy ước lượng nó sẽ chạy bao nhiêu giây để hệ thống xếp lịch. Bắt đầu với một giá trị dự đoán cho mọi tác vụ, là thời gian chạy trung bình của các tác vụ trước đó. Baseline này tạo mốc đo được để đối chiếu với mô hình dùng thêm thông tin.

## Dữ liệu, mục tiêu và ký hiệu

| Ký hiệu | Cách đọc | Ý nghĩa trong bài |
| --- | --- | --- |
| $x_i$, $y_i$ | x chỉ số i, y chỉ số i | Số file thay đổi và thời gian chạy quan sát được, tính theo giây, của tác vụ $i$. |
| $\hat y_i$, $\bar y_{\mathrm{train}}$ | y mũ chỉ số i, trung bình y trên tập train | Thời gian dự đoán và thời gian trung bình của các tác vụ dùng để huấn luyện. |
| $e_i=y_i-\hat y_i$ | sai số tác vụ i | Số giây giá trị quan sát vượt giá trị dự đoán. Sai số dương nghĩa là dự đoán quá thấp. |
| $m$ | m | Số tác vụ giữ lại để đánh giá. |

Số file thay đổi đã biết khi xếp hàng tác vụ. Thời gian chạy chỉ có sau khi tác vụ kết thúc. Mỗi hàng nối một đặc trưng có thể dùng với một nhãn cho học có giám sát. Dự đoán thời gian là hồi quy. Dự đoán một nhóm, chẳng hạn tác vụ có vượt ngân sách thời gian đã định trước hay không, là phân loại. Học không giám sát có thể tìm cấu trúc trong hồ sơ tác vụ chưa gắn nhãn, còn học tăng cường dùng phản hồi từ một chuỗi quyết định xếp lịch. Lab tập trung vào hồi quy có giám sát.

## Học từ quá khứ, đánh giá trên dữ liệu đến sau

Mô hình học tham số từ dữ liệu. Với baseline hằng số, bước khớp mô hình là tính $\bar y_{\mathrm{train}}$. Ngay cả mô hình hằng số cũng có bước học và bước đánh giá riêng. Dùng tác vụ 1–8 để huấn luyện và tác vụ 9–12 để đánh giá cuối. Trong dữ liệu mô phỏng, mã tác vụ thể hiện thứ tự thời gian. Cách chia này phản ánh mục đích dự đoán các tác vụ đến sau.

Kiểm tra đặc trưng nào đã có tại thời điểm dự đoán. Giờ kết thúc chỉ được ghi sau khi tác vụ hoàn tất nên sẽ tiết lộ thông tin về đáp án. Đây là rò rỉ mục tiêu. Dùng nhãn tác vụ 9–12 để huấn luyện cũng làm sai lệch đánh giá. Trong dự án lớn hơn, dùng tập validation riêng để chọn mô hình hoặc cấu hình, rồi giữ tập đánh giá cuối cho phép so sánh độc lập.

## Đánh giá sai số trên tập giữ lại

Tổng thời gian của tám tác vụ đầu là 189 giây, nên dự đoán mỗi tác vụ sau là $189/8=23.625$ giây. So sánh với thời gian quan sát 17, 29, 38 và 28. Sai số tuyệt đối đầu tiên là $\lvert17-23.625\rvert=6.625$ giây. Tính sai số tuyệt đối trung bình (MAE) và căn sai số bình phương trung bình (RMSE) trên bốn hàng giữ lại.

$$
\operatorname{MAE}=\frac{1}{m}\sum_{i=1}^{m}\lvert e_i\rvert,
\qquad
\operatorname{RMSE}=\sqrt{\frac{1}{m}\sum_{i=1}^{m} e_i^2}.
$$

Lab cho MAE 7.6875 giây và RMSE khoảng 8.6395 giây. Cả hai chỉ số dùng đơn vị giây. Bình phương trước khi lấy trung bình làm RMSE nhạy hơn với các sai số lớn. Tác vụ 11 có sai số tuyệt đối lớn nhất ở đây, bằng 14.375 giây. Giữ nguyên bốn hàng và hai chỉ số này cho lần đối chiếu mô hình đầu tiên.

## Diễn giải và giới hạn

Mô hình có lý do để dùng thêm đặc trưng nếu cải thiện so với baseline trong cùng cách đánh giá. Ví dụ bốn tác vụ chỉ minh họa cách so sánh. Khi áp dụng thực tế, hãy xem sai số theo thời gian và loại tải, xác định chi phí của dự đoán quá cao và quá thấp, rồi thu thập đủ tác vụ đến sau để xem mức cải thiện có nhất quán không. Nếu đã có quy tắc xếp lịch đáng tin cậy, có thể dùng quy tắc đó làm baseline.
