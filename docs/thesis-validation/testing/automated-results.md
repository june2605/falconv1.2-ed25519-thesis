# Kết quả hồi quy tự động

## Môi trường và phạm vi

Chạy từ checkout tách rời ở `6a697251f81c13b763453a780784fa79a4a07d7c` trên Windows 11 Pro 25H2 x64, build 26200.9974. Python 3.11.9 và pytest 9.2.0 chạy từ `.venv`. Frontend dùng Node.js 26.13.0, npm 11.20.0 và Vite 8.3.6. Các lượt điều khiển GUI dùng desktop Windows riêng và chạy lần lượt. Checkout và thư mục tạm riêng giữ các ảnh QA mới sinh ra ngoài cây đang công bố.

| Phạm vi | Nhóm ca đã chạy |
| --- | --- |
| Mật mã và định dạng | Sinh khóa Ed25519/Falcon-512, hai chữ ký và khóa không tương ứng, giả mạo nội dung, thứ tự, cặp thiếu vùng chứa, trường và đệm, dữ liệu nối cuối, mẫu tương thích. [Chữ ký lai](../../../tests/test_hybrid.py) · [Cặp vùng chứa](../../../tests/test_signature_pair.py) · [Biên toàn vẹn](../../../tests/test_signature_integrity_boundary.py) |
| PDF và tệp | Bảo toàn tệp nguồn, công bố nguyên tử, xử lý ngoại lệ, chặn alias và xác minh ứng viên. [Giao dịch ký](../../../tests/test_transactional_signing.py) · [Đường dẫn](../../../tests/test_signing_io.py) |
| Khóa | Mã hóa kho, xác thực mật khẩu, khóa/mở, vòng đời và ký bằng khóa khôi phục. [Mã hóa kho](../../../tests/test_vault_crypto.py) · [Vòng đời](../../../tests/test_vault_lifecycle.py) · [Ký từ kho](../../../tests/test_vault_signing.py) |
| Giao diện | Điều hướng, bố cục, trạng thái thành công/thất bại, các màn hình kho, ký và xác minh. Pytest còn có luồng giao diện nguồn với hộp thoại Windows. Ca trên EXE RC1 ghi trong báo cáo riêng. [Cấu hình Playwright](../../../frontend/playwright.config.ts) · [Test desktop nguồn](../../../tests/test_desktop_demo.py) · [Kiểm tra EXE](desktop-results.md) |

## Các lượt đã chạy

Pytest dùng lệnh dưới đây với `pytest.log` và XML lưu ngoài Git. `$python`, `$fixtures` và `$junit` lần lượt là Python của `.venv`, thư mục fixture mới và đường dẫn báo cáo mới. Playwright, kiểm tra kiểu và build chạy trong `frontend/`.

```powershell
& $python -X utf8 -B -m pytest -q -p no:cacheprovider --basetemp $fixtures --junitxml $junit
npm run typecheck
npm run build
npm run test:e2e
```

| Lượt | Đạt | Thất bại | Bỏ qua | Lỗi thu thập | Thời gian (giây) | Trạng thái |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| pytest đầy đủ, `.venv` ban đầu | 0 | 0 | 0 | 2 | 2,24 | Exit 2, dừng trước khi chạy ca |
| pytest đầy đủ, có đường dẫn PyYAML | 1 758 | 1 | 8 | 0 | 256,88 | Exit 1 |
| pytest đầy đủ, xác nhận từ checkout mới và cùng PyYAML | 1 759 | 0 | 8 | 0 | 246,24 | Exit 0 |
| Playwright `npm run test:e2e` | 266 | 0 | 0 | - | 313,25 | Exit 0, Playwright hiển thị 5,2 phút |
| TypeScript `npm run typecheck` | - | - | - | - | 7,109 | Exit 0 |
| Vite `npm run build` | - | - | - | - | 11,203 | Exit 0 |

Thời gian của pytest lấy từ dòng tổng kết. Thời gian ba lệnh frontend lấy từ bộ điều phối. Mỗi dòng là một lượt riêng. Các ca trùng phạm vi giữa pytest, Playwright và thử nghiệm RC1 được báo cáo riêng. Tám ca bỏ qua của pytest là thử liên kết tượng trưng Windows cần Developer Mode hoặc quyền tạo symlink. [Chi tiết máy đọc được](results.json)

## Chi tiết lỗi và cách cô lập

- **Lỗi thu thập.** `tests/test_research_phase55.py` và `tests/test_research_phase55c_orchestration.py` gặp `ModuleNotFoundError: No module named 'yaml'`. Đường `PYTHONPATH` của tiến trình chạy lại trỏ tới bản sao PyYAML 6.0.3 từ môi trường nghiên cứu sẵn có. Không cài thêm gói vào `.venv` và không sửa mã kiểm thử. [Hai mô-đun nghiên cứu](../../../tests/test_research_phase55.py) · [Điều phối nghiên cứu](../../../tests/test_research_phase55c_orchestration.py)
- **Lỗi sau khi chạy.** `tests/test_desktop_demo.py::test_real_desktop_create_sign_verify_tamper_lock_and_restart` dừng tại `_run()` dòng 53 do probe trả exit 1. Bước `cancelled verification clears VALID` đã chọn và hủy hộp thoại thành công. Lượt chọn kế tiếp cần nhập tên PDF nhưng hết thời hạn trong bộ điều khiển. Trace tại `typing` ghi `dialogForeground=true`, `ownedForeground=true`, `focusedEdit=false`. Kiểm tra tự xác minh tệp đã ký trên đĩa và xóa kết quả cũ sau hủy đã đạt trước đó. Dữ liệu ghi được xác định điểm dừng ở điều kiện focus của trường nhập. Nguyên nhân trường nhập không có focus và độ ổn định ở máy khác vẫn cần đối chiếu riêng. [Test](../../../tests/test_desktop_demo.py#L53) · [Probe](../../../tests/desktop_demo_probe.py)
- **Lượt xác nhận đầy đủ.** Chạy lại toàn bộ pytest sau phiên RC1, trong checkout mới ở cùng commit, có cùng frontend production build và PyYAML. Ca desktop từng thất bại đã đạt trong lượt này cùng 1 758 ca còn lại. Không có xfail hoặc xpass. Kết quả xác nhận khả năng chạy trọn bộ trong cấu hình đã thử. Sự kiện mất focus ở lượt trước vẫn được giữ làm bằng chứng.

Nhật ký và XML gốc ở thư mục bằng chứng cục bộ, gồm `pytest-full.log`, `pytest-repeat.log`, `pytest-confirm.log`, các tệp XML cùng tên, `playwright.log`, `typescript.log` và `vite.log`. Bản công bố lưu số đếm và chẩn đoán đã lọc vì nhật ký gốc có đường dẫn của phiên Windows. [Vị trí bằng chứng](desktop-results.md#hồ-sơ-chạy)
