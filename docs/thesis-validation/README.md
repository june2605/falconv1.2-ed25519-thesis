# Hồ sơ kiểm chứng luận văn HybridSign

Hồ sơ tổng hợp kết quả chức năng và nội dung đưa vào luận văn về mô hình Ed25519 rồi Falcon-512. Phiên kiểm tra ngày 03-12-2026 dùng ứng dụng portable HybridSign 0.1.0-rc1 trên Windows và bộ kiểm thử hồi quy hiện hành. Phần hiệu năng dùng bộ số liệu ba môi trường đã nghiệm thu. [Nghiệm thu RC1](../phase5-6b-release-acceptance.md) · [Kết quả thực nghiệm chính](../phase5-5c-cross-platform-main.md)

## Kết quả và bằng chứng

- **KT01-KT12.** 12 ca đạt. KT01-KT09 và KT12 dùng EXE RC1 và hộp thoại Windows. KT10-KT11 trộn từng khóa công khai để quan sát kết quả mật mã. Ảnh chụp gồm 11 màn hình thật ở 1 584 × 992 điểm ảnh. [Bảng ca thử](testing/test-cases.md) · [Quy trình desktop](testing/desktop-results.md) · [Ảnh](testing/screenshots/)
- **Hồi quy nguồn và build.** Từng lượt pytest, Playwright, TypeScript và Vite có số đếm và thời gian riêng. Báo cáo ghi cả lỗi thu thập ban đầu, lần hết hạn focus trong hộp thoại và các lượt xác nhận. [Kết quả tự động](testing/automated-results.md) · [Bản ghi định lượng](testing/results.json)
- **Thông điệp ký và PDF.** Báo cáo nêu chính xác hai ByteRange, đầu ra SHAKE256 64 byte và điều kiện AND, có đối chứng thay chữ ký Ed25519 và đánh giá hai lớp riêng. Ba PDF ký được, xác minh được và có 5/5 cặp trang render cùng điểm ảnh. [Phạm vi byte và phép xác minh](testing/component-verification.md) · [Đối chiếu PDF](testing/pdf-compatibility.md)
- **Đồ họa.** Bốn sơ đồ tiếng Việt cho quy trình ký, quy trình xác minh, phạm vi byte và kiến trúc desktop. [SVG chỉnh sửa](diagrams/editable/) · [PNG độ phân giải cao](diagrams/exported/) · [Chú thích](thesis-integration/figure-captions-vi.md)

## Tài liệu học thuật

- [Đối chiếu FALCON/eSign và đóng góp luận văn](research/inherited-vs-new-contributions.md)
- [So sánh Ed25519, Falcon-512 và chữ ký lai](research/algorithm-comparison-vi.md)
- [Rà soát nội dung khoa học](research/scientific-review.md) và [danh mục nguồn đã kiểm chứng](research/verified-references.md)
- Các đoạn Word-ready cho [Chương 1](thesis-integration/chapter-1-contributions-vi.md), [Chương 3](thesis-integration/chapter-3-signature-model-vi.md), [Chương 4](thesis-integration/chapter-4-testing-vi.md) và [Chương 5](thesis-integration/chapter-5-discussion-vi.md)
- [Hướng dẫn chèn vào bản Word](thesis-integration/integration-guide.md)

## Bảo toàn hiện vật

| Nhóm | Đối chiếu SHA-256 |
| --- | ---: |
| Inventory RC1 và payload portable RC1 | 16/16 và 138/138 |
| Baseline và ảnh QA lịch sử | 37/37 và 49/49 |
| Hiện vật phát hành cũ và payload của chúng | 3/3 và 138/138 |
| Benchmark kế thừa | 15/15 |
| Tệp pilot/C8 và tệp chiến dịch chính | 96/96 và 179/179 |
| Blob Git của nguồn đo đã chốt | 14/14 |
| Hai ca tương thích chữ ký kế thừa | 2/2 |

Mã băm gói portable RC1 là `313a7ad56fbb1ef61ce43631df1becad7abf32c764b2191e367f889e36d0cdfb`. Mã băm Setup RC1 là `6c7094d2ef9432674368df5f13552d96e4099e9f97343ee0a25f2fd46d888090`. Không chạy chiến dịch đo mới. Các hiện vật, nguồn mật mã và định dạng được giữ nguyên. Báo cáo JSON lưu kết quả đối chiếu và băm các ảnh/sơ đồ đã công bố. [Bản ghi SHA-256](testing/results.json) · [Danh mục hiện vật đã nghiệm thu](../phase5-6b-release-acceptance.md#sha-256-và-kiểm-kê)

## Phạm vi còn mở

Bản Word tìm được có phần Giới thiệu. Việc chèn vào bản năm chương sẽ thực hiện sau khi có bản đầy đủ. Báo cáo sinh viên gốc và bài báo dành cho mục [1] cần tác giả cung cấp. Kiểm tra Windows sạch và diễn tập thủ công tại máy đích chưa chạy. Bằng chứng hiện tại giới hạn ở hành vi và môi trường đã thử. Danh tính, thời gian ký tin cậy, chứng minh an toàn tổ hợp và tương thích PAdES/CMS cần căn cứ riêng. [Vị trí chèn](thesis-integration/integration-guide.md) · [Phạm vi nghiệm thu](testing/desktop-results.md#kiểm-tra-do-người-vận-hành) · [Kiểm toán biên toàn vẹn](../phase5-1a-signature-integrity-audit.md)
