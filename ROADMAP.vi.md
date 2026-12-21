---
kind: roadmap
id: cairn-roadmap
title: Roadmap Cairn
lang: vi
status: draft
---

# Roadmap Cairn

[English](ROADMAP.md)

Cairn bắt đầu từ toán, thống kê và machine learning cổ điển, rồi mở các nhánh phát triển mô hình, hệ thống thông minh, kỹ thuật triển khai và nghiên cứu. Bản nháp này mô tả nội dung và điều kiện vào của 27 domain. Xem [bản tổng quan học tập](docs/learning-overview.vi.md) để đọc các cụm bài, số bài dự kiến và gợi ý lab.

Mã domain được giữ cố định. Các domain `00`–`19` tạo thành khung nền, còn `20`–`26` là phần mở rộng đề xuất. Điều kiện vào là năng lực nền cần cho phần cốt lõi của domain. Từng bài sẽ ghi chính xác kiến thức tiên quyết và độ sâu cần đạt.

## Lộ trình học đầu tiên

| Thứ tự | Việc thực hiện | Bằng chứng tại checkpoint |
| --- | --- | --- |
| 1. Sẵn sàng làm bài | Dùng các phần cần thiết của `00` về Python, NumPy, Git và cách tái lập phiên chạy. | Chạy lại một bài tập nhỏ trong môi trường sạch. Ghi lệnh, đầu vào và kết quả mong đợi. |
| 2. Toán và thống kê nền tảng | Học vector, phép chiếu, gradient, xác suất, lấy mẫu và độ bất định từ `01`. Làm phân tích khám phá và kiểm tra dữ liệu từ `20` song song. | Giải thích một phép suy dẫn, kiểm tra gradient bằng tính toán số, dùng mô phỏng để kiểm chứng một nhận định thống kê và ghi lại giả định cùng mức biến thiên quan sát được. |
| 3. ML cổ điển | Học hồi quy, phân loại, baseline và xác thực trong `02`. Lấy một bài tập thiết kế thực nghiệm từ `26` và các khái niệm đánh giá từ `25` khi lab cần. | Triển khai baseline, đối chiếu với thư viện, giải thích cách chia dữ liệu và chỉ số, rồi báo cáo lỗi và độ bất định trên dữ liệu giữ lại. |
| 4. Rà lại và chọn nhánh học | Xem lại phần nào có thể tự giải thích, triển khai và đánh giá. Chọn hướng đi sâu theo bằng chứng và mối quan tâm sau khi thực hành. | Gắn phép suy dẫn, code chạy được, kiểm thử và báo cáo đánh giá với mã bài tương ứng. |

Mục tiêu ban đầu là L2 cho lý thuyết hỗ trợ và L3 cho các phần triển khai và đánh giá được chọn. Chốt lịch học sau khi xác nhận thời lượng hằng tuần.

## Bản đồ domain

### Nền tảng

| Mã | Domain và phạm vi | Điều kiện vào |
| --- | --- | --- |
| 00 | **Thiết lập và công cụ.** Python, NumPy, Git, môi trường, kiểm thử, gỡ lỗi và tái lập phiên chạy. | — |
| 01 | **Nền tảng toán học.** Đại số tuyến tính, giải tích, xác suất, suy luận thống kê, tối ưu hóa và ổn định số. | 00 |
| 20 | **Khoa học dữ liệu, phân tích và BI.** SQL, phân tích khám phá, định nghĩa chỉ số, chất lượng dữ liệu, dashboard và suy luận nhân quả. | 00. Dùng 01 cho suy luận thống kê. |

### Phát triển dữ liệu và mô hình

| Mã | Domain và phạm vi | Điều kiện vào |
| --- | --- | --- |
| 02 | **Nền tảng ML.** Chia tập, baseline, hồi quy, phân loại, mô hình tổ hợp, học không giám sát và xác thực. | 01. Làm song song phần phân tích khám phá từ 20. |
| 03 | **Deep learning cốt lõi.** Mạng nơ-ron, lan truyền ngược, tối ưu, chẩn đoán huấn luyện và học biểu diễn. | 02 |
| 04 | **Thị giác máy tính.** Pipeline ảnh, phân loại, phát hiện, phân vùng và đánh giá thị giác. | 03 |
| 05 | **Xử lý ngôn ngữ tự nhiên.** Tokenization, baseline theo từ vựng, biểu diễn văn bản, mô hình chuỗi và đánh giá văn bản. | 02. Dùng 03 cho mô hình chuỗi dùng mạng nơ-ron. |
| 06 | **Tiếng nói và âm thanh.** Tín hiệu, phổ thời gian–tần số, nhận dạng, tổng hợp và xử lý theo luồng. | 01, 03 |
| 09 | **Học tăng cường.** Bandit, quyết định tuần tự, học hàm giá trị và chính sách, đánh giá trong mô phỏng. | 01. Dùng 03 cho deep RL. |
| 21 | **Kỹ thuật dữ liệu.** Nạp, lưu trữ, biến đổi, điều phối, xử lý luồng và chất lượng dữ liệu. | 00. Vận dụng 20 khi định nghĩa phân tích chi phối thiết kế pipeline. |

### AI tạo sinh và hệ thống thông minh

| Mã | Domain và phạm vi | Điều kiện vào |
| --- | --- | --- |
| 07 | **Transformer.** Attention, masking, biểu diễn vị trí, kiến trúc và mục tiêu huấn luyện. | 03. Dùng các ví dụ ngôn ngữ phù hợp từ 05. |
| 08 | **AI tạo sinh.** Mô hình biến ẩn, sinh tự hồi quy, diffusion và đánh giá đầu ra tạo sinh. | 03. Dùng 07 cho phần dựa trên Transformer. |
| 10 | **Xây dựng LLM từ đầu.** Chuẩn bị kho văn bản, tokenization, tiền huấn luyện, giải mã và thích nghi. | 07. Dùng 09 cho các bài alignment có áp dụng RL. |
| 11 | **Kỹ thuật LLM và RAG.** Tích hợp mô hình, đầu ra có cấu trúc, truy xuất, bám sát tài liệu và đánh giá ứng dụng. | 07 ở mức hiểu khái niệm. Dùng 05 cho nền tảng truy xuất theo từ vựng. |
| 12 | **AI đa phương thức.** Biểu diễn liên phương thức, căn chỉnh, hợp nhất và đánh giá trên nhiều loại đầu vào. | 07 và một phương thức phù hợp từ 04–06. |
| 13 | **Công cụ và giao thức.** Hợp đồng giao diện, tích hợp client và server, transport và khả năng tương tác. | 00 |
| 14 | **Kỹ thuật agent và harness.** Dùng công cụ, vòng lặp thực thi, trạng thái, ranh giới kiểm soát, trace và đánh giá. | 11, 13 |
| 15 | **Hệ thống tự chủ.** Thực thi qua nhiều phiên, lập lịch, giám sát, checkpoint và phục hồi. | 14 |
| 16 | **Hệ đa agent và swarm.** Ủy nhiệm, phối hợp, trạng thái dùng chung và đánh giá đánh đổi. | 14. Dùng 15 cho các worker tự chủ hoạt động dài hạn. |
| 22 | **Kỹ thuật ra quyết định.** Độ thỏa dụng, chi phí sai sót bất đối xứng, độ bất định, độ nhạy và chính sách rà soát của con người. | 01. Vận dụng 02 cho chính sách dựa trên mô hình. |

### Hệ thống AI và kỹ thuật triển khai

| Mã | Domain và phạm vi | Điều kiện vào |
| --- | --- | --- |
| 17 | **Hạ tầng và production.** Kiến trúc, container, thành phần nền tảng của hệ phân tán, năng lực phục vụ và phục hồi sự cố. | 00. Dùng mô hình từ nhánh đã chọn trong lab triển khai. |
| 18 | **Đạo đức, an toàn và alignment.** Sử dụng có trách nhiệm, quyền riêng tư, giám sát, quản trị và đánh giá an toàn. | Áp dụng nguyên tắc cơ bản từ đầu. Dùng 02 và họ mô hình đã chọn cho bài đánh giá thực hành. |
| 23 | **Tính toán AI và tối ưu suy luận.** Phần cứng, bộ nhớ, profiling, batching, độ chính xác số và benchmark suy luận. | 17 và mô hình chạy được từ 02 hoặc 03. |
| 24 | **ML Engineering, MLOps và LLMOps.** Phục vụ mô hình, phiên bản hóa, điều kiện phát hành, theo dõi và tự động hóa vòng đời. | 02, 17 và phần pipeline liên quan từ 21. Dùng 11 cho LLMOps. |
| 25 | **Đánh giá và quan sát hệ thống AI.** Tập đánh giá, phân tích theo nhóm dữ liệu, kiểm thử hồi quy, truy vết và xác định nguồn lỗi. | 02 cho đánh giá mô hình. Dùng 11, 14 hoặc 17 khi đánh giá các hệ thống tương ứng. |

### Nghiên cứu và tích hợp

| Mã | Domain và phạm vi | Điều kiện vào |
| --- | --- | --- |
| 19 | **Dự án tổng hợp.** Xác định phạm vi, xây dựng, đánh giá và vận hành hệ thống tích hợp. | Checkpoint của lộ trình đã chọn, phần đánh giá phù hợp từ 25 và rà soát cụ thể theo dự án từ 18. |
| 26 | **Phương pháp nghiên cứu và thực nghiệm.** Giả thuyết, đối chứng, thí nghiệm loại bỏ thành phần, tái lập và báo cáo độ bất định. | 01 cho phân tích thực nghiệm. Bổ sung kiến thức chuyên môn theo câu hỏi nghiên cứu. |

## Các nhánh song song sau phần cốt lõi

| Nhánh | Thứ tự đề xuất |
| --- | --- |
| Deep learning và các phương thức dữ liệu | Bắt đầu với `03`. Chọn thị giác `04`, NLP `05` hoặc âm thanh `06`. Dùng `07` cho kiến trúc attention, `08` cho phương pháp tạo sinh và `12` khi kết hợp nhiều phương thức. Phần NLP theo từ vựng trong `05` có thể bắt đầu sau `02`. |
| Ứng dụng LLM và agent | Học phần Transformer liên quan trong `07` trước `11`. Học `13` song song. Kết hợp `11` và `13` khi vào `14`, sau đó chọn thực thi tự chủ dài hạn ở `15` hoặc phối hợp ở `16`. Dùng `10` cho nhánh tự xây mô hình. |
| Dữ liệu và production | Học `21` và `17` song song sau khi thiết lập xong môi trường. Kết hợp hai phần khi đưa mô hình vào vận hành ở `24`. Dùng `23` khi năng lực tính toán là ràng buộc và `25` để đo chất lượng, độ tin cậy. |
| Ra quyết định và nghiên cứu | Dùng `22` cho quyết định dưới độ bất định, `09` cho chính sách tuần tự và `26` cho thiết kế thực nghiệm. Chọn một câu hỏi nhỏ trước khi định hình dự án tích hợp trong `19`. |

## Rà soát phạm vi và thứ tự

| Quyết định | Căn cứ |
| --- | --- |
| Giữ 20 domain nền và rà 7 phần mở rộng như các nhánh chuyên sâu. | Khung nền bao quát từ mô hình đến hệ thống. Các phần mở rộng giúp tra cứu và theo dõi riêng phân tích dữ liệu, pipeline, quyết định, tính toán, vận hành, đánh giá và nghiên cứu. |
| Đưa phần phân tích và đánh giá cần thiết vào các lab ML đầu tiên. | Chất lượng dữ liệu, rò rỉ dữ liệu, xác thực và độ bất định ảnh hưởng trực tiếp đến lần so sánh mô hình đầu tiên. Dashboard lớn, hệ thống truy vết và chương trình thực nghiệm đầy đủ có thể học sau. |
| Chọn một domain chịu trách nhiệm cho nội dung trùng, rồi liên kết các ví dụ ứng dụng. | `01` phụ trách suy luận thống kê, `02` phụ trách xác thực ML cổ điển, còn `25` đánh giá xuyên hệ thống. `17` phụ trách hạ tầng, `23` tập trung tối ưu tính toán có đo lường và `24` phụ trách vòng đời mô hình. `26` phụ trách thiết kế thực nghiệm. |
| Duy trì các nhánh ứng dụng, tự xây mô hình và phối hợp agent. | Có thể bắt đầu làm ứng dụng sau khi hiểu các khái niệm mô hình liên quan. Huấn luyện mô hình ngôn ngữ cần hiểu sâu hơn về kiến trúc, còn phối hợp agent dựa trên vòng lặp một agent đã hoạt động đáng tin cậy. |
| Chọn capstone theo năng lực và bằng chứng. | Đặt phạm vi dự án theo nhánh đã học và sản phẩm có thể kiểm chứng. Áp dụng kiểm tra an toàn và khả năng tái lập phù hợp trong suốt quá trình. |

Trước khi soạn từng domain, chốt các bài bắt buộc, độ sâu mục tiêu và checkpoint đầu ra. Đặt nội dung dùng chung trong domain phụ trách và dẫn liên kết từ các lộ trình cần dùng.
