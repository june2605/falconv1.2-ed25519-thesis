# Tài liệu tham khảo khoa học đã đối chiếu

Giữ nguyên hai vị trí đầu theo yêu cầu của bản luận văn. Chỉ hoàn chỉnh mục trích dẫn khi đối chiếu được tài liệu gốc. Số trong các đoạn chèn mới dùng danh mục dưới đây.

| Số | Tài liệu và phạm vi sử dụng |
| --- | --- |
| [1] | Dành cho bài báo do tác giả cung cấp. Chờ tên, tác giả và thông tin xuất bản từ bản bài báo. |
| [2] | Báo cáo nghiên cứu sinh viên gốc, tên được cung cấp là “So do chu ki so hau luong tu Falcon”. Chưa tìm thấy bản báo cáo trong các vị trí đã rà. Chờ đối chiếu tên chính thức, tác giả, năm và nơi lưu. |
| [3] | S. Josefsson và I. Liusvaara, “Edwards-Curve Digital Signature Algorithm (EdDSA),” RFC 8032, 2017, mục 5.1 và 8.5. Cơ sở, phép ký/xác minh và kích thước của Ed25519. [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032.html) |
| [4] | P.-A. Fouque và cộng sự, “Falcon: Fast-Fourier Lattice-based Compact Signatures over NTRU,” Specification v1.2, 2020. Các mục 3.8-3.11 về NTRU, lấy mẫu, ký và xác minh. [Đặc tả Falcon](https://falcon-sign.info/falcon.pdf) |
| [5] | National Institute of Standards and Technology, “SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions,” FIPS PUB 202, 2015. SHAKE256 và độ dài đầu ra do bên gọi chọn. [FIPS 202](https://csrc.nist.gov/pubs/fips/202/final) |
| [6] | A. Biryukov, D. Dinu, D. Khovratovich và S. Josefsson, “Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work Applications,” RFC 9106, 2021. Argon2id và tham số dẫn xuất khóa. [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106.html) |
| [7] | National Institute of Standards and Technology, “Recommendation for Block Cipher Modes of Operation: Galois/Counter Mode (GCM) and GMAC,” SP 800-38D, 2007. Điều kiện sử dụng nonce, AAD và thẻ xác thực của GCM. [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) |
| [8] | N. Bindel, B. Hale, D. Connolly và F. Driscoll, “Hybrid Signature Spectrums,” RFC 9955, 2026. Mục tiêu thiết kế, khả năng chống tách và mô hình an toàn của chữ ký lai. [RFC 9955](https://www.rfc-editor.org/rfc/rfc9955.html) |
| [9] | International Organization for Standardization, *Document management - Portable document format - Part 2: PDF 2.0*, ISO 32000-2:2020, 2020. Định danh chuẩn PDF và bối cảnh chữ ký PDF. [Mục lục chuẩn ISO](https://www.iso.org/standard/75839.html) |
| [10] | ETSI, “Electronic Signatures and Trust Infrastructures (ESI) - PAdES digital signatures - Part 1: Building blocks and PAdES baseline signatures,” ETSI EN 319 142-1 V1.3.1, 2026, mục 4.1. Quy tắc `ByteRange` và `Contents` trong profile PAdES. [ETSI EN 319 142-1](https://www.etsi.org/deliver/etsi_en/319100_319199/31914201/01.03.01_60/en_31914201v010301p.pdf) |
| [11] | R. Housley, “Cryptographic Message Syntax (CMS),” RFC 5652, 2009. Cấu trúc đối tượng `SignedData` trong CMS. [RFC 5652](https://www.rfc-editor.org/rfc/rfc5652.html) |
| [12] | R. J. Hyndman và Y. Fan, “Sample quantiles in statistical packages,” *The American Statistician*, vol. 50, no. 4, pp. 361-365, 1996. doi: 10.1080/00031305.1996.10473566. Định nghĩa phương pháp phân vị. [Bài báo của tác giả](https://robjhyndman.com/publications/quantiles/) |
| [13] | National Institute of Standards and Technology, *Transition to Post-Quantum Cryptography Standards*, NIST IR 8547, 2026, mục 2.1.1. Bối cảnh chuẩn hóa thuật toán chữ ký hậu lượng tử và tài liệu kế hoạch chuyển đổi. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) |

NIST dùng tên FN-DSA cho thuật toán dựa trên FALCON trong FIPS 206. Trang chương trình PQC và NIST IR 8547 ghi FIPS 206 đang được phát triển. Dùng tên **Falcon-512** khi nói về thuật toán đang chạy trong nguyên mẫu. Đặc tả Falcon v1.2 dùng cho phần lý thuyết. Bộ thư viện đã thử là `pqcrypto` 0.3.4, binding `falcon_512` của PQClean clean. [Trạng thái PQC của NIST](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography/Post_Quantum_Cryptography-Standardization) · [Giới thiệu FN-DSA của NIST](https://csrc.nist.gov/presentations/2025/fips-206-fn-dsa-falcon) · [Căn cứ truy nguyên triển khai](../../falcon-implementation-provenance.md)

Bản luận văn dùng danh mục khoa học trên. Mã nguồn, báo cáo kiểm thử, bản ghi Git và hướng dẫn tái tạo là phụ lục kỹ thuật để đối chiếu. Mẫu trình bày của trường cũng dùng cho dàn trang.
