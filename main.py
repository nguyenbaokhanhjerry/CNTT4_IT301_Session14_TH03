"""Chương trình menu dòng lệnh đơn thuốc An Khang. Chạy: python main.py"""
from don_thuoc import make_book, add_order, orders_of, top_medicine, cancel_order


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AN KHANG - ĐƠN THUỐC =====")
    print("1. Tạo đơn")
    print("2. Tra cứu theo khách")
    print("3. Hủy đơn")
    print("4. Thoát")


def main():
    """Chương trình chính."""
    orders, by_phone = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            match choice:
                case "1":
                    phone = input("Số điện thoại: ").strip()
                    medicines = input("Thuốc: ").strip()

                    order_id = add_order(orders, by_phone, phone, medicines)
                    print("Đã tạo đơn:", order_id)

                case "2":
                    phone = input("Số điện thoại: ").strip()

                    print("1. Danh sách đơn  2. Thuốc mua nhiều nhất")
                    sub_choice = input("Chọn: ").strip()

                    match sub_choice:
                        case "1":
                            result = orders_of(orders, by_phone, phone)
                            print("Các đơn:", ", ".join(result))

                        case "2":
                            result = top_medicine(orders, by_phone, phone)
                            print("Mua nhiều nhất:", result[0], "(", result[1], ")")

                        case _:
                            print("Lựa chọn không hợp lệ")

                case "3":
                    order_id = input("Mã đơn: ").strip()
                    cancel_order(orders, by_phone, order_id)
                    print("Đã hủy đơn:", order_id)

                case "4":
                    print("Đã thoát chương trình")
                    break

                case _:
                    print("Lựa chọn không hợp lệ")

        except ValueError as e:
            print("Lỗi:", e)

        except KeyError as e:
            print("Lỗi:", e)


if __name__ == "__main__":
    main()