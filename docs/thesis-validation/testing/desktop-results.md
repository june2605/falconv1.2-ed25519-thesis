# Nghiệm thu chức năng trên EXE RC1

## Bản chạy và kết quả

Kiểm tra ngày 03-12-2026 trên Windows 11 Pro 25H2 x64, build 26200.9974. Máy có WebView2 158.0.4370.45. Dùng bản sao riêng của gói portable đã nghiệm thu với EXE mang SHA-256 `3df62547f4645283038ea49763a9324674bcbbba77a4f5594a5da11b1d8cce0a`. Thanh tiêu đề hiện `HybridSign 0.1.0`. EXE được nhận diện qua băm và manifest của RC1. Nhóm xác minh toàn vẹn đối chiếu cả 138 tệp payload, 16 mục inventory và SHA-256 của gói portable và Setup. [Bản nghiệm thu và checksum](../../phase5-6b-release-acceptance.md#sha-256-và-kiểm-kê) · [Các kiểm tra toàn vẹn](../README.md#bảo-toàn-hiện-vật)

Phiên hoàn chỉnh tạo kho, mở khóa, chọn PDF và lưu kết quả qua Windows UI Automation kết hợp thao tác chuột và bàn phím trên desktop đầu vào riêng. Hộp thoại mật khẩu dùng trường che nội dung. Mỗi lượt dùng PDF mẫu, kho và mật khẩu ngẫu nhiên riêng. Đọc định dạng kho và mở xác thực diễn ra trong probe, chỉ ghi trạng thái, độ dài và phép đối chiếu. Phần mật mã không chạy qua mô phỏng trình duyệt. [Probe điều khiển các ca chức năng](desktop_probe.py)

- **10/10 ca qua EXE**, gồm KT01-KT09 và KT12. Trong KT12, cả ba PDF xuất qua ứng dụng và xác minh độc lập đạt. Sau đó bộ đọc Windows xác nhận 5/5 cặp ảnh trang giống nhau. [Kết quả PDF](pdf-compatibility.md)
- **2/2 ca bổ sung ở lớp mật mã**, KT10 và KT11. Probe thực thi cả hai lời gọi kiểm tra chữ ký trên cùng PDF từ KT04. [Bảng chân trị](component-verification.md)
- **11 ảnh** thật, giao diện sáng, kích thước 1 584 × 992. Bản công bố sao chép nguyên byte sau khi xem từng ảnh. Ảnh hiện tên fixture và một số Hybrid Key ID công khai dùng thử. [Dashboard](screenshots/dashboard.png) · [Danh mục ảnh theo ca](test-cases.md)

## Các lượt chưa hoàn tất và xử lý probe

Các lượt trước phiên hoàn chỉnh được giữ trong hồ sơ để thấy rõ giới hạn của phép thử GUI. Bản RC1, mã ký và bộ test sản phẩm giữ nguyên.

| Lượt | Điểm dừng quan sát |
| --- | --- |
| 1 | Probe tìm nút `Hide full ID` ở màn hình kho, trong khi màn hình đó dùng điều khiển khác. Probe sửa để đối chiếu chuỗi Hybrid Key ID đầy đủ sau khi mở giá trị bằng điều khiển phù hợp. |
| 2, 3, 5, 6 | Có lượt nhấn/Invoke mà probe hết thời hạn chờ kho đổi sang trạng thái khóa. Ảnh chẩn đoán của lượt 5 cho thấy UI vẫn ở `Unlocked`. Không có trace dispatch để phân biệt tác động của con trỏ, focus hoặc yêu cầu khóa chưa được xử lý. |
| 4 | Đã qua KT01-KT03. Trong thao tác mở kho tiếp theo, cửa sổ Open vừa đóng khi UIA đọc tên, gây `ElementNotAvailableException`. Đóng EXE trong đường dọn dẹp hết hạn khi hộp thoại mật khẩu còn mở. Chỉ tiến trình EXE thử nghiệm của lượt này được dừng. |
| 7 | Test fixture nhập hàm sinh khóa từ sai mô-đun. Chỉnh các import của probe trước khi chạy lại. |
| 8 | UIA không xác nhận `HasKeyboardFocus` sau `SetFocus()` trên nút khóa. Probe quay lại thao tác chuột và chờ trạng thái ứng dụng. |
| 9 | Exit 0, chạy hết 10 ca RC1. Xuất JSON theo từng ca và đóng bình thường. KT07 đọc khóa B qua hộp thoại chọn kho. KT08 kiểm tra khóa, chặn ký và mở lại đúng kho sau khi khởi động tiến trình mới. |

Bản probe cuối đọc lại snapshot UIA khi điều khiển native biến mất giữa lần đọc. Thao tác khóa chờ kho ở trạng thái mở và rảnh, xác nhận trạng thái khóa qua nút và nhãn, đồng thời giới hạn tối đa một lần nhấn lại nếu kho vẫn được hiển thị đang mở và rảnh. Ca sai khóa chọn tệp kho chứa cặp công khai độc lập qua đường đọc được ứng dụng hỗ trợ. Điều kiện chấp nhận của các ca vẫn được kiểm tra sau thao tác. Lỗi focus trong pytest được thống kê riêng với luồng ứng dụng từ mã nguồn. [Hồi quy tự động](automated-results.md)

## Hồ sơ chạy

Hồ sơ máy này nằm ở `%LOCALAPPDATA%/HybridSignResearch/thesis-validation/validation-42e9fffa`. `native-attempt-9/desktop-cases.jsonl`, `native.log`, `component-results.json`, `pdf-readability.json` và thư mục `render-comparison/` là kết quả nguồn cho các bảng. Các PDF, kho sinh thử và log nguyên bản nằm ngoài Git. [Trích số liệu đã lọc](results.json)

Để chạy lại, dùng thư mục mới có bản sao riêng của `portable/HybridSign` từ hồ sơ RC1 đã duyệt. `$driver` là `native-acceptance-driver/tests/portable_probe.py` với SHA-256 `80e9c8cd9d80a2bce277a876c33a60861b60f1898b9b64f8ec0d59c9524b43c5`. `$launcher` là `run-private-desktop.py` trong cùng hồ sơ. Trình chạy cần phiên Windows có desktop tương tác. Tạo trước `$screenshots` rỗng dưới thư mục chạy. Đường dẫn `$documents` chưa tồn tại. Mọi đối số đường dẫn trong probe dùng giá trị tuyệt đối.

```powershell
& $python -X utf8 -B $launcher $runDirectory $nativeLog 720 $python -X utf8 -B $probe $driver $bundle $documents $screenshots
& $python -X utf8 -B docs/thesis-validation/testing/component_probe.py `
  (Join-Path $documents 'signed-sample.pdf') (Join-Path $documents 'sample.pdf') `
  (Join-Path $documents 'vault-a.hvault') (Join-Path $documents 'vault-b.hvault')
& $python -X utf8 -B docs/thesis-validation/testing/pdf_readability_probe.py $documents $newRenderDirectory
```

## Kiểm tra do người vận hành

| Hạng mục | Trạng thái | Trình tự |
| --- | --- | --- |
| Diễn tập thủ công trên máy bảo vệ | NOT RUN | Chạy EXE đã đối chiếu băm, tạo kho dùng thử và mở kho, ký PDF mẫu ra tên mới, xác minh với cùng kho rồi xác minh bản sửa nội dung. Xác nhận hộp thoại, hai trạng thái kết quả và khả năng mở các trang trước khi trình bày. |
| Máy hoặc VM Windows sạch | NOT RUN | Dùng snapshot sạch với cấu hình Windows được ghi rõ, kiểm tra khởi động và phụ thuộc WebView2 trước khi dùng Setup. Tạo kho và PDF thử, xác minh đầu ra, kiểm tra cài lại và gỡ cài đặt giữ tệp người dùng. Giữ log theo từng lượt và snapshot. |

Setup và EXE vẫn có trạng thái Authenticode `NotSigned`. Các kết quả cài đặt trước đây áp dụng cho hồ sơ nghiệm thu đã dẫn. [Giới hạn phát hành](../../phase5-6c-stability-and-release-readiness.md)
