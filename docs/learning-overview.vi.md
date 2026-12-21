---
kind: overview
id: learning-overview
title: Tổng quan học tập Cairn
lang: vi
status: draft
---

# Tổng quan học tập Cairn

[English](learning-overview.md)

Bản đồ này gồm **27 domain thuộc 5 nhóm kiến thức**. Các mã 00–19 là khung nền. Các mã 20–26 là phần mở rộng đang được rà soát.

**Bắt đầu đọc** từ [01 Toán học](#01-nền-tảng-toán-học) và [02 Machine Learning](#02-nền-tảng-machine-learning). Xem [Roadmap](../ROADMAP.vi.md) để biết thứ tự học, điều kiện tiên quyết và các nhánh song song. [Cấu trúc repo](repository-structure.md) mô tả nơi đặt bài, lab và bằng chứng.

Số bài trong bảng là ước tính cho từng cụm. Dùng cột **Ứng dụng và bài thực hành** để xem mỗi cụm giúp bạn làm được gì. Chốt số bài và độ sâu khi thiết kế lesson cụ thể.

## Phạm vi tổng quan

| Nhóm kiến thức | Mã domain | Số domain | Trọng tâm ban đầu |
| --- | --- | ---: | --- |
| [I. Nền tảng](#i-nền-tảng) | 00, 01, 20 | 3 | Toán và thống kê ở L2–L3. Dùng Python và phân tích dữ liệu trong các bài thực hành đầu tiên. |
| [II. Phát triển dữ liệu và mô hình](#ii-phát-triển-dữ-liệu-và-mô-hình) | 02–06, 09, 21 | 7 | ML cổ điển và đánh giá mô hình ở L3. Học thêm deep learning và chọn nhánh theo loại dữ liệu sau phần cốt lõi. |
| [III. AI tạo sinh và hệ thống thông minh](#iii-ai-tạo-sinh-và-hệ-thống-thông-minh) | 07, 08, 10–16, 22 | 10 | Khảo sát ở L1–L2. Chọn hướng đi sâu sau khi xem lại bằng chứng ở các mốc nền tảng. |
| [IV. Hệ thống AI và kỹ thuật triển khai](#iv-hệ-thống-ai-và-kỹ-thuật-triển-khai) | 17, 18, 23–25 | 5 | Thực hành đánh giá và tái lập kết quả từ sớm. Học vận hành và mở rộng hệ thống ở lộ trình phù hợp sau đó. |
| [V. Nghiên cứu và tích hợp](#v-nghiên-cứu-và-tích-hợp) | 19, 26 | 2 | Rèn tư duy thực nghiệm từ đầu. Thực hiện nghiên cứu dài hơi và dự án tổng hợp sau khi đáp ứng các điều kiện tiên quyết. |

## I. Nền tảng

### 00 Thiết lập môi trường và công cụ

`domains/00-setup-and-tooling/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Môi trường làm việc có thể tái lập | 2 | Shell và tệp, Git, quy trình dùng trình soạn thảo, môi trường Python, khóa phiên bản thư viện | Tái lập một bài tập nhỏ từ bản checkout mới bằng lệnh có tài liệu và đối chiếu kết quả mong đợi. |
| Python cho tính toán khoa học | 3 | Hàm và kiểu dữ liệu, phép lặp, mảng NumPy và broadcasting, đọc ghi dữ liệu bảng | Đọc một tệp CSV có dữ liệu bẩn, kiểm tra các cột và so sánh vòng lặp với phép tính vector hóa. |
| Triển khai đáng tin cậy | 2 | Module, kiểm thử, assertion, gỡ lỗi, profiling, độ phức tạp thời gian và bộ nhớ | Chuyển một script thăm dò thành module có kiểm thử và đo một thao tác chậm. |

### 01 Nền tảng toán học

`domains/01-math-foundations/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Đại số tuyến tính | 5 | Vector và ma trận, chuẩn và tích trong, phép chiếu, hệ phương trình tuyến tính, vector riêng, SVD | Triển khai phép chiếu trực giao và khớp mô hình bình phương tối thiểu. Kiểm tra phần dư và khảo sát các đặc trưng gần phụ thuộc tuyến tính. |
| Giải tích và vi phân tự động | 4 | Đạo hàm, đạo hàm riêng, gradient, quy tắc dây chuyền, Jacobian, sai phân hữu hạn | Tự suy dẫn gradient của hàm mất mát bình phương rồi kiểm tra bằng phép tính số tại nhiều điểm. |
| Xác suất | 4 | Xác suất có điều kiện và định lý Bayes, biến ngẫu nhiên, các phân phối thường gặp, kỳ vọng, phương sai, hiệp phương sai | Mô phỏng lấy mẫu lặp và so sánh các ước lượng thực nghiệm với kết quả tính từ phân phối giả định. |
| Thống kê và suy luận | 5 | Biến thiên do lấy mẫu, ước lượng, hàm hợp lý, MLE và MAP, khoảng tin cậy, kiểm định giả thuyết, bootstrap | Ước lượng một hiệu ứng từ dữ liệu mô phỏng. Kiểm tra độ bao phủ của khoảng tin cậy qua nhiều lần lặp và giải thích các giả định. |
| Tối ưu hóa và phương pháp số | 4 | Tính lồi, gradient descent, tốc độ học, điều kiện số, sai số dấu phẩy động và ổn định số | Tối ưu cùng một hàm mục tiêu với các thang đo đầu vào khác nhau và giải thích sự thay đổi khi hội tụ. |
| Lý thuyết thông tin | 2 | Entropy, cross-entropy, độ phân kỳ KL | So sánh các phân phối xác suất dự đoán có cùng độ chính xác và giải thích vì sao giá trị loss khác nhau. |

### 20 Khoa học dữ liệu, phân tích và BI

Mở rộng đề xuất. `domains/20-data-science-analytics-and-bi/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Câu hỏi, chỉ số và chất lượng dữ liệu | 2 | Bối cảnh ra quyết định, đơn vị phân tích, định nghĩa KPI, dữ liệu thiếu, trùng lặp và sai lệch lấy mẫu | Viết định nghĩa một chỉ số và kiểm tra bộ dữ liệu trước khi rút ra kết luận. |
| SQL và phân tích khám phá | 3 | Join, tổng hợp, hàm cửa sổ, phân phối, phân nhóm và kiểm tra rò rỉ dữ liệu | Tạo bảng cohort và tỷ lệ duy trì có thể tái lập, rồi đối chiếu với số lượng sự kiện gốc. |
| BI và trình bày kết quả | 2 | Mô hình dữ liệu chiều, thiết kế dashboard, độ bất định, trình bày bằng dữ liệu | Công bố một dashboard gọn và bản ghi nêu phát hiện, độ bất định và hành động đề xuất. |
| Suy luận nhân quả trong phân tích | 2 | Yếu tố gây nhiễu, hiệu ứng chọn mẫu, thiết kế thí nghiệm, liên hệ và can thiệp | So sánh chênh lệch quan sát giữa các nhóm với kết quả thí nghiệm ngẫu nhiên hoặc mô phỏng cho cùng câu hỏi. |

## II. Phát triển dữ liệu và mô hình

### 02 Nền tảng machine learning

`domains/02-ml-fundamentals/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Định hình bài toán và mô hình cơ sở | 2 | Biến mục tiêu, chia tập dữ liệu, rò rỉ dữ liệu, baseline đơn giản, pipeline tiền xử lý | Xác định bài toán dự đoán và dựng baseline với cách chia tập theo thời gian hoặc theo nhóm. |
| Hồi quy và phân loại | 4 | Hồi quy tuyến tính và logistic, hàm mất mát, điều chuẩn, ngưỡng quyết định, láng giềng gần nhất và biên phân loại | Triển khai hồi quy tuyến tính và logistic, so sánh với thư viện rồi ghi lại lỗi trên dữ liệu mới. |
| Cây và mô hình tổ hợp | 3 | Cây quyết định, bagging, random forest, gradient boosting, giới hạn của độ quan trọng đặc trưng | So sánh baseline tuyến tính và mô hình tổ hợp cây trên cùng bài toán dữ liệu bảng, rồi xem xét các ca dự đoán sai. |
| Học không giám sát | 3 | PCA, phân cụm, phát hiện bất thường, độ ổn định và diễn giải cụm | So sánh kết quả phân cụm ở các thang đo đặc trưng khác nhau và báo cáo kết luận nào ổn định. |
| Xác thực và chọn mô hình | 4 | Kiểm định chéo, tinh chỉnh, mất cân bằng lớp, chỉ số, hiệu chuẩn, bias–variance, xác thực chuỗi thời gian | So sánh các mô hình có kèm độ bất định và lỗi theo nhóm con, rồi giải thích ngưỡng đã chọn dựa trên chi phí sai sót. |

### 03 Deep learning cốt lõi

`domains/03-deep-learning-core/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Mạng nơ-ron từ nguyên lý cơ bản | 3 | Nơ-ron, lớp, hàm kích hoạt, lan truyền xuôi, hàm mất mát và lan truyền ngược | Triển khai một mạng nhỏ và kiểm tra một số gradient bằng sai phân hữu hạn. |
| Huấn luyện và chẩn đoán | 4 | Chia batch, optimizer, khởi tạo, chuẩn hóa, điều chuẩn, đường cong học và gỡ lỗi | Huấn luyện mô hình nhỏ, chủ động tạo một lỗi huấn luyện và chẩn đoán từ log. |
| Biểu diễn và chuyển giao | 3 | Embedding, autoencoder, mục tiêu học tương phản, transfer learning và probing | So sánh biểu diễn đóng băng với mô hình nhỏ huấn luyện từ đầu trên cùng cách chia tập đánh giá. |

### 04 Thị giác máy tính

`domains/04-computer-vision/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Ảnh và phân loại | 3 | Biểu diễn ảnh, phép tích chập, tăng cường dữ liệu, CNN và transfer learning | Huấn luyện mô hình phân loại và phân tích lỗi theo chất lượng ảnh, lớp và chế độ tăng cường dữ liệu. |
| Phát hiện và phân vùng | 3 | Hộp giới hạn, mặt nạ, IoU, mAP, chỉ số theo pixel và chất lượng gán nhãn | Đánh giá mô hình phát hiện hoặc phân vùng trên tập dữ liệu nhỏ và ghi nhận các kiểu lỗi lặp lại. |
| Video và ràng buộc triển khai | 2 | Khung hình và tín hiệu thời gian, độ phân giải, thông lượng và suy luận trên thiết bị biên | So sánh độ chính xác và độ trễ suy luận ở nhiều độ phân giải đầu vào. |

### 05 Xử lý ngôn ngữ tự nhiên từ cơ bản đến nâng cao

`domains/05-nlp-foundations-to-advanced/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Chuẩn bị văn bản và baseline từ vựng | 3 | Chuẩn hóa, phân đoạn, tokenization, n-gram, TF-IDF và truy xuất theo từ vựng | Tạo tập văn bản có thể tìm kiếm và phân tích lỗi do từ vựng hoặc cách phân đoạn. |
| Biểu diễn văn bản và mô hình chuỗi | 3 | Word embedding, gán nhãn chuỗi, mạng nơ-ron hồi tiếp và encoder–decoder | So sánh baseline từ vựng và mô hình dùng embedding cho bài toán phân loại hoặc gán nhãn. |
| Đánh giá NLP | 2 | Chỉ số theo tác vụ, chia tập, tính nhất quán khi gán nhãn và phân tích lỗi đa ngôn ngữ | Đánh giá trên tập văn bản giữ lại và phân nhóm lỗi theo ngôn ngữ, độ dài hoặc ý định. |

### 06 Tiếng nói và âm thanh

`domains/06-speech-and-audio/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Tín hiệu và đặc trưng âm thanh | 3 | Lấy mẫu, aliasing, biến đổi Fourier, phổ thời gian–tần số và đặc trưng mel | Trực quan hóa cùng một tín hiệu ở nhiều tần số lấy mẫu và kích thước cửa sổ. |
| Nhận dạng và tổng hợp tiếng nói | 3 | Bộ mã hóa âm thanh, căn chỉnh, chuyển giọng nói thành văn bản, WER, tổng hợp cơ bản và đánh giá | Đo chất lượng phiên âm qua các mức nhiễu và báo cáo thay đổi về loại lỗi. |
| Hệ thống âm thanh theo luồng | 2 | Phát hiện hoạt động giọng nói, cắt đoạn, độ trễ và ranh giới lượt lời | Tạo bản demo phiên âm theo luồng trên máy local rồi đo độ trễ phản hồi và lỗi ở ranh giới đoạn. |

### 09 Học tăng cường

`domains/09-reinforcement-learning/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Nền tảng quyết định tuần tự | 3 | Bandit, quá trình quyết định Markov, phần thưởng, tổng phần thưởng và phương trình Bellman | Giải một gridworld nhỏ bằng lập kế hoạch và giải thích tác động của phần thưởng hay hệ số chiết khấu. |
| Học chính sách và hàm giá trị | 4 | Monte Carlo, temporal difference, Q-learning, policy gradient và actor–critic | So sánh hai cách học qua nhiều seed trong một môi trường mô phỏng nhỏ. |
| Đánh giá và độ ổn định | 2 | Khám phá, phương sai, thiết kế phần thưởng, vấn đề của off-policy và khả năng tái lập | Kiểm tra chính sách khi môi trường thay đổi và ghi lại chênh lệch giữa phần thưởng và hành vi mong muốn. |

### 21 Kỹ thuật dữ liệu

Mở rộng đề xuất. `domains/21-data-engineering/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Nạp và lưu trữ dữ liệu | 3 | Nạp theo lô và theo sự kiện, schema, phân vùng, định dạng cột, kho và hồ dữ liệu | Nạp dữ liệu sự kiện vào bảng phân vùng rồi kiểm tra schema và khả năng chạy lại. |
| Biến đổi và điều phối | 3 | Biến đổi bằng SQL, hợp đồng dữ liệu, điều phối, backfill, log và truy vết nguồn gốc dữ liệu | Tạo một tác vụ biến đổi có lịch và chứng minh kết quả nhất quán sau khi chạy lại. |
| Xử lý luồng và chất lượng dữ liệu | 3 | Thời gian sự kiện, cửa sổ, sự kiện đến muộn, loại trùng, kiểm tra chất lượng và phục hồi | Đưa sự kiện trùng và đến muộn vào luồng rồi đối chiếu kết quả lưu với kết quả xử lý theo lô. |

## III. AI tạo sinh và hệ thống thông minh

### 07 Transformer chuyên sâu

`domains/07-transformers-deep-dive/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Attention từ đầu | 3 | Query, key, value, masking, scaled dot-product attention và multi-head attention | Đối chiếu một phần triển khai attention nhỏ với framework và kiểm thử các vị trí bị che. |
| Kiến trúc Transformer | 3 | Biểu diễn vị trí, khối kết nối tắt, chuẩn hóa, biến thể encoder và decoder | Lắp một khối Transformer nhỏ rồi theo dõi kích thước tensor, tham số và mặt nạ. |
| Mục tiêu của mô hình nền tảng | 2 | Mục tiêu tiền huấn luyện, chuyển giao, đánh đổi khi mở rộng và các họ mô hình | So sánh biểu diễn từ các encoder tiền huấn luyện nhỏ trên một tác vụ có phạm vi hẹp. |

### 08 AI tạo sinh

`domains/08-generative-ai/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Mục tiêu học tạo sinh | 3 | Hàm hợp lý, biến ẩn, variational autoencoder, huấn luyện đối kháng và sinh tự hồi quy | Khớp mô hình tạo sinh nhỏ với dữ liệu tổng hợp và kiểm tra độ bao phủ của phân phối mục tiêu. |
| Diffusion và điều kiện hóa | 3 | Quá trình thêm nhiễu, khử nhiễu, bộ lập lịch, điều kiện hóa và đánh đổi khi lấy mẫu | Huấn luyện mô hình khử nhiễu đơn giản rồi so sánh chất lượng mẫu và thời gian chạy giữa các lịch. |
| Đánh giá đầu ra tạo sinh | 2 | Độ trung thực, độ đa dạng, kiểu lỗi, tiêu chí của người đánh giá và giới hạn của chỉ số tự động | Đánh giá một tập đầu ra nhỏ bằng bảng tiêu chí rồi so sánh kết quả giữa các cấu hình lấy mẫu. |

### 10 Xây dựng LLM từ đầu

`domains/10-llms-from-scratch/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Tokenization và chuẩn bị dữ liệu | 3 | Token hóa dưới mức từ, làm sạch kho văn bản, loại trùng, ghép chuỗi và lẫn dữ liệu giữa tập huấn luyện với tập kiểm thử | Huấn luyện tokenizer đơn giản và so sánh số token cần biểu diễn các loại văn bản khác nhau. |
| Tiền huấn luyện và giải mã | 4 | Mô hình ngôn ngữ nhân quả, vòng lặp huấn luyện, perplexity, giải mã và lấy mẫu | Huấn luyện mô hình ngôn ngữ nhỏ rồi so sánh loss trên tập xác thực và hành vi giải mã qua các cấu hình. |
| Thích nghi và alignment | 3 | Instruction tuning, tinh chỉnh tiết kiệm tham số, dữ liệu sở thích và mục tiêu alignment | Đánh giá mô hình nhỏ trước và sau khi thích nghi với cùng tập prompt, kèm ví dụ về hành vi bị suy giảm. |

### 11 Kỹ thuật LLM và RAG

`domains/11-llm-engineering/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Tích hợp mô hình | 3 | Thiết kế prompt, đầu ra có cấu trúc, tích hợp API, ngân sách token và xử lý lỗi | Tạo quy trình trích xuất có đầu ra định kiểu và bước xác thực. |
| Truy xuất và bám sát tài liệu | 4 | Chia đoạn, embedding, tìm kiếm từ vựng và lai, xếp hạng lại, chọn ngữ cảnh và trích dẫn | Xây hệ thống hỏi đáp tài liệu và so sánh các cách truy xuất trên tập câu hỏi đã gán nhãn. |
| Đánh giá và vận hành đầu cuối | 3 | Lỗi truy xuất và lỗi sinh nội dung, mức độ bám tài liệu, độ trễ, chi phí và phương án dự phòng | Tạo tập kiểm thử hồi quy rồi báo cáo chất lượng, chi phí và độ trễ sau một thay đổi ở bước truy xuất. |

### 12 AI đa phương thức

`domains/12-multimodal-ai/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Biểu diễn liên phương thức | 3 | Bộ mã hóa theo phương thức, embedding, căn chỉnh bằng học tương phản và dữ liệu theo cặp | Xây bài toán truy xuất ảnh–văn bản trên tập nhỏ rồi kiểm tra thiên lệch theo phương thức. |
| Hợp nhất và mô hình đa phương thức | 3 | Hợp nhất sớm và muộn, cross-attention, đầu vào ảnh–văn bản và định tuyến theo phương thức | So sánh hai cách trả lời câu hỏi về ảnh có kèm ngữ cảnh văn bản. |
| Đánh giá đa phương thức | 2 | Bám sát dữ liệu đầu vào, thiếu phương thức, lỗi OCR và âm thanh, đánh giá theo nhóm | Tạo tập kiểm thử nhỏ có đầu vào thiếu hoặc mâu thuẫn và báo cáo các nhóm lỗi. |

### 13 Công cụ và giao thức

`domains/13-tools-and-protocols/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Giao diện công cụ | 2 | Schema công cụ, tham số có cấu trúc, xác thực, lỗi và kết quả | Xây giao diện định kiểu cho tiện ích local nhỏ và kiểm tra đầu vào không hợp lệ. |
| Model Context Protocol và tích hợp | 3 | Client, server, công cụ, tài nguyên, transport, khai báo khả năng và vòng đời | Kết nối client trong môi trường thử nghiệm với server local và kiểm tra khả năng tìm công cụ và xác thực đầu vào. |
| Tương thích và ranh giới | 2 | Khả năng tương thích, timeout, phân quyền và thay đổi phiên bản | Kiểm tra một tích hợp mô phỏng khi schema thay đổi và ghi lại hành vi tương thích hoặc lỗi. |

### 14 Kỹ thuật agent và harness

`domains/14-agent-engineering/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Thực thi agent | 3 | Vòng lặp agent, schema công cụ, chuyển trạng thái, lập kế hoạch và ranh giới quy trình | Xây quy trình dùng công cụ với phạm vi giới hạn, tập tác vụ cố định và điều kiện kết thúc rõ ràng. |
| Harness và độ tin cậy | 4 | Quản lý ngữ cảnh, phân quyền, phê duyệt của con người, lưu trace, thử lại, timeout và ngân sách | Kiểm thử lỗi công cụ và phiên chạy bị gián đoạn, rồi đối chiếu trace và trạng thái cuối. |
| Đánh giá agent | 2 | Tỷ lệ hoàn thành tác vụ, chấm điểm chuỗi hành động, tập kiểm thử hồi quy và chi phí mỗi tác vụ hoàn thành | Đánh giá cùng tập tác vụ trong hai cấu hình có và không có một công cụ, rồi giải thích chênh lệch về tỷ lệ thành công và chi phí. |

### 15 Hệ thống tự chủ

`domains/15-autonomous-systems/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Trạng thái, lập kế hoạch và thực thi | 3 | Lưu trạng thái, vòng lặp lập kế hoạch, vận hành theo sự kiện và điều kiện dừng | Xây bộ lập lịch nhỏ có các trạng thái rõ ràng và giới hạn thời gian chạy. |
| Giám sát và phục hồi | 3 | Ngân sách, checkpoint, thử lại, xử lý gián đoạn và giám sát của con người | Mô phỏng tác vụ bị ngắt và kiểm tra kết quả, giới hạn ngân sách sau khi chạy tiếp. |
| Đánh giá theo thời gian | 2 | Tỷ lệ hoàn thành tác vụ dài, hiệu ứng lặp, thời gian phục hồi và khả năng kiểm toán | So sánh phiên chạy liên tục và phiên bị gián đoạn trên cùng tập tác vụ. |

### 16 Hệ đa agent và swarm

`domains/16-multi-agent-and-swarms/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Phối hợp và giao tiếp | 3 | Vai trò, ủy nhiệm, trạng thái chung, giao thức thông điệp và điều phối | So sánh một worker với nhiều worker phối hợp trong bài mô phỏng lập lịch có phạm vi giới hạn. |
| Kiểu cộng tác | 3 | Phân cấp giám sát, phối hợp ngang hàng, swarm và xử lý xung đột | So sánh cách điều phối tập trung và phi tập trung trên cùng khối lượng công việc. |
| Đánh giá đánh đổi | 2 | Chi phí phối hợp, trùng lặp công việc, độ tin cậy và giám sát của con người | Báo cáo trường hợp ủy nhiệm cải thiện kết quả và trường hợp chi phí phối hợp chiếm ưu thế. |

### 22 Kỹ thuật ra quyết định

Mở rộng đề xuất. `domains/22-decision-engineering/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Lý thuyết quyết định | 3 | Độ thỏa dụng, giá trị kỳ vọng, tổn thất, ngưỡng quyết định và thái độ với rủi ro | Chọn hành động khi chi phí dương tính giả và âm tính giả khác nhau. |
| Quyết định dưới độ bất định | 3 | Quyết định Bayes, phân tích độ nhạy, giá trị thông tin và kịch bản | Xây mô hình quyết định và xác định đầu vào bất định nào có thể làm thay đổi khuyến nghị. |
| Hệ thống quyết định và phản hồi | 2 | Ràng buộc, người rà soát, bằng chứng nhân quả, nhật ký quyết định và đánh giá kết quả | Thiết kế chính sách rà soát và theo dõi kết quả khi khối lượng công việc thay đổi. |

## IV. Hệ thống AI và kỹ thuật triển khai

### 17 Hạ tầng và triển khai production

`domains/17-infrastructure-and-production/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Nền tảng hệ phân tán | 3 | Tiến trình và mạng, hàng đợi, lỗi cục bộ, thử lại, tính lũy đẳng và nhất quán | Tạo tác vụ nhỏ dùng hàng đợi rồi đối chiếu kết quả sau khi worker khởi động lại. |
| Hạ tầng và điều phối | 3 | Container, lập lịch tài nguyên, lưu trữ, hạ tầng dưới dạng mã và cấu hình | Chạy dịch vụ mô hình có giới hạn tài nguyên và ghi lại quá trình phục hồi khi mất một thành phần phụ thuộc. |
| Huấn luyện phân tán | 3 | Song song dữ liệu và mô hình, collective operations, đồng bộ, checkpoint và mức sử dụng tài nguyên | Mô phỏng hoặc chạy bài huấn luyện nhiều worker ở quy mô nhỏ rồi so sánh tốc độ và chi phí phục hồi. |
| Yêu cầu và ranh giới | 3 | Kết quả sản phẩm, yêu cầu phi chức năng, giao diện, mục tiêu dịch vụ và phạm vi sự cố | Viết thiết kế cho tính năng dùng mô hình với ngân sách rõ ràng về độ trễ, chi phí và độ tin cậy. |
| Kiến trúc và đánh đổi | 3 | Luồng dữ liệu, cấu trúc phục vụ, cache, tính nhất quán, khả năng mở rộng và lựa chọn tự xây hay mua | So sánh hai thiết kế trên cùng giả định tải và ghi lại căn cứ của quyết định. |
| Khả năng vận hành và phát triển | 2 | Quan sát hệ thống, chuyển đổi an toàn, phương án khi dịch vụ suy giảm, ứng phó sự cố và rà soát năng lực phục vụ | Diễn tập một kịch bản sự cố và chỉnh thiết kế dựa trên bằng chứng từ bản thử nghiệm nhỏ. |

### 18 Đạo đức, an toàn và alignment

`domains/18-ethics-safety-alignment/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Đạo đức và alignment | 3 | Công bằng, hành vi mong muốn của mô hình, đánh giá alignment và giới hạn của bằng chứng | So sánh hành vi mô hình theo các nhóm đánh giá đã ghi nhận và nêu giới hạn của phép đánh giá. |
| Rủi ro và quyền riêng tư | 3 | Lộ dữ liệu, phân quyền, đầu vào nhạy cảm, rủi ro lạm dụng mô hình, tối thiểu hóa dữ liệu và rà soát | Liệt kê dữ liệu mà ứng dụng mẫu tiếp xúc rồi đề xuất biện pháp kiểm soát truy cập và lưu giữ. |
| Kiểm soát an toàn và độ tin cậy | 3 | Chuyển cho người xử lý, phương án dự phòng an toàn, xác thực đầu ra, kiểm thử hành vi an toàn và xử lý sự cố | Đánh giá hệ thống đơn giản trên tập kiểm thử an toàn lành tính và ghi lại cách chuyển xử lý cùng hành vi khi lỗi. |
| Quản trị và tài liệu | 2 | Dataset card, model card, trách nhiệm sở hữu, khả năng kiểm toán, thông lệ rà soát và quyết định vòng đời | Viết model card và bản rà soát triển khai ghi rõ người chịu trách nhiệm, giới hạn và nhiệm vụ theo dõi. |

### 23 Tính toán AI và tối ưu suy luận

Mở rộng đề xuất. `domains/23-ai-compute-and-inference-optimization/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Tính toán và bộ nhớ | 3 | Thực thi trên CPU và GPU, phân cấp bộ nhớ, bố trí tensor, băng thông và profiling | Đo một mô hình nhỏ và giải thích thao tác bị giới hạn bởi năng lực tính toán hay bộ nhớ. |
| Suy luận hiệu quả | 4 | Batching, độ chính xác hỗn hợp, lượng tử hóa, cache, chi phí khởi chạy kernel và đánh đổi bộ nhớ | Đo mô hình ở nhiều kích thước batch và độ chính xác số, ghi cả chất lượng, bộ nhớ và độ trễ. |
| Kỹ thuật hiệu năng | 2 | Thông lượng, độ trễ ở phần đuôi phân phối, warmup, benchmark tái lập được và ước lượng năng lực phục vụ | Viết báo cáo hiệu năng có số đo riêng cho giai đoạn warmup và trạng thái ổn định. |

### 24 Kỹ thuật ML, MLOps và LLMOps

Mở rộng đề xuất. `domains/24-ml-engineering-and-ops/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Đóng gói mô hình | 3 | Artifact mô hình, hợp đồng tiền xử lý, phiên bản hóa, xác thực và bản dựng có thể tái lập | Đóng gói mô hình dữ liệu bảng và kiểm tra tiền xử lý nhất quán giữa huấn luyện và phục vụ. |
| Các kiểu phục vụ mô hình | 3 | Suy luận theo lô và trực tuyến, hợp đồng API, xử lý đồng thời, định tuyến và kiểm tra tình trạng | Chạy cùng một mô hình theo lô và sau một API rồi so sánh yêu cầu vận hành. |
| Phát hành và độ tin cậy | 2 | Shadow traffic, canary, rollback, timeout và mục tiêu dịch vụ | Phát hành theo từng bước trong môi trường thử nghiệm local và quay lại phiên bản trước khi mô hình suy giảm theo tiêu chí đã nêu. |
| Vòng đời có thể tái lập | 3 | Phiên bản hóa tập dữ liệu và mô hình, metadata, theo dõi thí nghiệm, truy vết nguồn gốc và registry | Tái lập một kết quả từ phiên bản mã, phiên bản dữ liệu và cấu hình đã ghi lại. |
| Phân phối và đưa phiên bản lên môi trường | 3 | CI/CD, kiểm tra trước khi chuyển môi trường, tính đồng nhất giữa môi trường, phát hành theo bước và rollback | Tạo pipeline chặn mô hình nếu kết quả đánh giá xuống dưới ngưỡng xác định. |
| Vận hành liên tục | 3 | Drift, điều kiện kích hoạt huấn luyện lại, theo dõi chi phí và chất lượng, phiên bản prompt và ứng phó sự cố | Mô phỏng thay đổi dữ liệu đầu vào hoặc prompt và theo dõi từ cảnh báo, rà soát đến quyết định triển khai. |

### 25 Đánh giá và khả năng quan sát hệ thống AI

Mở rộng đề xuất. `domains/25-ai-evaluation-and-observability/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Thiết kế đánh giá | 3 | Baseline, chỉ số, tập kiểm thử, lát cắt dữ liệu, độ tin cậy của bộ chấm và độ bất định | Tạo tập đánh giá rồi so sánh chỉ số tổng hợp với kết quả ở các nhóm dữ liệu quan trọng. |
| Truy vết và chẩn đoán | 3 | Log có cấu trúc, metrics, trace, phân bổ lỗi cho thành phần và theo dõi chi phí | Truy nguyên một nhóm lỗi về thành phần truy xuất, mô hình hoặc phục vụ. |
| Hồi quy và phản hồi | 2 | Ngưỡng, vòng phản hồi, tín hiệu trực tuyến, drift trong đánh giá và phân loại sự cố | Chuyển lỗi quan sát được thành kiểm thử hồi quy có thể tái lập với tiêu chí đạt rõ ràng. |

## V. Nghiên cứu và tích hợp

### 19 Dự án tổng hợp

`domains/19-capstone-projects/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Chọn và thiết kế dự án | 2 | Vấn đề của người dùng, phạm vi, cột mốc, điều kiện tiên quyết, kế hoạch đánh giá và tiêu chí nghiệm thu | Chọn dự án khả thi và nêu những gì bản demo cần chứng minh để đạt. |
| Xây dựng, đánh giá và vận hành | 4 | Pipeline dữ liệu, mô hình baseline, đánh giá, triển khai, quan sát hệ thống và cải tiến | Xây một hệ thống hoàn chỉnh có demo chạy lại được, chỉ số có ý nghĩa và tài liệu về hành vi khi lỗi. |
| Rà soát và chuyển giao | 2 | Rà soát thiết kế, khả năng tái lập, giới hạn, tài liệu phát hành và thí nghiệm tiếp theo | Bàn giao bản mô tả dự án, bài thực hành chạy được, kết quả đánh giá và tổng kết sau dự án. |

### 26 Phương pháp nghiên cứu và thực nghiệm

Mở rộng đề xuất. `domains/26-research-methodology-and-experimentation/`

| Cụm bài | Số bài dự kiến | Nội dung | Ứng dụng và bài thực hành |
| --- | ---: | --- | --- |
| Câu hỏi và thiết kế thực nghiệm | 3 | Câu hỏi nghiên cứu, giả thuyết, đại lượng cần ước lượng, đối chứng, chỉ số, yếu tố gây nhiễu và tính hợp lệ | Viết đề cương ngắn với khẳng định có thể bác bỏ, baseline và điều kiện dừng. |
| Bằng chứng và khả năng tái lập | 3 | Lặp lại nghiên cứu, thiết kế benchmark, thí nghiệm loại bỏ thành phần, seed, độ bất định và phân tích lỗi | Tái lập một kết quả có phạm vi hẹp và tách ảnh hưởng của một thành phần bằng thí nghiệm có đối chứng. |
| Báo cáo khoa học | 2 | Đọc bài nghiên cứu, phản biện phương pháp, khẳng định và giới hạn, kết quả âm tính | Viết báo cáo ngắn trình bày rõ kết quả, độ bất định, diễn giải và các câu hỏi còn lại. |

## Rà soát trước khi soạn bài

- Dùng [Learning Path đầu tiên](../learning-paths/01-core-foundations-and-ml.vi.md) để chọn phần cần học sớm và xác định bằng chứng ở checkpoint hồi quy.
- Theo [quyết định về phạm vi và thứ tự trong Roadmap](../ROADMAP.vi.md#rà-soát-phạm-vi-và-thứ-tự) khi hai domain cùng dùng một khái niệm. Đặt bài giải thích chính ở domain phụ trách rồi liên kết từ các bài ứng dụng.
- Rà điều kiện tiên quyết và độ sâu qua lab đầu tiên trước khi mở thêm bài. Lấy [quy ước metadata](conventions.md) làm điểm tra cứu cho mã bài và bằng chứng.
