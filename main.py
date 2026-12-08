"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district,display_orders

def show_menu():
    """In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: Xem danh sách và tổng tiền thu hộ."""

    if not orders:
        print("Danh sách đơn đang trống.")
        return

    display_orders(orders)

    total_order, total_money = total_cod(orders)

    print("--------------------------------------------")
    print(f"Tổng số đơn: {total_order}")
    print(f"Tổng tiền thu hộ: {money(total_money)}")


def add_menu(orders):
    """Chức năng 2: Thêm đơn mới."""

    code = input("Nhập mã đơn: ")
    name = input("Nhập tên người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")

    try:
        new_order = add_order(orders, code, name, district, cod_text)
        print("Thêm đơn thành công!")
        print(format_order(new_order))

    except ValueError as e:
        print(f"Lỗi: {e}")


def find_menu(orders):
    """Chức năng 3: Tra cứu đơn theo mã."""

    code = input("Nhập mã đơn cần tìm: ")

    result, comparisons = find_order(orders, code)

    if result is not None:
        print("Tìm thấy đơn hàng:")
        print(format_order(result))
    else:
        print("Không tìm thấy đơn hàng!")

    print(f"Số lần so sánh mã: {comparisons}")


def district_menu(orders):
    """Chức năng 4: Đếm đơn theo quận."""

    district = input("Nhập tên quận cần đếm: ")

    if not district.strip():
        print("Lỗi: Quận không được để trống")
        return

    count = count_by_district(orders, district)

    print(f"Số đơn thuộc quận '{district.strip()}': {count}")


def main():
    """Vòng lặp menu chính."""

    orders = make_orders()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_orders(orders)

            case "2":
                add_menu(orders)

            case "3":
                find_menu(orders)

            case "4":
                district_menu(orders)

            case "5":
                print("Thoát chương trình.")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
