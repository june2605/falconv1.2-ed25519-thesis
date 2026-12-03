# Đọc PDF trước và sau ký

KT12 dùng tài liệu tạo riêng cho thử nghiệm, gồm PDF 1.4 có bảng `xref` và `startxref`. Hai mẫu văn bản dùng Helvetica, mẫu ảnh chứa một XObject RGB nén Flate. Cả ba được ký và xác minh bằng EXE RC1 qua hộp thoại Windows. Probe so sánh dãy byte nguồn với bản chụp trước khi ký, kiểm tra tiền tố của tệp đã xuất và thực hiện xác minh độc lập bằng `verify_bytes()`. [Probe desktop và sinh mẫu](desktop_probe.py)

| Tệp gốc | Tệp đã ký | Số trang trước / sau | Gốc (byte) | Đã ký (byte) | Tăng (byte) | Nguồn | Chữ ký và trang PDF |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `text-single.pdf` | `text-single-signed.pdf` | 1 / 1 | 617 | 5 243 | 4 626 | Giữ nguyên | Hợp lệ, 1/1 cặp ảnh giống nhau |
| `text-multi.pdf` | `text-multi-signed.pdf` | 3 / 3 | 1 197 | 5 823 | 4 626 | Giữ nguyên | Hợp lệ, 3/3 cặp ảnh giống nhau |
| `image.pdf` | `image-signed.pdf` | 1 / 1 | 14 024 | 18 650 | 4 626 | Giữ nguyên | Hợp lệ, 1/1 cặp ảnh giống nhau |

`Windows.Data.Pdf` mở và kết xuất đáp ứng đúng số trang dự kiến trong cả sáu tệp. Mỗi PNG thu được có kích thước 1 200 × 1 553 điểm ảnh. Probe chuyển ảnh sang RGB để so sánh từng điểm ảnh và kiểm tra trang có nội dung. Các trang trước và sau ký khớp 5/5. Mẫu đại diện có chữ và ảnh RGB hiển thị được. Phép render của một bộ đọc chỉ hỗ trợ kết luận về khả năng đọc trong cấu hình thử nghiệm. Kết quả mật mã đến từ HybridSign và lời gọi `verify_bytes()`. [Ảnh xác minh mẫu có ảnh](screenshots/KT12-image-valid.png) · [Dữ liệu đo](results.json) · [Probe đọc PDF](pdf_readability_probe.py)

Để đối chiếu lại trong môi trường đã thử, dùng các PDF do probe desktop sinh, Python của `.venv` và thư mục kết xuất mới.

```powershell
& $python -X utf8 -B docs/thesis-validation/testing/pdf_readability_probe.py $documents $newRenderDirectory
```

Sáu tệp thử và ảnh trang nằm trong hồ sơ cục bộ. Phần công bố gồm thông số tái tạo mẫu, số đếm và ảnh giao diện minh họa. [Hồ sơ chạy](desktop-results.md#hồ-sơ-chạy)
