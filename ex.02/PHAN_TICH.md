# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1.so tien gui va lãi xuất |tien gửi (str->int)lãi xuất(str->int) |da lưu tiền gửi và lãi xuất |số tiền phải số nguyên từ 1.000.000 đến 10.000.000 lãi xuất phải tối đa 2 chữ số thập phân |
|2.xem số dư sau n tháng |số tháng (int) |số dư sau n tháng,tiền được định dạng có dấu chấm |Chưa nhập tiên gửi lãi xuất , số tháng phải từ 1-600 |
|3.số tháng để đạt mục tiêu|int | số tháng ít nhất cần để đạt mục tiêu |chưa nhập tieenfguiwr và lãi, số dư không tăng , ko đtạ được mục tiêu , cần 600 để đạt mục iêu |
|4.Bảng số dư cuối mỗi năm |int |bảng số dư cuối mỗi năm |chưa nhập tiền gửi và lãi xuất , số năm phải từ nguyên 1-600 |
## 2. Luồng chương trình
1. Khởi chạy chương trình, khởi tạo tiền gửi và lãi suất chưa có giá trị.
2. Hiển thị menu gồm 5 chức năng.
3. Người dùng nhập lựa chọn.
4. Nếu chọn chức năng 1:
   - Kiểm tra đã nhập tiền gửi và lãi suất chưa.
   - Nhập số tháng, kiểm tra hợp lệ.
   - Gọi balance_after() để tính số dư bằng đệ quy.
5. Nếu chọn chức năng 2:
   - Nhập tiền gửi và lãi suất.
   - Kiểm tra dữ liệu bằng parse_money() và parse_rate().
   - Lưu dữ liệu nếu hợp lệ.
6. Nếu chọn chức năng 3:
   - Kiểm tra dữ liệu đã được lưu.
   - Nhập số tiền mục tiêu.
   - Gọi months_to_reach() để tính số tháng cần thiết.
7. Nếu chọn chức năng 4:
   - Kiểm tra dữ liệu đã được lưu.
   - Nhập số năm.
   - Gọi yearly_table() để tạo bảng số dư cuối mỗi năm.
8. Nếu chọn chức năng 5: in lời cảm ơn và kết thúc.
9. Nếu nhập lựa chọn không hợp lệ: thông báo lỗi và quay lại menu.
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after |months == 0 | Tính lãi, cộng vào gốc, giảm tháng 1|Số tháng về 0 |
| months_to_reach |Đạt mục tiêu, không tăng lãi hoặc vượt 600 tháng |Cộng lãi, tăng số tháng 1 | Đạt mục tiêu hoặc gặp điều kiện dừng|
| yearly_table |years == 0 |Tính số dư sau 12 tháng, thêm vào danh sách, giảm năm 1 |Số năm về 0|

## 4. Độ sâu đệ quy và giới hạn 600 tháng
- balance_after: Độ sâu đệ quy tối đa 600 lần khi tính số dư trong 600 tháng.
- months_to_reach: Giới hạn tối đa 600 tháng để tránh đệ quy quá sâu và lỗi RecursionError.
- yearly_table: Độ sâu đệ quy phụ thuộc vào số năm cần tính. Ví dụ 50 năm tương ứng 50 lần gọi hàm bảng.
- Các hàm tính toán không sử dụng for hoặc while, chỉ sử dụng đệ quy.