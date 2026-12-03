# So sánh Ed25519, Falcon-512 và chữ ký lai

Hai phương pháp đơn lớp trong bảng là đối chứng nghiên cứu trên cùng PDF và chính sách tự xác minh trước xuất. Bảng sử dụng chiến dịch chính trên ba môi trường, tách khỏi dữ liệu lịch sử và thực nghiệm Windows cục bộ. Ký hiệu [3], [4], [8] dùng theo [danh mục khoa học](verified-references.md).

| Thuộc tính | Ed25519 | Falcon-512 | Ed25519 rồi Falcon-512 |
| --- | --- | --- | --- |
| Cơ sở toán học | EdDSA trên edwards25519, sơ đồ chữ ký kiểu Schnorr. | Hash-and-sign trên mạng NTRU, dùng lấy mẫu Fourier nhanh để tạo véc-tơ ngắn. | Hai phép ký nối tiếp, với thông điệp lớp sau bao phủ cả vùng chứa lớp trước. |
| Giả thiết an toàn | Độ khó logarit rời rạc trên đường cong elliptic và các điều kiện của lược đồ [3]. | Độ khó tìm véc-tơ ngắn thỏa phương trình trong cấu trúc NTRU, liên quan bài toán SIS trên mạng có cấu trúc, cùng giả thiết hàm băm và phân bố mẫu [4]. | Chính sách chấp nhận đồng thời cả hai chữ ký. Cần xét giả thiết từng lớp, liên kết thông điệp, ràng buộc cặp khóa và mô hình đối thủ [8]. |
| Khía cạnh hậu lượng tử | Máy lượng tử đủ năng lực chạy Shor có thể giải logarit rời rạc. | Thành phần được thiết kế cho hậu lượng tử. An toàn dựa trên hiểu biết hiện tại về bài toán và triển khai. | Cung cấp hai họ giả thiết trong quá trình chuyển đổi. Mức an toàn của tổ hợp cần phân tích riêng. |
| Khóa công khai gốc | 32 byte. | 897 byte với binding được đo. | 929 byte nếu cộng hai khóa gốc, chưa gồm định danh và siêu dữ liệu. |
| Chữ ký gốc trong mẫu đo | 64 byte cố định. | 649-661 byte trong nhánh PDF đơn lớp. Binding nhận tối đa 752 byte, chữ ký độ dài biến thiên. | 64 byte Ed25519 cộng 649-662 byte Falcon trong nhánh lai, tức 713-726 byte trước khung và hex. |
| Tăng kích thước PDF | 394 byte. | 4 232 byte. | 4 626 byte với khuôn mặc định. |
| Quản lý khóa | Một cặp khóa. Việc bảo vệ và xác nhận nguồn khóa vẫn cần quy trình ứng dụng. | Một cặp khóa, kích thước lưu lớn hơn Ed25519 và yêu cầu tương thích profile triển khai. | Hai cặp được quản lý như một đơn vị, cần đối chiếu ID của cả cặp và bảo vệ kho chứa hai khóa riêng. |
| Ưu điểm | Ký nhanh trong phép đo thuật toán, khóa và chữ ký gọn. | Xác minh thuật toán nhanh trong điều kiện đo, có cơ sở hậu lượng tử. | Kiểm tra đồng thời hai lớp và ràng buộc lớp sau với vùng chứa lớp trước. |
| Hạn chế | Giả thiết cổ điển chịu tác động của thuật toán lượng tử. | Sinh khóa và ký có lấy mẫu phức tạp. Cần xem xét triển khai số học, kênh kề, ngẫu nhiên và định dạng. | Chi phí tệp và triển khai cao hơn, hai khóa dùng chung ranh giới thiết bị và tiến trình. |
| Hoàn cảnh sử dụng | Đối chứng truyền thống hoặc hệ thống có giao thức và quản lý khóa Ed25519 phù hợp. | Đối chứng hậu lượng tử hoặc nghiên cứu hệ thống nhạy với thời gian xác minh và kích thước khóa. | Đánh giá chuyển đổi mật mã và kiểm chứng kiến trúc ký lai trong nguyên mẫu PDF. |

Kích thước gốc là độ dài sau giải mã hex. Phần tăng tệp gồm chỗ dành sẵn, đệm ASCII, dấu vùng chứa và siêu dữ liệu. Trong ứng dụng, ô Contents dành 256 và 4 096 ký tự hex cho hai lớp. [Số liệu kích thước đã đối chiếu](../../tables/phase5-5d-pdf-vi.md#kích-thước-đầu-ra) · [Thông số bản triển khai](../../falcon-implementation-provenance.md)

## Thời gian ở biên lời gọi thuật toán

Trung vị trên thông điệp 64 byte, đơn vị µs, n = 90 mỗi ô. Sinh khóa đo riêng. Báo cáo chiến dịch còn có thông điệp 1 024 byte. Không có lời gọi thuật toán lai độc lập trong phép đo này. [Nguồn số liệu](../../thesis-chapter-experiments-vi.md#45-so-sánh-ở-mức-thuật-toán)

| Môi trường | Ký Ed25519 | Ký Falcon-512 | Xác minh Ed25519 | Xác minh Falcon-512 |
| --- | ---: | ---: | ---: | ---: |
| Windows Server 2022 | 45,150 | 5 067,100 | 119,050 | 58,700 |
| Ubuntu 24.04 | 24,662 | 3 326,833 | 46,918 | 42,305 |
| macOS Intel | 85,596 | 3 837,349 | 152,971 | 53,270 |

Phép ký Falcon dùng lấy mẫu với cửa sập. Phép xác minh thực hiện phép băm ra điểm, tính đa thức và kiểm tra chuẩn véc-tơ, nên không lặp bước lấy mẫu của người ký. Ed25519 xác minh bằng toán tử trên đường cong và các phép băm. Cấu trúc này giải thích vì sao Falcon có thể xác minh nhanh trong một số hồ sơ thư viện và đầu vào. Chênh lệch đo được còn gồm triển khai native và biên Python.

## Thời gian PDF và so sánh ghép cặp

Trung vị ms trên PDF 10 MiB. Mỗi ô có 90 quan sát trên ba phiên. Ký và xuất gồm tạo, ghi, đồng bộ, xác minh ứng viên và công bố. Xác minh độc lập bắt đầu từ tệp đã xuất. [Bảng quy trình PDF](../../thesis-chapter-experiments-vi.md#47-kết-quả-trên-ba-môi-trường)

| Môi trường | Ký và xuất Ed25519 / Falcon / lai | Xác minh Ed25519 / Falcon / lai |
| --- | --- | --- |
| Windows | 161,742 / 123,137 / 253,525 | 50,621 / 40,687 / 80,014 |
| Ubuntu | 177,479 / 139,317 / 253,174 | 56,858 / 42,671 / 84,636 |
| macOS Intel | 616,014 / 122,419 / 727,286 | 202,366 / 40,751 / 229,707 |

Mỗi dòng dưới có 90 cặp cùng môi trường, phiên, khối, đầu vào và thao tác. Tính hiệu và tỷ số trong từng cặp rồi lấy trung vị. Giá trị trong ngoặc là IQR của hiệu, đơn vị ms. [Bảng ghép cặp đầy đủ](../../tables/phase5-5d-pdf-vi.md#so-sánh-ghép-cặp)

| Môi trường | Thao tác | Lai trừ Ed25519 | Lai trừ Falcon | Lai chia Ed25519 | Lai chia Falcon |
| --- | --- | ---: | ---: | ---: | ---: |
| Windows | Ký và xuất | 90,438 (6,918) | 129,408 (8,958) | 1,559 | 2,049 |
| Ubuntu | Ký và xuất | 69,798 (11,070) | 107,714 (9,888) | 1,407 | 1,810 |
| macOS Intel | Ký và xuất | 103,296 (89,294) | 599,062 (144,882) | 1,163 | 5,856 |
| Windows | Xác minh | 29,022 (3,686) | 39,070 (3,155) | 1,574 | 1,972 |
| Ubuntu | Xác minh | 27,564 (2,852) | 41,553 (1,880) | 1,481 | 1,973 |
| macOS Intel | Xác minh | 28,821 (23,683) | 187,122 (31,987) | 1,152 | 5,562 |

Hai lớp tăng số lần tạo thông điệp, thao tác mật mã, xử lý vùng chứa và xác minh ứng viên. Tác vụ PDF còn chịu chi phí đọc, ghi và đồng bộ. Falcon nhận 64 byte sau tiền băm ở lớp PDF, nhưng SHAKE256 vẫn phải xử lý toàn bộ vùng phủ. Ed25519 xử lý dãy byte ghép trực tiếp. Vì vậy thứ tự hiệu năng ở mức thuật toán có thể đổi ở mức PDF và theo kích thước. Các máy runner macOS Intel khác phần cứng, ảnh hệ thống và wheel native so với hai nhóm còn lại. Độ trễ quan sát được thuộc cấu hình thực thi đã đo, chưa cô lập được ảnh hưởng riêng của hệ điều hành.

Kết quả xác minh hai lớp chứng minh hành vi của nguyên mẫu đối với ca đã kiểm tra. Khả năng chống giả mạo, chống tách chữ ký, lỗi dùng chung khóa và ảnh hưởng của tiến trình bị xâm nhập là những câu hỏi cần mô hình an toàn và bằng chứng riêng [8].
