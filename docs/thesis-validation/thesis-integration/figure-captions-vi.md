# Chú thích hình cho luận văn

## Hình thiết kế và phạm vi byte

| Hình | Chú thích dùng trong Word | Bản xuất |
| --- | --- | --- |
| Hình 3.A | **Quy trình tạo chữ ký số lai.** Hệ thống tạo trạng thái Ed25519 hoàn chỉnh, tính tiền băm SHAKE256 cho Falcon-512, rồi tự xác minh ứng viên trên đĩa trước khi công bố. | [PNG 2800 × 1496](../diagrams/exported/01-ky-lai.png) |
| Hình 3.B | **Quy trình xác minh chữ ký số lai.** Bộ xác minh kiểm tra cấu trúc trước. Khi cấu trúc đạt, hai phép xác minh dùng hai khóa công khai và kết quả được kết hợp theo điều kiện AND. | [PNG 2800 × 1552](../diagrams/exported/02-xac-minh-lai.png) |
| Hình 3.C | **Phạm vi byte của hai lớp chữ ký.** Các khoảng byte có điểm cuối loại trừ. Falcon bao phủ toàn bộ trạng thái đã ký Ed25519 và bỏ qua khoảng lưu chữ ký Falcon. Offset lấy từ PDF mẫu 742 byte. | [PNG 3000 × 1368](../diagrams/exported/03-pham-vi-byte.png) |
| Hình 3.D | **Kiến trúc ứng dụng ký số cục bộ trên Windows.** Giao diện trong WebView2 phối hợp với hộp thoại Windows và phần xử lý Python để mở kho khóa, chọn PDF, ký và xác minh. | [PNG 2920 × 1564](../diagrams/exported/04-kien-truc-desktop.png) |

Các tệp SVG có thể chỉnh sửa nội dung và bố cục. Chữ dùng phông Arial. PNG được xuất ở gấp hai lần kích thước bản vẽ. [Bản SVG](../diagrams/editable/)

## Hình kiểm thử chức năng

| Hình | Chú thích dùng trong Word | Ảnh |
| --- | --- | --- |
| Hình 4.A | **Kết quả thử mật khẩu sai.** Ứng dụng báo chưa mở được kho và vẫn hiển thị trạng thái khóa. | [KT03](../testing/screenshots/KT03-wrong-password.png) |
| Hình 4.B | **Kết quả công bố PDF đã ký.** Ứng dụng thông báo đã lưu tệp sau khi ứng viên đạt cả hai phép xác minh. | [KT04](../testing/screenshots/KT04-signed.png) |
| Hình 4.C | **Xác minh tệp đã ký với cặp khóa tương ứng.** Màn hình cho thấy kết quả chấp nhận và nguồn của cặp khóa công khai đã chọn. | [KT05](../testing/screenshots/KT05-valid.png) |
| Hình 4.D | **Xác minh tệp có nội dung được sửa sau khi ký.** Hai vùng chứa vẫn tồn tại, song tài liệu bị từ chối sau thay đổi trong phần nội dung được bảo vệ. | [KT06](../testing/screenshots/KT06-tampered.png) |

Các hình kiểm thử là ảnh màn hình cửa sổ ứng dụng thật từ ca tự động hóa. Khi đưa vào Word, giữ tỉ lệ gốc và đánh số theo thứ tự xuất hiện của bản luận văn. [Ảnh phụ trợ](../testing/screenshots/) · [Bảng kết quả](../testing/test-cases.md)
