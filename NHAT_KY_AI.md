# Nhật ký dùng AI – VoltGo Station

## 1. Các cuộc trò chuyện với AI

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Codex | Chưa có link chia sẻ được cung cấp. | Bổ sung FR-05 đến FR-11, kiểm tra menu và ghi số đo vào phần phân tích. |

Hai tệp `ctdl.py` và `lich_sac.py` trong bản sao lấy từ bản người học đã lưu sau khi ôn cùng Codex. Codex bổ sung `test_cua_toi.py` theo yêu cầu để kiểm thử các trường hợp biên.

## 2. Giữ – sửa – loại bỏ

| Hàm | Quyết định | Dữ liệu thử và kết quả | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | Ba phiên 10, 20, 5 kWh cho tổng 35. | Đúng yêu cầu và chỉ duyệt một lượt. |
| `ai_bo_phien_xong` | Sửa ở `bo_phien_xong` | A và B đều `xong`, C đang sạc. Bản gốc còn B và C, bản sửa chỉ trả C. | Bản gốc xóa trong khi duyệt nên bỏ sót B và làm đổi dữ liệu đầu vào. |
| `ai_dem_luot` | Giữ với dữ liệu nhỏ | `[A, B, A, C, B]` cho `[(A, 2), (B, 2), (C, 1)]`. | Đúng thứ tự và số lượt. Khi nhiều biển số khác nhau, các lần dò và đếm lặp lại làm thời gian tăng theo bình phương. |

## 3. Các trường hợp biên đã kiểm chứng

- Xếp năm xe ưu tiên và hai xe thường, rồi gọi xen kẽ theo đúng thứ tự trong đề. Thử thêm xe thường sau khi đã gọi bốn xe ưu tiên liên tiếp. Xe thường được gọi tiếp theo.
- Thử pin ở các mốc 0, 19, 20 và 100, biển số viết thường, xe trùng ở hàng khác, số pin âm và số pin thập phân.
- Thử 0, 10, 11, 30 và 35 kWh cùng một bảng giá tự chọn. Menu báo đúng lỗi đối với số kWh nhập sai.
- Dùng hai phiên `xong` đứng cạnh nhau để thấy bản gốc bỏ sót một phiên. Bản sửa trả list mới và cả ba bản ghi gốc vẫn còn trong dữ liệu đầu vào.
