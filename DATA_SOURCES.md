# Nguồn & mức độ tin cậy

| Mục | Thông tin / trạng thái |
|---|---|
| Chủ đề | Thông tin sản phẩm trên trang Amazon, snapshot 2025 |
| Nguồn | https://www.kaggle.com/datasets/ikramshah512/amazon-products-sales-dataset-42k-items-2025 |
| Người đăng dataset( Author) | Ikram Ul Hassan (theo trang Kaggle) |
| Dữ liệu nhận từ người dùng | `amazon_products_sales_data_uncleaned.csv` và `amazon_products_sales_data_cleaned.csv` |
| Ngày quan sát trong CSV | Kiểm tra tự động bằng notebook/`source_quality.json`; không suy từ tên 2025 |
| Cách thu thập theo mô tả của người đăng | Trang Kaggle mô tả tệp chưa làm sạch là dữ liệu “raw scraped data”. Không có thông tin cụ thể về công cụ, trang được lấy, cách lấy mẫu hay quy trình kiểm tra. Nhóm không tự thu thập dữ liệu này. |
| Giấy phép theo metadata Kaggle | **Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. Đã kiểm tra trang dữ liệu ngày 03/11/2026: https://creativecommons.org/licenses/by-nc/4.0/ |
| Giới hạn về giấy phép | Đây là thông tin do trang Kaggle khai báo, không phải xác nhận độc lập về quyền của mọi nội dung trong dữ liệu. Cần giữ ghi công và không dùng cho mục đích thương mại theo giấy phép; kiểm tra điều khoản trước khi chia sẻ lại dữ liệu. |
| Giấy phép notebook của người đăng | Không suy ra giấy phép notebook là giấy phép của dataset, hoặc ngược lại. |
| Giới hạn | Thiếu ngày giao, giá, nhãn; lặp cùng ASIN; category có thể suy từ tiêu đề; không có dữ liệu vùng nhận/Prime/giá vận chuyển |
| Public related work | Kaggle notebook *Amazon Products Data Cleaning Feature Engineering*: https://www.kaggle.com/code/ikramshah512/amazon-products-data-cleaning-feature-engineering.
Cả hai CSV được giữ nguyên trong dự án. Trước khi đưa CSV lên nơi công khai, nhóm cần kiểm tra lại giấy phép và quyền với nội dung bên thứ ba; nếu chưa chắc, chỉ dẫn tới trang Kaggle thay vì tải lại dữ liệu.

<!-- SOURCE_AUDIT_2026_START -->
## Thông tin nguồn được kiểm tra thêm

- Ngày ghi nhận trong CSV (`data_collected_at`): **21/08/2025 - 30/08/2025**, không phải ngày công bố.
- Ngày công bố chính xác trên Kaggle: **chưa xác minh được trực tiếp từ metadata Kaggle**. Một trang tổng hợp thứ cấp (SelectDataset: https://www.selectdataset.com/dataset/51d4eab84541c8f16b945b43de6b55e4) ghi ngày tạo **01/09/2025**, nhưng đây không phải xác nhận chính thức của Kaggle; chỉ dẫn như nguồn tham khảo, không coi là ngày công bố đã được xác minh.
- Phương pháp theo mô tả người đăng: **scraping**; thiếu thông tin chi tiết về khung mẫu và công cụ.
- So sánh công trình liên quan: xem `README.md`.
<!-- SOURCE_AUDIT_2026_END -->
