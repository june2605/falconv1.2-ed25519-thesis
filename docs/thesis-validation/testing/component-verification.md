# Xác minh chữ ký theo từng thành phần

## Thông điệp và phạm vi được bảo vệ

Gọi `P` là PDF nguồn, `E` là dãy byte sau khi điền xong chữ ký Ed25519 và `F` là PDF cuối cùng. Các khoảng dưới đây có điểm cuối loại trừ. `ByteRange` gồm hai cặp offset và độ dài. Hai đoạn nằm ở hai phía của khoảng lưu chữ ký.

| Lớp | `ByteRange` của mẫu | Khoảng bỏ qua | Thông điệp đầu vào |
| --- | --- | --- | --- |
| Ed25519 | `(0, 824, 1115, 21)` | `[824, 1115)` | `E[0:824] || E[1115:1136]`, tức 845 byte |
| Falcon-512 | `(0, 1217, 5348, 20)` | `[1217, 5348)` | `SHAKE256(F[0:1217] || F[5348:5368]).digest(64)`, từ 1 237 byte sang 64 byte |

`P` dài 742 byte. `E` kết thúc tại offset 1136, cũng là đầu vùng chứa Falcon. `F` kết thúc tại offset 5368. Chữ ký native quan sát được dài 64 byte ở Ed25519 và 652 byte ở Falcon-512. `SigLength` đếm số ký tự hex hữu ích, gấp đôi độ dài chữ ký native. Dấu `||` là phép ghép byte. `compute_sha512_digest_for_byte_range()` trả về chính dãy byte ghép. SHA-512 của Ed25519 nằm trong thư viện ký. `compute_shake256_digest_for_byte_range()` tính tiền băm SHAKE256 ở cấp ứng dụng và có nhánh đưa phần dư vào đầu vào băm. Trình phân tích cặp chữ ký buộc vùng chứa Falcon kết thúc đúng tại cuối tệp, nên phần dư rỗng trên đường xác minh hợp lệ. [Tạo ứng viên](../../../sign.py) · [Lập và kiểm tra ByteRange](../../../utils.py) · [Đường xác minh](../../../verify.py)

Khoảng bị loại của mỗi lớp chứa `SigLength`, trường `Contents`, các dấu phân cách tương ứng và đệm. Nó bắt đầu ở đầu dòng `SigLength` và kết thúc ngay trước dấu đóng vùng chứa. Dòng `ByteRange` và dấu cuối vùng chứa ở bên ngoài khoảng loại trừ. Vùng chứa Ed25519 hoàn chỉnh, kể cả khoảng loại trừ của chính nó, nằm trong đoạn đầu của thông điệp Falcon. Với khoảng của Falcon, trình phân tích yêu cầu độ dài hợp lệ, hex chữ thường, đệm ASCII `0` và bố cục chuẩn. Byte chữ ký hữu ích được giải mã rồi đưa vào phép xác minh Falcon. Thí nghiệm này kiểm tra các trường hợp cụ thể; khả năng có nhiều biểu diễn native cùng được chấp nhận cần được nghiên cứu riêng. [Sơ đồ phạm vi](../diagrams/exported/03-pham-vi-byte.png) · [Kiểm toán biên toàn vẹn](../../phase5-1a-signature-integrity-audit.md)

## Bảng chân trị thực nghiệm

Probe giữ nguyên PDF đã ký và lần lượt chọn khóa công khai tương ứng hoặc lấy từ một cặp độc lập. Probe tính riêng thông điệp từ hai đoạn byte, xác minh trực tiếp bằng PyNaCl và pqcrypto, rồi đối chiếu thứ tự gọi và kết quả quan sát ở `verify_bytes()`. Lời gọi quan sát chuyển nguyên vẹn khóa, thông điệp và chữ ký xuống thư viện thực. Probe chỉ đọc phần công khai của kho và không cần mật khẩu. [Probe thành phần](component_probe.py) · [Kết quả máy đọc được](results.json)

| Điều kiện | Cấu trúc | Ed25519 | Falcon-512 | Kết quả lai |
| --- | --- | --- | --- | --- |
| Hai khóa tương ứng | Đạt | Đúng | Đúng | Chấp nhận |
| KT10, khóa Falcon không tương ứng | Đạt | Đúng | Sai | Từ chối |
| KT11, khóa Ed25519 không tương ứng | Đạt | Sai | Đúng | Từ chối |
| Hai khóa không tương ứng | Đạt | Sai | Sai | Từ chối |
| PDF thiếu cặp vùng chứa | `pair.markers` | Chưa gọi | Chưa gọi | Từ chối |

Trong bốn hàng cấu trúc đạt, trình xác minh chạy Ed25519 rồi Falcon-512. Falcon vẫn được gọi khi khóa Ed25519 sai. Với PDF thiếu cặp vùng chứa, bộ phân tích dừng luồng trước cả hai phép mật mã. Điều kiện chấp nhận là `StructureOK ∧ Ed25519OK ∧ Falcon512OK`.

## Đối chứng liên kết hai lớp

Trên bản sao trong bộ nhớ, probe thay đúng một ký tự hex thuộc chữ ký Ed25519 tại offset 857. Độ dài, hai vùng chứa, `ByteRange` và chữ ký Falcon vẫn đọc được. Dãy byte đưa vào Ed25519 giữ nguyên, trong khi chữ ký đem xác minh Ed25519 đã đổi. Tiền băm 64 byte đưa vào Falcon đổi, dù chữ ký Falcon quan sát từ tệp vẫn giữ nguyên. Hai phép mật mã đều bác bỏ thay đổi. Đây là đối chứng thực nghiệm cho việc Falcon bảo vệ vùng chứa Ed25519 hoàn chỉnh. [Dữ liệu quan sát](results.json)
