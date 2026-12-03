# Đóng góp của luận văn

Luận văn kế thừa cách phối hợp Ed25519 và Falcon-512 của nguyên mẫu FALCON/eSign. Ed25519 ký trạng thái PDF thứ nhất. Falcon-512 ký sau, trên tiền băm của trạng thái chứa vùng chữ ký Ed25519 đã hoàn tất. Hai thuật toán và cấu trúc ký hai lớp là nền tảng của nghiên cứu trước. [2]-[5]

Về triển khai, luận văn đặc tả phạm vi byte của từng chữ ký và xây dựng bộ phân tích kiểm tra một cặp vùng chứa theo đúng thứ tự. Quy trình ký kiểm tra ứng viên trước khi thay thế tệp đích. Hai khóa riêng được bảo vệ trong kho mã hóa cục bộ. Ứng dụng Windows hỗ trợ tạo kho, khóa và mở kho, ký PDF và xác minh bằng cặp khóa công khai đã chọn.

Về thực nghiệm, luận văn triển khai hai quy trình PDF đơn lớp làm đối chứng cho quy trình lai. Phép đo tách thời gian thực hiện thuật toán, thời gian ký và xuất tệp, và thời gian xác minh độc lập. So sánh ghép cặp trên ba môi trường dùng cùng tệp và khối đo để định lượng phần chi phí tăng. Kiểm thử chức năng trên bản đóng gói bổ sung bằng chứng cho trường hợp hợp lệ, nội dung bị sửa, sai khóa, một chữ ký sai và khôi phục khóa sau khi khởi động lại.

Phạm vi đánh giá là nguyên mẫu, bộ đầu vào và cấu hình đã kiểm tra. Luận văn phân biệt cấu trúc tệp hợp lệ, chữ ký hợp lệ theo cặp khóa đã chọn, ràng buộc danh tính và thời gian ký tin cậy. [8]-[11]
