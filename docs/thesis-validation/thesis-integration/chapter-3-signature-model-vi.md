# Thiết kế chữ ký hai lớp và triển khai cục bộ

## Cơ sở toán học

Ed25519 là một lược đồ EdDSA trên edwards25519, định nghĩa trên trường có p = 2^255 - 19. Gọi B là điểm cơ sở, L là bậc nhóm con chính, a là vô hướng bí mật và A = [a]B là khóa công khai được mã hóa. Với thông điệp M, thuật toán lấy vô hướng r từ SHA-512 của tiền tố bí mật ghép với M, giảm modulo L. Đặt R = [r]B, k = SHA-512(enc(R) || enc(A) || M) mod L và S = (r + k·a) mod L. Chữ ký lưu enc(R) và enc(S), tổng cộng 64 byte. Bộ xác minh giải mã khóa và chữ ký, kiểm tra giới hạn của S và quan hệ nhóm. RFC 8032 nêu phương trình có hệ số 8 và chấp nhận kiểm tra trực tiếp [S]B = R + [k]A như điều kiện đủ. [3]

Falcon-512 dùng mạng NTRU với n = 512 và q = 12 289. Trong vành đa thức modulo x^n + 1, một cặp đa thức ngắn f, g cùng nghiệm của phương trình NTRU tạo cơ sở bí mật. Khóa công khai có dạng h = g/f mod q. Khi ký, Falcon băm thông điệp cùng nonce ra một điểm c, sau đó dùng lấy mẫu Fourier nhanh với cơ sở bí mật để tìm véc-tơ ngắn. Phép xác minh dựng lại một thành phần của véc-tơ và kiểm tra quan hệ s_1 + s_2·h = c modulo q cùng giới hạn chuẩn. Đặc tả v1.2 là căn cứ lý thuyết. Bản chạy dùng Falcon-512 của PQClean qua pqcrypto 0.3.4. [4]

## Hai thông điệp ký

Gọi P là dãy byte PDF nguồn, E là dãy byte sau khi hoàn tất vùng chứa Ed25519 và F là dãy byte sau khi hoàn tất vùng chứa Falcon-512. Ký hiệu || là phép ghép dãy byte. Mỗi `ByteRange` có dạng `(0, g0, g1, e-g1)` trong đó e là điểm cuối loại trừ của vùng chứa tương ứng. Khoảng `[g0, g1)` bắt đầu tại dòng SigLength, gồm Contents và kết thúc trước dấu đóng. Hai đoạn được bảo vệ nằm ở đầu và đuôi khoảng đó.

```text
E = P || C_E
F = E || C_F

M_E = E[0:g0_E] || E[g1_E:e_E]
M_F = SHAKE256(F[0:g0_F] || F[g1_F:e_F], 512 bit)
```

Khi ký, trường chứa chữ ký của mỗi lớp còn là chỗ dành sẵn. Những trường này nằm ngoài thông điệp của chính lớp đó, nên việc điền chữ ký và số ký tự hex hữu ích không đổi thông điệp. Ed25519 nhận `M_E` là dãy byte ghép. SHA-512 thuộc xử lý bên trong thuật toán Ed25519. Falcon-512 nhận `M_F` dài 64 byte do ứng dụng tính bằng SHAKE256. Byte đầu của vùng chứa Falcon đứng ngay sau E, nên đoạn `F[0:g0_F]` bao phủ cả E, kể cả chữ ký Ed25519 và phần đệm. [3]-[5]

Trong ví dụ PDF nguồn 742 byte, E dài 1 136 byte, F dài 5 368 byte. Ed25519 bao phủ `[0, 824)` và `[1115, 1136)`. Falcon bao phủ `[0, 1217)` và `[5348, 5368)` trước tiền băm. Các offset minh họa cấu hình mặc định trên mẫu đã đo. Trên tài liệu khác, chúng được tính theo số byte của tài liệu và vị trí vùng chứa.

## Kiểm tra và công bố

Bộ xác minh yêu cầu đúng một vùng chứa Ed25519, tiếp ngay bởi một vùng chứa Falcon-512 và kết thúc đúng tại EOF. Hai cặp đoạn có giới hạn đúng, bắt đầu ở byte 0, phủ đúng tới mốc cuối và bỏ đúng khoảng lưu chữ ký. Bộ phân tích kiểm tra thứ tự, dấu vùng chứa, biểu diễn số và hex, độ dài chữ ký và đệm ASCII `0`. Khi cấu trúc hợp lệ, hệ thống xác minh Ed25519 và Falcon-512 theo hai khóa công khai. Điều kiện chấp nhận là cấu trúc đúng và **cả hai** phép xác minh đạt. Khi cấu trúc sai, phép kiểm mật mã của cả hai lớp chưa chạy.

Ứng dụng chụp dãy byte nguồn và tạo ứng viên ở vị trí tạm. Ứng viên được ghi, đồng bộ, đóng, rồi được xác minh trên đĩa trước khi thay thế nguyên tử tệp đích. Kiểm tra khóa và đường dẫn giúp tránh ghi vào nguồn hoặc vào kho đang sử dụng. Các vùng chứa trong nguyên mẫu là định dạng riêng. Việc render trang và việc công nhận chữ ký PAdES/CMS được đánh giá theo những tiêu chí khác nhau. [9]-[11]

## Kiến trúc và lưu khóa

Giao diện React chạy trong WebView2 của ứng dụng Windows. Hộp thoại Windows chọn tệp và nhận mật khẩu. Phần Python xử lý kho khóa, chụp PDF, gọi thư viện mật mã và công bố đầu ra. Luồng ký sử dụng khóa riêng đã mở trong tiến trình cục bộ. Giao diện hiển thị trạng thái, kết quả và thông tin khóa công khai.

Kho mã hóa dùng Argon2id với muối ngẫu nhiên để dẫn xuất khóa AES dài 32 byte. Cấu hình dùng 64 MiB, ba vòng và bốn làn. AES-256-GCM mã hóa phần chứa khóa riêng, xác thực phần đầu làm dữ liệu liên kết, với nonce ngẫu nhiên dài 12 byte. Khi mở kho thành công, ứng dụng kiểm tra tương ứng khóa riêng và khóa công khai. Hybrid Key ID dùng để đối chiếu hai khóa công khai. Ràng buộc danh tính người ký và thời gian ký tin cậy cần nguồn xác thực riêng. [6]-[8]
