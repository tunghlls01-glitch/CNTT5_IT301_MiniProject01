# Phân tích và thiết kế VoltGo Station

- **Họ tên:**
- **Lớp:** CNTT5
- **Kho GitHub:** [CNTT5_IT301_MiniProject01](https://github.com/tunghlls01-glitch/CNTT5_IT301_MiniProject01)
- **Máy đo:** Intel Core i7-13620H, Windows, Python 3.12.10.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` có `head` và `tail`. | Thêm cuối, lấy đầu `O(1)`. Khi xe đến, kiểm tra trùng ở hai hàng `O(n)`. | Xe vào trước được lấy trước trong mỗi hàng. | List dùng `pop(0)` phải dời các phần tử còn lại. |
| Gọi xe (FR-06) | Hai hàng đợi và bộ đếm xe ưu tiên liên tiếp. | `O(1)` để chọn hàng, lấy xe đầu và cập nhật số đếm. | Sau ba xe ưu tiên liên tiếp, có thể lấy ngay xe thường nếu hàng thường còn xe. | Một hàng chung có thể phải dò để tìm xe thuộc hàng ưu tiên hoặc hàng thường. |
| Xe rời hàng (FR-07) | Danh sách liên kết đơn. | Duyệt tìm xe `O(n)`, nối lại liên kết `O(1)` khi đã tìm thấy. | Có thể bỏ xe đầu, giữa hoặc cuối và giữ thứ tự của các xe còn lại. | Tạo lại cả hàng cần chép những xe vẫn đang chờ. |
| Đặt lịch, hoàn tác, làm lại (FR-03) | Một list lịch và hai `LinkedStack` lưu thao tác. | Tìm biển số và hủy lịch `O(n)`. Đưa thao tác qua lại hai ngăn xếp dùng thao tác đỉnh. | Lịch giữ thứ tự. Khi hủy, lưu chỉ số để hoàn tác đúng chỗ. | Lưu nguyên cả lịch sau mỗi thao tác tốn thêm bộ nhớ. |
| Năm xe vừa gọi (FR-06) | `deque(maxlen=5)`. | Thêm xe mới ở cuối `O(1)`. | Deque tự bỏ xe cũ nhất khi đã đủ năm xe. | Dùng list thì phải tự kiểm tra và bỏ xe cũ. |
| Tính tiền sạc (FR-08) | Bảng giá và hàm đệ quy theo bậc. | `O(b)` thời gian và bộ nhớ với `b` là số bậc đã xét. | Tính phần điện của bậc hiện tại rồi chuyển phần còn lại sang bậc sau. | Vòng lặp theo bậc không phù hợp yêu cầu đệ quy của đề. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O xấu nhất | Lý do |
|---|---|---|
| `LinkedQueue.enqueue` | `O(1)` | Nối trực tiếp sau `tail`. |
| `LinkedQueue.dequeue` | `O(1)` | Lấy giá trị ở `head` rồi dời `head` sang nút kế tiếp. |
| `LinkedQueue.roi_hang` | `O(n)` | Có thể phải duyệt cả hàng để tìm xe. |
| `LichSac.huy_lich` | `O(n)` | Tìm vị trí và xóa một phần tử khỏi list lịch. |
| `LichSac.hoan_tac` khi hoàn tác hủy | `O(n)` | Chèn xe về vị trí cũ có thể phải dời các phần tử phía sau. |
| `TramSac.xe_den` | `O(n)` | Kiểm tra biển số có trùng trong hai hàng trước khi thêm cuối. |
| `TramSac.goi_xe` | `O(1)` | Xét hai hàng và bộ đếm, lấy một xe đầu rồi ghi vào deque gần đây. |

## 3. Số đo từ chức năng 10

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 221.9 | 3.8 | 0.8
40000 | 680.7 | 6.3 | 1.0
80000 | 3882.6 | 9.7 | 2.8
```

Khi tăng từ 20.000 lên 40.000 phần tử, thời gian của ba cột lần lượt tăng 3,07, 1,66 và 1,25 lần. Từ 40.000 lên 80.000, các tỷ lệ lần lượt là 5,70, 1,54 và 2,80 lần. Lấy hết bằng list là `O(n²)` vì mỗi lần lấy đầu phải dời phần còn lại, còn hai cách kia lấy hết trong `O(n)`. Số đo có thể dao động giữa các lần chạy và được làm tròn đến một chữ số thập phân. Em chọn `LinkedQueue` cho hàng chờ của bài để lấy đầu nhanh và có thể gỡ một xe giữa hàng bằng cách nối lại các nút.

## 4. Phân tích mã do AI sinh

| Hàm | Đúng/Sai với yêu cầu | Big-O thời gian | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | `O(n)` | Duyệt từng phiên và cộng kWh. Thử 10, 20, 5 kWh cho tổng 35. |
| `ai_bo_phien_xong` | Sai | `O(n²)` xấu nhất | Xóa ngay trong list đang duyệt làm vị trí thay đổi. Với hai phiên `xong` liên tiếp, phiên thứ hai bị bỏ sót và list đầu vào đã bị sửa. Bản sửa tạo list mới theo đúng thứ tự trong `O(n)`. |
| `ai_dem_luot` | Đúng kết quả | `O(n²)` xấu nhất | Giữ thứ tự xuất hiện đầu tiên, nhưng dò các biển số đã đếm và gọi `count` trên cả list cho mỗi biển mới. |
