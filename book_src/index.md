# Báo cáo phân tích dữ liệu sản phẩm Amazon – Nhóm 19

**CSC17104 · Lập trình cho Khoa học dữ liệu · Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM**

## Thành viên thực hiện

| Thành viên | Mã số sinh viên |
| --- | --- |
| Tôn Thất Việt Khoa | 24127190 |
| Thiều Quang | 24127114 |
| Nguyễn Đăng Khôi | 24127065 |

## Phân công công việc

### 1. Tôn Thất Việt Khoa – MSSV: 24127190

**Phụ trách: Thu thập, khám phá dữ liệu và phân tích Q1–Q2**

- Tìm hiểu nguồn dữ liệu Amazon trên Kaggle, tác giả, giấy phép và phương pháp thu thập.
- Khám phá cấu trúc dữ liệu, kiểu dữ liệu, giá trị thiếu, bản ghi trùng và các giá trị bất thường.
- **Q1:** Phân tích tình trạng thiếu giá bán theo danh mục và thời điểm thu thập.
- **Q2:** Phân tích phân bố các đuôi giá như `.99`, `.95`, `.00` theo danh mục và nhóm giá.
- Trình bày phương pháp, bảng thống kê, biểu đồ và kết luận của Q1–Q2.

**Sản phẩm bàn giao:** Notebook khám phá dữ liệu, notebook Q1–Q2, các module phân tích trong `src/` và phần giới thiệu dữ liệu trong README.

### 2. Thiều Quang – MSSV: 24127114

**Phụ trách: Tiền xử lý dữ liệu và phân tích Q3–Q4**

- Kiểm tra dữ liệu gốc và dữ liệu đã làm sạch trên Kaggle; xây dựng quy trình tiền xử lý chung.
- Chuẩn hóa kiểu dữ liệu, giá bán, thông tin giao hàng và các thuộc tính phục vụ phân tích.
- **Q3:** So sánh thời gian giao hàng dự kiến giữa nhóm sản phẩm giá cao và giá thấp, có xét đến danh mục và ngày thu thập.
- **Q4:** Phân loại các nhãn liên quan đến môi trường, so sánh với cách thống kê tất cả nhãn sản phẩm.
- Thực hiện các bước kiểm tra độ nhạy, trực quan hóa và giải thích ý nghĩa thực tế của kết quả.
- Phối hợp kiểm tra và tổng hợp slide thuyết trình.

**Sản phẩm bàn giao:** `src/preprocessing.py`, `src/q3_delivery.py`, `src/q4_badges.py`, notebook tiền xử lý, notebook Q3–Q4 và phần slide liên quan.

### 3. Nguyễn Đăng Khôi – MSSV: 24127065

**Phụ trách: Phân tích Q5–Q6, Machine Learning và thiết kế slide thuyết trình (PowerPoint)**

- **Q5:** Phân tích ảnh hưởng của các bản ghi sản phẩm lặp đến giá trung bình và kết quả thống kê.
- **Q6:** Xây dựng mô hình dự đoán sản phẩm có coupon hay không từ các đặc trưng phù hợp.
- Chuẩn bị dữ liệu, kiểm soát rò rỉ dữ liệu và chia train/test theo sản phẩm.
- So sánh Dummy baseline, Logistic Regression và Random Forest.
- Sử dụng cross-validation trên tập huấn luyện để lựa chọn mô hình.
- Đánh giá kết quả, phân tích dự đoán sai và mức độ quan trọng của đặc trưng.
- Hỗ trợ kiểm tra khả năng chạy lại dự án trong môi trường chung.
- Thiết kế slide thuyết trình bằng Microsoft PowerPoint.
- Tổng hợp nội dung, biểu đồ và kết quả nghiên cứu để hoàn thiện bài thuyết trình.

**Sản phẩm bàn giao:** `src/q5_duplicates.py`, `src/q6_ml.py`, notebook Q5–Q6, kết quả đánh giá mô hình và slide thuyết trình PowerPoint (`team_slides.pptx`, `slides.pdf`).

### Phối hợp chung

Cả ba thành viên cùng kiểm tra số liệu, bảng, biểu đồ và kết luận trong báo cáo. Mỗi thành viên chịu trách nhiệm giải thích hai câu hỏi được phân công và nắm được quy trình xử lý dữ liệu chung của nhóm.

## Phạm vi và nguồn dữ liệu

Báo cáo sử dụng bộ dữ liệu *Amazon Products Sales Dataset 42K Items (2025)* công bố trên Kaggle. Đây là dữ liệu mô tả trang thông tin sản phẩm tại các thời điểm thu thập, không phải dữ liệu giao dịch hoặc số liệu bán hàng chính thức của Amazon. Ngày giao hàng là ngày dự kiến.

Hai tệp dữ liệu gốc được giữ nguyên. Các bước xử lý và phân tích tạo ra bảng, biểu đồ và kết quả trong báo cáo mà không sửa đổi dữ liệu nguồn.

## Cách đọc báo cáo

Báo cáo được trình bày theo quy trình phân tích dữ liệu, bắt đầu từ việc tìm hiểu nguồn dữ liệu, khám phá và tiền xử lý, sau đó thực hiện sáu câu hỏi nghiên cứu do ba thành viên phụ trách.

Mỗi câu hỏi trình bày mục tiêu nghiên cứu, phương pháp thực hiện, kết quả phân tích, biểu đồ minh họa và ý nghĩa thực tế. Phần cuối báo cáo tổng hợp các phát hiện quan trọng, đánh giá giới hạn của phương pháp và đề xuất hướng phát triển tiếp theo.

