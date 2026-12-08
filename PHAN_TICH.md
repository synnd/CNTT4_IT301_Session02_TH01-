# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 |show_orders |orders: bản sao dữ liệu | Bảng danh sách khách hàng |
| 2 |add_menu |Mã đơn, người nhận, quận , tiền |Thông báo thêm thành công |Mã đơn, tên,quận, tiền không được rỗng, mã không trùng, tiền không âm
| 3 |find_menu |mã muốn tìm kiếm |Thông tin đơn hàng/ none | mã để trống ,  mã không tồn tại      
| 4 |district_menu |địa chỉ muốn tìm |số đơn hàng quận  | địa chỉ rỗng, không tồn tại 


## 2. Luồng chương trình
1. Khởi tạo danh sách đơn hàng mẫu bằng make_orders().
2. Hiển thị menu gồm 5 chức năng.
3. Người dùng nhập lựa chọn từ 1 đến 5.
4. Chương trình thực hiện chức năng tương ứng:
   - 1: Hiển thị danh sách đơn và tổng tiền thu hộ.
   - 2: Nhập và thêm đơn hàng mới.
   - 3: Tìm kiếm đơn hàng theo mã.
   - 4: Đếm số đơn hàng theo quận.
   - 5: Thoát chương trình.
5. Nếu nhập lựa chọn không hợp lệ, thông báo lỗi và hiển thị lại menu.
## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu |(1) |(1) |
| Mã ở cuối |(5) |(n) |
| Mã không có |(n) |(n) |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| show_orders| O(n)|duyệt danh sách để hiển thị |
| add_menu|O(n) |duyệt danh sách để kểm tra mã đơn đã tòn tại hay chưa |
| find_menu|O(n) |tìm kiếm tuần tự theo mã |
| district_menu|O(n) |duyệt toàn bộ anh sách để đếm đơn theo quận |
