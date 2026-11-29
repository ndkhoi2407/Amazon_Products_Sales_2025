# NHẬT KÝ SỬ DỤNG CÔNG CỤ AI

**Dự án:** Phân tích dữ liệu sản phẩm Amazon  
**Nhóm:** 19  
**Công cụ:** ChatGPT  
**Mục đích:** Tham khảo kiến thức, tìm hiểu phương pháp và hỗ trợ giải quyết vấn đề kỹ thuật.

Trong quá trình thực hiện đồ án, nhóm có sử dụng ChatGPT để giải đáp những vấn đề chưa rõ về xử lý dữ liệu, thống kê, trực quan hóa và Machine Learning. Khi gặp một phương pháp mới, nhóm tham khảo phần giải thích của ChatGPT, sau đó tìm hiểu thêm tài liệu chuyên môn và kiểm tra lại bằng dữ liệu của đồ án.

## 1. Quá trình sử dụng AI

| Thời gian | Nội dung tìm hiểu | Hỗ trợ từ ChatGPT | Cách kiểm tra |
|---|---|---|---|
| 26/10/2026 | Tổ chức dự án và tìm hiểu cách xử lý dữ liệu sản phẩm Amazon. | Giải thích cách kiểm tra giá trị thiếu, bản ghi trùng và tổ chức mã nguồn Python. | Đọc tài liệu về xử lý dữ liệu, kiểm tra dữ liệu gốc và chạy thử chương trình. |
| 26–27/10/2026 | Tìm hiểu cách phân tích các câu hỏi Q1–Q6. | Giải thích các phương pháp thống kê, cách chia nhóm dữ liệu và gợi ý loại biểu đồ phù hợp. | Đối chiếu với tài liệu chuyên môn, bảng thống kê và kết quả thực tế. |
| 11/11/2026 | Kiểm tra kết quả phân tích và yêu cầu của đồ án. | Giải thích cách đánh giá kết quả, giới hạn của mô hình và những vấn đề cần xem xét khi đưa ra kết luận. | Kiểm tra lại notebook, biểu đồ và các số liệu đã tính. |
| 11–12/11/2026 | Hoàn thiện môi trường chạy và website báo cáo. | Hướng dẫn cách sử dụng MyST Book Theme, xử lý lỗi Python, kiểm thử và mã hóa tiếng Việt. | Chạy lại bộ kiểm thử và xem trực tiếp website MyST. |

## 2. Những kiến thức nhóm tìm hiểu thêm

### 2.1. Xử lý dữ liệu thiếu và bản ghi trùng

Ở Q1, vấn đề cần tìm hiểu là dữ liệu giá bị thiếu có thể ảnh hưởng như thế nào đến kết quả thống kê. Nhóm tham khảo cách xác định tỷ lệ thiếu và so sánh giữa các danh mục sản phẩm.

Một tài liệu có thể sử dụng để kiểm tra thêm là bài *The Analysis of Social Science Data with Missing Values* của Little và Rubin (1989). Bài báo trình bày những vấn đề thường gặp khi phân tích dữ liệu có giá trị thiếu và giới hạn của một số phương pháp xử lý.

Đối với Q5, nhóm tìm hiểu sự khác biệt giữa việc tính thống kê theo từng dòng và theo từng sản phẩm. Vấn đề quan trọng là xác định đúng đơn vị quan sát trước khi tính toán.

### 2.2. Trực quan hóa và đọc kết quả thống kê

Nhóm tham khảo cách lựa chọn biểu đồ để người đọc dễ so sánh các nhóm dữ liệu. Các nội dung tìm hiểu gồm biểu đồ cột, histogram, biểu đồ phân phối và cách thể hiện sự khác biệt giữa các nhóm.

Bài báo *Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods* của Cleveland và McGill (1984) là một nguồn có thể tham khảo về cách con người đọc và so sánh thông tin trên biểu đồ.

Khi kiểm tra biểu đồ, nhóm cần chú ý tiêu đề, trục, đơn vị và tính thống nhất với bảng số liệu.

### 2.3. Thời gian giao hàng và nhãn môi trường

Với Q3, nhóm tìm hiểu lý do cần so sánh các nhóm giá trong cùng danh mục và ngày thu thập, thay vì so sánh trực tiếp toàn bộ sản phẩm. Nhóm cũng tham khảo cách kiểm tra độ nhạy khi thay đổi ngưỡng thời gian giao dự kiến.

Với Q4, nhóm cần phân biệt nhãn sản phẩm nói chung với nhãn có nội dung liên quan đến môi trường.

Tài liệu *Green Guides* của Federal Trade Commission (FTC) là nguồn có thể đối chiếu để hiểu tại sao một tuyên bố hoặc biểu tượng liên quan đến môi trường chưa đủ để khẳng định sản phẩm thực sự thân thiện với môi trường.

### 2.4. Đánh giá mô hình Machine Learning

Ở Q6, nhóm tham khảo cách đánh giá mô hình khi số lượng sản phẩm có coupon chiếm tỷ lệ nhỏ.

Các nội dung cần tìm hiểu gồm chia tập huấn luyện và kiểm tra, tránh rò rỉ dữ liệu, lựa chọn baseline và cách đọc chỉ số Average Precision.

Tài liệu chính thức của scikit-learn về `average_precision_score` giải thích cách AP được tính dựa trên Precision–Recall. Đây là nguồn phù hợp để đối chiếu khi đánh giá mô hình Q6.

## 3. Cách nhóm sử dụng và kiểm tra thông tin

Thông tin từ ChatGPT được sử dụng để tham khảo cách tiếp cận bài toán và giải thích những phương pháp chưa rõ.
Các bước đối chiếu gồm:

1. Kiểm tra phương pháp với tài liệu học tập hoặc tài liệu kỹ thuật có liên quan.
2. Chạy chương trình trên bộ dữ liệu gốc.
3. Kiểm tra số lượng bản ghi sau từng bước xử lý.
4. So sánh kết quả thống kê với bảng và biểu đồ.
5. Kiểm tra chỉ số đánh giá mô hình và giới hạn của kết quả.
6. Rà soát nội dung báo cáo để tránh đưa ra kết luận vượt quá bằng chứng từ dữ liệu.


## 4. Nội dung  theo thành viên

| Thành viên | Phần phụ trách | Vấn đề tìm hiểu | Kết quả cần kiểm tra |
|---|---|---|---|
| **Tôn Thất Việt Khoa (24127190)** | **Q1–Q2** | Theo trao đổi chung của nhóm, các nội dung tham khảo gồm cách xác định dữ liệu giá thiếu, xử lý giá hợp lệ và phân tích đuôi giá .99. | Q1 có **2.062/42.675** dòng thiếu giá. Q2 có **3.821/8.394** sản phẩm hợp lệ mang đuôi .99. Cần đối chiếu cách tính tỷ lệ và không suy luận về doanh số khi thiếu dữ liệu bán hàng. |
| **Thiều Quang (24127114)** | **Q3** | Tìm hiểu cách xử lý thời gian giao dự kiến, chia nhóm giá và so sánh trong cùng danh mục, ngày thu thập. | Dữ liệu qua các bước: **42.675 → 9.265 → 6.220 → 5.840**. Chênh lệch **0,248 ngày** và **0,237 ngày** theo hai ngưỡng phân tích. |
| **Thiều Quang (24127114)** | **Q4** | Tìm hiểu cách phân loại nhãn sản phẩm, phân biệt nhãn môi trường và nhãn thông thường. | Có **807/9.265** bản ghi có nhãn bất kỳ và **347/9.265** bản ghi có nhãn môi trường theo quy tắc đã chọn. |
| **Thiều Quang (24127114)** | **Trình bày báo cáo** | Tham khảo cách tổ chức notebook, sử dụng MyST Book Theme và xử lý các lỗi kỹ thuật. | Kiểm tra các trang báo cáo, biểu đồ và kết quả kiểm thử. |
| **Nguyễn Đăng Khôi (24127065)** | **Q5–Q6** | Theo trao đổi chung của nhóm, các nội dung tham khảo gồm xử lý bản ghi lặp, lựa chọn đơn vị quan sát và đánh giá mô hình phân loại khi dữ liệu mất cân bằng. | Q5: **243,23 USD** theo dòng và **206,41 USD** theo sản phẩm. Q6: **8.819 sản phẩm**, **164** sản phẩm có coupon; LogisticRegression đạt **AP = 0,241**, baseline **0,023**. |

## 5. Tài liệu tham khảo để đối chiếu
1. Little, R. J. A., & Rubin, D. B. (1989). [The Analysis of Social Science Data with Missing Values](https://doi.org/10.1177/0049124189018002004). Sociological Methods & Research, 18(2–3), 292–326.

2. Cleveland, W. S., & McGill, R. (1984). [Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods](https://doi.org/10.1080/01621459.1984.10478080). Journal of the American Statistical Association, 79(387), 531–554.

3. Federal Trade Commission (FTC). [Environmental Claims: Summary of the Green Guides](https://www.ftc.gov/business-guidance/resources/environmental-claims-summary-green-guides).

4. Scikit-learn Developers. [average_precision_score – scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html).

5. Google for Developers. [Classification: Accuracy, Precision, Recall and Related Metrics](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall?hl=vi).