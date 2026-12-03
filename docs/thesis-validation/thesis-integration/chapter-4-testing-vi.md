# Kiểm thử chức năng trên Windows

## Đối tượng, dữ liệu và cách đánh giá

Thử nghiệm chức năng dùng bản HybridSign 0.1.0-rc1 trên Windows 11 Pro 64 bit. Bản sao của gói portable được đối chiếu SHA-256 với hiện vật đã nghiệm thu trước khi chạy. Các thao tác chọn PDF, chọn kho, nhập mật khẩu và lưu kết quả đi qua cửa sổ thực và hộp thoại Windows. Kịch bản tự động ghi lại thông báo trên giao diện, kiểm tra tệp đã xuất và đối chiếu kết quả xác minh riêng. Dữ liệu gồm PDF mẫu công khai, kho khóa dùng riêng cho thử nghiệm và tài liệu tạo bằng chương trình. Mỗi ca đạt khi trạng thái quan sát và tệp trên đĩa phù hợp với điều kiện đặt ra.

Hai ca cần trộn khóa công khai được thực hiện ở lớp mật mã. Các ca này gọi trình xác minh hiện có bằng hai giá trị khóa công khai và đo kết quả thực của từng thuật toán. Cách kiểm tra đó phù hợp với giao diện hiện tại, nơi người dùng chọn khóa theo cặp. Bộ thử nghiệm tự động từ mã nguồn được chạy riêng. Số ca đạt của các lớp thử nghiệm được báo cáo theo từng bộ vì một số hành vi được kiểm tra trong nhiều bộ.

## Quản lý kho khóa và quy trình ký

Ứng dụng tạo kho mã hóa và hiển thị trạng thái khóa. Phép kiểm tra mở kho xác thực thu được cặp khóa tương ứng với Hybrid Key ID ban đầu. Khi mở lại đúng mật khẩu sau thao tác khóa, ID của cặp khóa không đổi. Với mật khẩu sai, ứng dụng báo chưa mở được kho. Chọn PDF ở trạng thái đó cho thấy các nút tiếp tục và ký bị vô hiệu hóa. Tệp kho giữ nguyên theo phép đối chiếu SHA-256.

[Chèn Hình 4.A - Kết quả thử mật khẩu sai.](../testing/screenshots/KT03-wrong-password.png)

Trong ca ký, ứng dụng đọc PDF mẫu 742 byte và công bố một tệp riêng dài 5 368 byte. Dãy byte của tệp nguồn giữ nguyên. Ứng viên đã qua hai phép xác minh trước khi hiển thị trạng thái lưu thành công. Xác minh độc lập trên tệp đã xuất cũng đạt. Ca khởi động lại kiểm tra một tiến trình mới mở lại kho cũ với cùng Hybrid Key ID và xác minh thành công PDF đã ký trước đó.

[Chèn Hình 4.B - Kết quả công bố PDF đã ký.](../testing/screenshots/KT04-signed.png)

## Xác minh và các trường hợp bị từ chối

| Ca | Điều kiện thử | Quan sát |
| --- | --- | --- |
| KT05 | PDF đã ký với đúng cặp khóa | Ứng dụng báo hợp lệ. Hai phép xác minh mật mã đạt. |
| KT06 | Đổi một đoạn nội dung trong PDF và giữ nguyên hai vùng chứa | Ứng dụng từ chối. Cấu trúc vùng chứa vẫn đạt kiểm tra. |
| KT07 | PDF đã ký với cặp khóa độc lập | Ứng dụng từ chối. |
| KT09 | PDF chưa có cặp chữ ký | Ứng dụng từ chối ở bước kiểm tra cấu trúc. |
| KT10 | Khóa Ed25519 đúng, khóa Falcon-512 thuộc cặp khác | Ed25519 đạt. Falcon-512 và kết quả lai bị từ chối. |
| KT11 | Khóa Ed25519 thuộc cặp khác, khóa Falcon-512 đúng | Falcon-512 đạt. Ed25519 và kết quả lai bị từ chối. |

[Chèn Hình 4.C - Xác minh với cặp khóa tương ứng.](../testing/screenshots/KT05-valid.png)

Trong KT06, phép sửa thay tám byte trong phần văn bản được cả hai thuật toán bảo vệ, giữ nguyên độ dài PDF và toàn bộ phần nối thêm chứa chữ ký. Vì vậy ứng dụng bác bỏ một tài liệu đã bị sửa nội dung dù hình thức hai vùng chứa vẫn đạt. Qua một đối chứng riêng, việc đổi một ký tự hex của chữ ký Ed25519 giữ nguyên thông điệp Ed25519 nhưng làm đổi tiền băm SHAKE256 của lớp ngoài. Hai đầu vào chữ ký được đánh giá riêng và kết quả lai bị từ chối. Các quan sát phù hợp với điều kiện chấp nhận gồm cấu trúc hợp lệ và đồng thời đạt cả hai phép xác minh.

[Chèn Hình 4.D - Xác minh tệp có nội dung được sửa sau khi ký.](../testing/screenshots/KT06-tampered.png)

## Khả năng đọc ba cấu trúc PDF

Bộ mẫu gồm một PDF văn bản một trang, một PDF văn bản ba trang và một PDF có ảnh một trang. Với mỗi cặp, ứng dụng ký, lưu và xác minh đầu ra. Phép đối chiếu dãy byte xác nhận tệp nguồn giữ nguyên và phần gốc vẫn nằm nguyên vẹn ở đầu tệp đã ký. Bộ đọc PDF của Windows kết xuất được cả hai phiên bản với đúng số trang. Năm cặp ảnh trang kết xuất có cùng kích thước và giá trị điểm ảnh. Phần tăng kích thước là 4 626 byte cho mỗi PDF với cách bố trí mặc định.

## Phạm vi kết luận

Lượt xác nhận tự động đầy đủ đạt 1 759 ca pytest và bỏ qua tám ca liên kết tượng trưng do quyền Windows. Playwright đạt 266 ca. Kiểm tra kiểu và build frontend hoàn tất. Lượt pytest trước đó từng hết thời hạn ở bước nhập tên tệp trong một hộp thoại. Ca đó đạt khi chạy lại cùng bộ thử nghiệm từ checkout mới. Kết quả này ghi nhận cả hành vi chức năng và giới hạn của phép điều khiển giao diện.

Kết quả chức năng mô tả các ca đã chạy qua một bản ứng dụng, một bộ đọc và cấu hình Windows đã nêu. Các phép đối chiếu mật mã xác nhận tệp theo cặp khóa được chọn. Danh tính người ký, thời gian ký có chứng thực và khả năng tương tác với công cụ chữ ký PDF theo chuẩn cần bằng chứng riêng. Kiểm thử trên máy Windows sạch chưa được thực hiện. Bảng chi tiết, ảnh gốc và số đếm của từng bộ thử nghiệm được lưu trong phụ lục kỹ thuật. [Bảng ca thử](../testing/test-cases.md) · [Kết quả các bộ tự động](../testing/automated-results.md) · [Đối chiếu kết xuất PDF](../testing/pdf-compatibility.md)
