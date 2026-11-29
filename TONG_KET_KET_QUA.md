# Tổng kết dự án và ý nghĩa thực tiễn

## 5 phát hiện có thể kiểm chứng

1. **Kiểm soát chất lượng giá trước khi so sánh:** 2.062/42.675 dòng thiếu giá (`discounted_price`). Tỷ lệ này không đồng đều theo danh mục (Cramér V cấp dòng ≈ 0.228, cấp một sản phẩm ≈ 0.172). Người làm báo cáo cần cân nhắc sai lệch do thiếu giá.
2. **Đuôi giá .99 phổ biến nhưng không chứng minh hiệu quả bán hàng:** 3,821 / 8,394 sản phẩm hợp lệ (~45.5%) có đuôi .99. Có thể dùng trong khảo sát định giá, không quy thành hiệu quả chuyển đổi.
3. **Giá cao không đảm bảo giao dự kiến nhanh hơn:** Khi so sánh cùng danh mục và ngày thu thập, chênh trung bình nhóm giá cao so với thấp = +0.248 ngày (CI theo bootstrap strata [0.077; 0.418]). Người mua nên kiểm tra ngày giao dự kiến riêng.
4. **Đếm nhãn rộng gây khác biệt đáng kể:** Có nhãn bất kỳ 8.71%, nhãn được phân loại có nội dung môi trường rõ 3.75% trên cấp sản phẩm-ngày. Chênh 4.96 điểm phần trăm. Nhãn hiển thị không xác nhận tác động xanh thực tế.
5. **Đơn vị quan sát ảnh hưởng giá trung bình và độ tin cậy mô hình:** Q5 cho thấy trung bình theo dòng 243.23 USD so với theo sản phẩm 206.41 USD. Q6 chọn RandomForest qua CV với AP test 0.266 so với baseline 0.023, nhưng có ít mẫu coupon và không đủ cơ sở để đưa ra ứng dụng thực tế chưa thử nghiệm.

## Kết nối trực tiếp với quyết định

Xem trang **Giá trị thực tế của sáu câu hỏi** để đối chiếu đối tượng hưởng lợi, phương pháp, số liệu và quyết định mà mỗi câu hỏi hỗ trợ. Những kết luận có thể ứng dụng là **đề xuất quy trình kiểm tra dữ liệu, cách trình bày thông tin cho người mua và phương án xếp hạng sản phẩm**; không phải lời khẳng định về hành vi, doanh thu hay quan hệ nhân quả.

## Giới hạn và cách phát triển

- **Nguồn:** Kaggle cung cấp các snapshot listing, không phải mẫu ngẫu nhiên toàn Amazon. Cách thu thập chi tiết, giấy phép của mọi nội dung bên thứ ba và tính đại diện chưa được xác thực độc lập.
- **Quan sát:** Dữ liệu giá cleaned có thể đã qua xử lý ngoài phạm vi nhóm; có bản ghi lặp theo sản phẩm và ngày, thiếu thông tin vùng giao/Prime/coupon còn hiệu lực.
- **Phương pháp:** Q3 bootstrap theo nhóm chưa loại hết phụ thuộc giữa các sản phẩm; Q5 bootstrap CI bao gồm 0; Q6 test đơn lẻ và nhãn dương hiếm.
- **Nâng cấp tiếp:** Dữ liệu theo vùng/điều kiện giao thật, chứng nhận xanh được xác minh, ASIN chuẩn và snapshot theo thời gian; đánh giá Q6 trên cohort theo thời gian và thử nghiệm xếp hạng trong thực tế.

## Phản tư và nhật ký công cụ

Phần phản tư cá nhân do từng thành viên tự hoàn thiện. Nhật ký sử dụng ChatGPT được trình bày trong `LLM_USAGE.md`.