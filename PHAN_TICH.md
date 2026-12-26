# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng   | Dữ liệu nhập                     | Kết quả                                          |
| ----------- | -------------------------------- | ------------------------------------------------ |
| Tạo đơn     | Số điện thoại, danh sách thuốc   | Tạo đơn mới nếu dữ liệu hợp lệ                   |
| Tra cứu đơn | Số điện thoại, lựa chọn 1 hoặc 2 | Hiển thị danh sách đơn hoặc thuốc mua nhiều nhất |
| Hủy đơn     | Mã đơn thuốc                     | Xóa đơn khỏi hệ thống                            |
| Thoát       | Chọn 4                           | Kết thúc chương trình                            |

Các trường hợp lỗi:

- Số điện thoại sai: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0
- Dòng thuốc sai dạng: Dòng thuốc sai dạng: <phần sai>
- Thuốc bị lặp: Thuốc lặp trong đơn: <MÃ>
- Khách chưa có đơn: Khách <số> chưa có đơn
- Mã đơn không tồn tại: Không có đơn <MÃ>
- Nhập sai lựa chọn: Hiển thị thông báo lỗi và quay lại menu

## 2. Luồng chương trình

- Tạo sổ đơn thuốc ban đầu bằng hàm make_book()
- Hiển thị menu chính và nhập lựa chọn
- Nếu chọn 1 thì nhập số điện thoại và danh sách thuốc, kiểm tra dữ liệu rồi tạo đơn
- Nếu chọn 2 thì nhập số điện thoại, sau đó chọn danh sách đơn hoặc thuốc mua nhiều nhất
- Nếu chọn 3 thì nhập mã đơn và thực hiện hủy đơn
- Nếu chọn 4 thì kết thúc chương trình
- Nếu nhập sai dữ liệu thì thông báo lỗi và quay lại menu

## 3. Hai dict sau từng thao tác

Giả sử ban đầu có 3 đơn:

| Thao tác                 | orders                 | by_phone                                           |
| ------------------------ | ---------------------- | -------------------------------------------------- |
| Ban đầu                  | DT0001, DT0002, DT0003 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002] |
| Tra cứu khách 0912345678 | Không thay đổi         | Không thay đổi                                     |
| Tạo đơn mới hợp lệ       | Thêm DT0004            | Thêm DT0004 vào khách tương ứng                    |
| Tạo đơn lỗi              | Không thay đổi         | Không thay đổi                                     |
| Hủy DT0002               | Xóa DT0002             | Xóa DT0002 khỏi danh sách khách                    |
| Hủy hết đơn của khách    | Xóa các đơn tương ứng  | Xóa khóa của khách nếu không còn đơn               |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

Mã đơn chỉ được tạo sau khi kiểm tra xong số điện thoại và danh sách thuốc. Nếu dữ liệu sai thì không tạo mã đơn, tránh bị nhảy số

Tra cứu theo khách sử dụng dict by_phone để lấy danh sách mã đơn của khách. Vì vậy không cần duyệt toàn bộ đơn thuốc

Độ phức tạp tra cứu dict trung bình là O(1), sau đó lấy danh sách đơn của khách có độ phức tạp O(k), với k là số đơn của khách đó

Nếu dùng list để tìm kiếm thì phải duyệt toàn bộ n đơn, có độ phức tạp O(n). Dùng dict sẽ nhanh hơn khi số lượng đơn thuốc lớn
