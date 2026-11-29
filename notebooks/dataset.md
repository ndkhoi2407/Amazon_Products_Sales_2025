# Nguồn dữ liệu và quy ước xử lý

**Dataset:** [Amazon Products Sales Dataset (42K Items, 2025)](https://www.kaggle.com/datasets/ikramshah512/amazon-products-sales-dataset-42k-items-2025)

Hai bản CSV được giữ nguyên trong `data/raw/`: `amazon_products_sales_data_uncleaned.csv` và `amazon_products_sales_data_cleaned.csv`.

## Những quy ước nhóm đã thống nhất

- **Không mặc định mỗi dòng là một sản phẩm độc lập.** Nhiều bản ghi có thể thuộc cùng sản phẩm hoặc cùng ngày.
- **Không tự xóa giá trị khuyết hoặc thay bằng 0.** Mỗi câu hỏi lựa chọn tập dữ liệu phù hợp với mục tiêu phân tích.
- **Dùng bản dữ liệu đã làm sạch do Kaggle công bố để phân tích**, bản chưa làm sạch để đối chiếu.
- **Tạo tệp dữ liệu sẵn sàng phân tích riêng**, không ghi đè hai tệp CSV ban đầu.
- Số dòng thay đổi sau mỗi bước lọc/gộp phải được giải thích trong báo cáo.

## Giới hạn nguồn dữ liệu

Nguồn này là các listing sản phẩm chứ không phải các giao dịch thực tế. Thông tin ngày giao là dự kiến. Cần xác minh giấy phép, phương pháp thu thập và thời điểm công bố tại trang nguồn trước khi nộp. Với nội dung đã cleaned bởi người công bố, không được suy đoán họ đã nội suy theo quy tắc nào nếu chưa có tài liệu xác nhận.

## Tài liệu nhóm

Đọc `DATA_SOURCES.md`, `README.md` và `LLM_USAGE.md` để biết chi tiết về nguồn dữ liệu, preprocessing và việc sử dụng công cụ hỗ trợ.

<!-- SOURCE_AUDIT_2026_START -->
## Thông tin nguồn được kiểm tra thêm

- Ngày ghi nhận trong CSV (`data_collected_at`): **21/08/2025 - 30/08/2025**; không phải ngày công bố.
- Ngày công bố chính xác trên Kaggle: **chưa xác minh được**.
- Phương pháp theo mô tả người đăng: **scraping**; chưa có đầy đủ thông tin về khung mẫu, công cụ và tính đại diện.
- So sánh công trình liên quan: xem `README.md`.
<!-- SOURCE_AUDIT_2026_END -->
