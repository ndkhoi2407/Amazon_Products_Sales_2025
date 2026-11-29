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

## Phản tư cá nhân và nhật ký sử dụng AI

### 1. Tôn Thất Việt Khoa – MSSV: 24127190 (Q1–Q2)

**Khó khăn gặp phải:** Trong quá trình phân tích dữ liệu giá sản phẩm, việc xác định giá trị bị thiếu và xử lý các sản phẩm xuất hiện nhiều lần là những vấn đề cần chú ý. Đối với Q2, việc thống kê đuôi giá cũng cần lựa chọn các sản phẩm có mức giá hợp lệ để tránh làm sai lệch kết quả.

**Cách giải quyết:** Sử dụng các bước kiểm tra dữ liệu, thống kê số lượng giá trị thiếu và phân tích theo từng danh mục. Đối với đuôi giá, thực hiện lọc dữ liệu hợp lệ và so sánh tỷ lệ xuất hiện giữa các nhóm sản phẩm. Các kết quả được trình bày bằng bảng thống kê và biểu đồ để dễ kiểm tra.

**Kiến thức rút ra:** Hiểu rõ hơn tầm quan trọng của chất lượng dữ liệu và cách lựa chọn đơn vị quan sát phù hợp. Đặc biệt, một đặc điểm phổ biến như đuôi giá .99 không đủ để kết luận rằng sản phẩm bán chạy hơn.

**Đóng góp:** Phụ trách khám phá dữ liệu và thực hiện Q1–Q2, tập trung vào vấn đề thiếu giá và đặc điểm đuôi giá sản phẩm.

### 2. Thiều Quang – MSSV: 24127114 (Q3–Q4)

**Khó khăn gặp phải:** Đối với Q3, dữ liệu ngày giao hàng dự kiến cần được xử lý và so sánh trong những điều kiện phù hợp. Nếu chỉ so sánh trực tiếp sản phẩm giá cao và giá thấp mà không xét danh mục hoặc ngày thu thập thì kết quả dễ bị ảnh hưởng bởi sự khác biệt giữa các nhóm. Trong Q4, một khó khăn khác là không phải nhãn nào xuất hiện trên sản phẩm cũng liên quan đến môi trường.

**Cách giải quyết:** Với Q3, tiến hành làm sạch dữ liệu, chia nhóm giá trong cùng danh mục và ngày thu thập, sau đó so sánh thời gian giao dự kiến. Đồng thời kiểm tra kết quả với các ngưỡng 45 ngày và 30 ngày. Với Q4, xây dựng quy tắc phân biệt nhãn bất kỳ và nhãn có nội dung môi trường rõ ràng, sau đó thống kê và trực quan hóa kết quả.

**Kiến thức rút ra:** Hiểu rõ hơn cách tiền xử lý dữ liệu, kiểm soát yếu tố ảnh hưởng khi so sánh và đánh giá độ nhạy của kết quả. Qua Q4, nhận thấy việc xác định tiêu chí phân loại rõ ràng rất quan trọng, vì cách định nghĩa nhãn có thể làm thay đổi đáng kể kết quả thống kê. Ngoài ra, kết quả phân tích chỉ phản ánh mối liên hệ quan sát được, không đủ cơ sở để kết luận quan hệ nhân quả.

**Đóng góp:** Phụ trách tiền xử lý dữ liệu, thực hiện Q3–Q4, xây dựng biểu đồ và trình bày kết quả phân tích trong báo cáo.

### 3. Nguyễn Đăng Khôi – MSSV: 24127065 (Q5–Q6)

**Khó khăn gặp phải:** Trong Q5, cùng một sản phẩm có thể xuất hiện nhiều lần trong dữ liệu, khiến các thống kê theo dòng và theo sản phẩm cho kết quả khác nhau. Đối với Q6, số lượng sản phẩm có coupon ít hơn nhiều so với sản phẩm không có coupon, gây khó khăn khi huấn luyện và đánh giá mô hình phân loại.

**Cách giải quyết:** Với Q5, so sánh kết quả thống kê trên các đơn vị quan sát khác nhau để đánh giá ảnh hưởng của bản ghi lặp. Với Q6, sử dụng mô hình baseline và các mô hình phân loại, kết hợp chia dữ liệu phù hợp để hạn chế rò rỉ thông tin. Kết quả mô hình được đánh giá bằng Average Precision và đối chiếu với baseline thay vì chỉ dựa vào accuracy.

**Kiến thức rút ra:** Hiểu rõ hơn ảnh hưởng của dữ liệu trùng lặp đến thống kê và tầm quan trọng của việc chia tập dữ liệu đúng cách trong Machine Learning. Đặc biệt, đối với bài toán có nhãn dương hiếm, cần sử dụng chỉ số đánh giá phù hợp và xem xét giới hạn của mô hình trước khi đề xuất ứng dụng.

**Đóng góp:** Phụ trách Q5–Q6, phân tích ảnh hưởng của các bản ghi sản phẩm lặp và xây dựng, đánh giá mô hình dự đoán sản phẩm có coupon.

### 4. Nhật ký sử dụng AI

Việc sử dụng công cụ AI để tìm hiểu phương pháp, hỗ trợ kỹ thuật và hoàn thiện dự án được ghi nhận trong `LLM_USAGE.md`. Các kết quả phân tích cần được nhóm kiểm tra và đối chiếu với dữ liệu trước khi đưa vào báo cáo.