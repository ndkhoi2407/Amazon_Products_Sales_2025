# Báo cáo dự án phân tích dữ liệu sản phẩm Amazon

**Môn học:** CSC17104 – Lập trình cho Khoa học dữ liệu  
**Đơn vị:** Trường Đại học Khoa học Tự nhiên, Đại học Quốc gia Thành phố Hồ Chí Minh


## Website báo cáo trực tuyến

- **Jupyter Book + MyST:** (https://ndkhoi2407.github.io/Amazon_Products_Sales_2025/)
- **GitHub Repository:** https://github.com/ndkhoi2407/Amazon_Products_Sales_2025

Báo cáo gồm 13 trang, bao gồm giới thiệu, nguồn dữ liệu, khám phá dữ liệu, tiền xử lý, Q1-Q6, phương pháp nghiên cứu, giá trị thực tế và tổng kết.

## Thành viên thực hiện

| Thành viên | Mã số sinh viên |
|---|---:|
| Tôn Thất Việt Khoa | 24127190 |
| Thiều Quang | 24127114 |
| Nguyễn Đăng Khôi | 24127065 |

## Phân công công việc

### 1. Tôn Thất Việt Khoa – MSSV: 24127190

**Phụ trách: Thu thập, khám phá dữ liệu và phân tích Q1–Q2.**

- Tìm hiểu nguồn dữ liệu Amazon trên Kaggle, tác giả, giấy phép và phương pháp thu thập.
- Khám phá cấu trúc dữ liệu, kiểu dữ liệu, giá trị thiếu, bản ghi trùng và các giá trị bất thường.
- **Q1:** Phân tích tình trạng thiếu giá bán theo danh mục và thời điểm thu thập.
- **Q2:** Phân tích phân bố các đuôi giá như `.99`, `.95`, `.00` theo danh mục và nhóm giá.
- Trình bày phương pháp, bảng thống kê, biểu đồ và kết luận của Q1–Q2.

**Sản phẩm bàn giao:** Notebook khám phá dữ liệu, notebook Q1–Q2, các module phân tích trong `src/` và phần giới thiệu dữ liệu trong README.

### 2. Thiều Quang – MSSV: 24127114

**Phụ trách: Tiền xử lý dữ liệu và phân tích Q3–Q4.**

- Kiểm tra dữ liệu gốc và dữ liệu đã làm sạch trên Kaggle; xây dựng quy trình tiền xử lý chung.
- Chuẩn hóa kiểu dữ liệu, giá bán, thông tin giao hàng và các thuộc tính phục vụ phân tích.
- **Q3:** So sánh thời gian giao hàng dự kiến giữa nhóm sản phẩm giá cao và giá thấp, có xét đến danh mục và ngày thu thập.
- **Q4:** Phân loại các nhãn liên quan đến môi trường, so sánh với cách thống kê tất cả nhãn sản phẩm.
- Thực hiện các bước kiểm tra độ nhạy, trực quan hóa và giải thích ý nghĩa thực tế của kết quả.
- Phối hợp kiểm tra và tổng hợp nội dung slide thuyết trình.

**Sản phẩm bàn giao:** `src/preprocessing.py`, `src/q3_delivery.py`, `src/q4_badges.py`, notebook tiền xử lý, notebook Q3–Q4 và nội dung slide liên quan.

### 3. Nguyễn Đăng Khôi – MSSV: 24127065

**Phụ trách: Phân tích Q5–Q6, Machine Learning và thiết kế slide thuyết trình (PowerPoint).**

- **Q5:** Phân tích ảnh hưởng của các bản ghi sản phẩm lặp đến giá trung bình và kết quả thống kê.
- **Q6:** Xây dựng mô hình dự đoán sản phẩm có coupon hay không từ các đặc trưng phù hợp.
- Chuẩn bị dữ liệu, kiểm soát rò rỉ dữ liệu và chia train/test theo sản phẩm.
- So sánh Dummy baseline, Logistic Regression và Random Forest.
- Sử dụng cross-validation trên tập huấn luyện để lựa chọn mô hình.
- Đánh giá kết quả, phân tích dự đoán sai và mức độ quan trọng của đặc trưng.
- Hỗ trợ kiểm tra khả năng chạy lại dự án trong môi trường chung.
- Thiết kế slide thuyết trình bằng Microsoft PowerPoint.
- Tổng hợp nội dung, biểu đồ và kết quả nghiên cứu của các thành viên để hoàn thiện bài thuyết trình.

**Sản phẩm bàn giao:** Notebook Q5–Q6, các module phân tích và Machine Learning tương ứng, slide PowerPoint (`team_slides.pptx`) và bản PDF (`slides.pdf`).

## Câu hỏi nghiên cứu

| Câu hỏi | Người thực hiện | Nội dung |
|---|---|---|
| Q1 | Tôn Thất Việt Khoa | Giá bán bị khuyết có tập trung theo danh mục hoặc ngày thu thập không? |
| Q2 | Tôn Thất Việt Khoa | Các mức giá kết thúc bằng 0,95; 0,99 và 0,00 phân bố như thế nào? |
| Q3 | Thiều Quang | Ngày giao dự kiến khác nhau ra sao giữa các nhóm giá khi xét danh mục và ngày thu thập? |
| Q4 | Thiều Quang | Các cách phân loại nhãn ảnh hưởng thế nào đến tỷ lệ nhãn liên quan đến môi trường? |
| Q5 | Nguyễn Đăng Khôi | Việc một sản phẩm xuất hiện nhiều lần ảnh hưởng thế nào đến thống kê giá và danh mục? |
| Q6 | Nguyễn Đăng Khôi | Có thể dự đoán sản phẩm có mã giảm giá từ các thuộc tính quan sát được hay không? |

## Phạm vi và dữ liệu

Dự án phân tích bộ dữ liệu *Amazon Products Sales Dataset 42K Items (2025)* được công bố trên Kaggle. Dữ liệu mô tả trang thông tin sản phẩm tại các thời điểm thu thập, không phải dữ liệu giao dịch hoặc số liệu bán hàng chính thức của Amazon. Ngày giao hàng trong dữ liệu là ngày dự kiến.

Hai tệp CSV gốc trong `data/raw/` được giữ nguyên. Kết quả xử lý, bảng và biểu đồ được lưu riêng trong `data/processed/` và `outputs/`.
Để chạy lại trên máy khác, tải dataset từ trang Kaggle ở dưới, giải nén hai tệp `amazon_products_sales_data_uncleaned.csv` và `amazon_products_sales_data_cleaned.csv` vào `data/raw/`. Không đổi tên hoặc sửa hai tệp này.

### Nguồn và giấy phép

- Nguồn dữ liệu: [Amazon Products Sales Dataset 42K+ Items - 2025](https://www.kaggle.com/datasets/ikramshah512/amazon-products-sales-dataset-42k-items-2025), do Ikram Ul Hassan đăng trên Kaggle.
- Trang Kaggle ghi giấy phép **CC BY-NC 4.0**: [điều khoản giấy phép](https://creativecommons.org/licenses/by-nc/4.0/). Đây là thông tin trên trang Kaggle được kiểm tra ngày 03/11/2026; nhóm không tự nhận là tác giả dữ liệu gốc.
- Mô tả của người đăng nói tệp chưa làm sạch là dữ liệu được thu thập bằng scraping. Trang này không nêu công cụ, quy trình, hay thời điểm lấy từng bản ghi. Cột `data_collected_at` có trong dữ liệu.
- Nhóm dùng dữ liệu cho bài tập môn học và giữ nguyên hai CSV gốc. Trước khi chia sẻ dữ liệu bên ngoài lớp, cần đọc điều khoản CC BY-NC 4.0 và kiểm tra quyền với nội dung bên thứ ba trong dữ liệu.

### Kết quả chính từ lần chạy hiện tại

Các số liệu sau được lấy từ kết quả JSON do chương trình sinh ra. Nhóm sử dụng chúng để đối chiếu với biểu đồ và bàn luận giới hạn của từng câu hỏi.

| Câu | Số liệu trong kết quả |
|---|---|
| Q1 | 42.675 dòng nguồn; 2.062 dòng thiếu `discounted_price`; Cramér's V = 0,228 khi so sánh tỷ lệ thiếu theo danh mục. |
| Q2 | 8.394 sản phẩm đủ điều kiện; có 3.821 giá kết thúc `.99`, 1.179 giá `.00` và 462 giá `.95`. |
| Q3 | 5.840 dòng được phân tích; chênh lệch trung bình giữa nhóm giá cao và thấp là 0,25 ngày (khoảng tin cậy 95%: 0,08–0,42), trong cùng danh mục và ngày thu thập. |
| Q4 | Trong 9.265 dòng sản phẩm-ngày, 347 dòng có nhãn môi trường theo cách phân loại chặt (3,75%); 807 dòng có ít nhất một nhãn (8,71%). |
| Q5 | Giá trung bình theo dòng hợp lệ là 243,23; dùng một dòng cho mỗi sản phẩm là 206,41. Đây là hai cách tính khác nhau trên dữ liệu có sản phẩm lặp. |
| Q6 | Tập kiểm tra có 1,764 sản phẩm, 40 coupon; CV chọn RandomForest (scikit-learn 1.8.0); AP test 0.266 so với baseline 0.023. |

Chi tiết nằm trong `outputs/tables/q1_results.json` đến `q6_results.json`. Riêng Q6, nhãn mã giảm giá ít gặp; kết quả không bảo đảm áp dụng được cho các sản phẩm khác.

### Bài liên quan

- [Notebook làm sạch và tạo biến từ cùng bộ dữ liệu](https://www.kaggle.com/code/ikramshah512/amazon-products-data-cleaning-feature-engineering).
- [Một dự án công khai dùng cùng bộ dữ liệu](https://github.com/TrNguyenMQuan/analysis_and_modeling_amazon_product_sale). Nhóm ghi nguồn này để nêu bài liên quan; không sao chép mã hoặc kết quả.

## Xem báo cáo MyST

Báo cáo được xây dựng bằng MyST Book Theme.
Tại thư mục gốc dự án, chạy:

```powershell
Set-Location .\book_src
py -3.13 -c "import sys; from mystmd_py.main import main; sys.argv=['myst','start','--port','3000']; sys.exit(main())"
```

Mở `http://localhost:3000` sau khi MyST khởi động. Không mở trực tiếp `_build/html/index.html` bằng `file://`.
Để xuất HTML, chạy `py -3.13 -c "import sys; from mystmd_py.main import main; sys.argv=['myst','build','--html']; sys.exit(main())"` trong `book_src/`.
Hướng dẫn chi tiết: [BUILD_MYST.md](BUILD_MYST.md).

## Chạy lại phân tích trên Windows

Mở Terminal PowerShell tại thư mục gốc dự án.
Đảm bảo hai CSV gốc có trong `data/raw/`.

```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 -m pip install mystmd
py -3.13 -m unittest discover -s tests -v
py -3.13 -m src.run_all
```

Các lệnh trên dùng Python 3.13 cài trên Windows, không yêu cầu tạo `.venv`. Thư viện dùng chung với các dự án khác nên cần chú ý phiên bản.
Kết quả được ghi vào `data/processed/` và `outputs/`.
File `data/SHA256SUMS.txt` dùng để đối chiếu hai CSV nguồn.

Để mở notebook trong JupyterLab:

```powershell
py -3.13 -m jupyter lab
```

Các notebook phân tích nằm trong thư mục `notebooks/`.
Có thể chạy lần lượt notebook tiền xử lý, EDA và Q1–Q6.

## Cấu trúc chính

- `book_src/`: cấu hình `myst.yml`, Markdown và 8 notebook nguồn MyST.
- `BUILD_MYST.md`: hướng dẫn build và mở MyST Book Theme.
- `notebooks/`: 7 notebook phân tích gốc.
- `src/`: mã xử lý dữ liệu và phân tích Q1–Q6.
- `data/raw/`: hai CSV nguồn.
- `data/SHA256SUMS.txt`: mã băm kiểm tra CSV.
- `data/processed/`: dữ liệu đã chuẩn bị.
- `outputs/`: bảng kết quả và biểu đồ.
- `tests/`: kiểm thử tự động.

## Công cụ hỗ trợ

- Nhật ký sử dụng công cụ hỗ trợ: [`LLM_USAGE.md`](LLM_USAGE.md)

Các con số mô tả mối liên hệ trong mẫu; không suy ra quan hệ nhân quả. Các trường hợp sử dụng AI được nêu trong `LLM_USAGE.md` theo yêu cầu môn học.


## Kết quả và cách đối chiếu

- `PHAN_TICH_GIA_TRI_THUC_TE.md`: tóm tắt 6 câu hỏi, người hưởng lợi, kết quả và quyết định được hỗ trợ.
- `TONG_KET_KET_QUA.md`: các phát hiện chính, giới hạn và hướng nghiên cứu thêm.
- `BAO_CAO_GIA_TRI_THUC_TE.pdf`: báo cáo kết quả và biểu đồ.
- `slides.pdf` / `team_slides.pptx`: bài trình bày.
- `LLM_USAGE.md`: nhật ký sử dụng AI cần khai báo theo yêu cầu môn học.

Hướng dẫn dựng lại báo cáo MyST được trình bày trong BUILD_MYST.md.

**Chú ý:** Việc nhóm sử dụng công cụ hỗ trợ được khai báo theo đúng phạm vi trong `LLM_USAGE.md`. Phần phản tư cá nhân do từng người tự viết dựa trên trải nghiệm thực tế, không thể suy ra chỉ bằng việc đọc mã nguồn.

<!-- SOURCE_AUDIT_2026_START -->
## Đối chiếu nguồn dữ liệu và công trình liên quan

- **Nguồn:** [Amazon Products Sales Dataset 42K+ Items - 2025](https://www.kaggle.com/datasets/ikramshah512/amazon-products-sales-dataset-42k-items-2025), do Ikram Ul Hassan đăng trên Kaggle. Giấy phép hiển thị trên trang là CC BY-NC 4.0.
- **Thời gian ghi nhận trong CSV:** 21/08/2025 - 30/08/2025 (`data_collected_at`); đây không phải ngày công bố.
- **Ngày công bố dataset:** Chưa xác minh được từ tài liệu nguồn.
- **Phương pháp thu thập:** Người đăng mô tả dữ liệu raw được scraping. Chưa có đủ thông tin về công cụ, khung lấy mẫu và tính đại diện. Nhóm không trực tiếp thu thập.

| Công trình | Nội dung | Điểm khác của nhóm |
|---|---|---|
| [Kaggle - Data Cleaning / Feature Engineering](https://www.kaggle.com/code/ikramshah512/amazon-products-data-cleaning-feature-engineering) | Làm sạch và tạo biến dữ liệu. | Nhóm phân tích Q1-Q6: thiếu giá, đuôi giá, giao dự kiến, nhãn môi trường, bản ghi lặp và dự đoán coupon. |
| [GitHub - analysis_and_modeling_amazon_product_sale](https://github.com/TrNguyenMQuan/analysis_and_modeling_amazon_product_sale) | Phân tích đánh giá, quảng cáo và khuyến mãi. | Nhóm tập trung vào chất lượng dữ liệu, đơn vị quan sát, phân tầng danh mục/ngày và dự đoán coupon. |

Sự khác biệt được đối chiếu theo câu hỏi và phạm vi phân tích; không tự động chứng minh mã nguồn độc lập.
<!-- SOURCE_AUDIT_2026_END -->


### Lưu ý về lưu trữ dữ liệu

Các tệp CSV trong `data/raw/` và `data/processed/` không được commit lên GitHub nhằm giảm dung lượng repository và tuân thủ yêu cầu đồ án. Người dùng cần tải dữ liệu từ nguồn Kaggle đã cung cấp và đặt vào đúng thư mục trước khi chạy lại phân tích.

Website MyST sử dụng kết quả và biểu đồ đã lưu trong notebook nên không yêu cầu tải dữ liệu CSV để đọc báo cáo.
