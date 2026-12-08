"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]



def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"

def display_orders(orders):
    if not orders:
        print("Danh sách đơn hàng rỗng!")
    for i,order in enumerate(orders,1):
        print(f"Đơn số: {i}| Mã đơn: {order[0]}| Người nhận: {order[1]:<20} |Quận :{order[2]:<15}| Tiền : {money(order[3])} ")

# display_orders(make_orders())

def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    total_order = len(orders)
    total_money = sum(order[-1] for order in (orders))
    return total_order,  total_money

total_or , total_money = total_cod(make_orders())
print(f"tổng đơn :{total_or}, tổng tiền: {total_money}")


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    code = code.strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1
        order_code = str(order[0]).strip().upper()
        if order_code == code:
            return order, comparisons

    return None, comparisons

# find_true = find_order(make_orders(),"GH1001")
# print(f"Phần tử tìm thấy : {(find_true)}") 


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    code_clean = code.strip().upper()
    name_clean = name.strip()
    district_clean = district.strip()

    # Kiểm tra mã đơn
    if not code_clean:
        raise ValueError("Mã đơn không được để trống")

    # Kiểm tra mã đơn đã tồn tại
    for order in orders:
        if order[0].strip().upper() == code_clean:
            raise ValueError(f"Mã đơn {code_clean} đã tồn tại")

    # Kiểm tra người nhận
    if not name_clean:
        raise ValueError("Người nhận không được để trống")

    # Kiểm tra quận
    if not district_clean:
        raise ValueError("Quận không được để trống")

    # Kiểm tra tiền thu hộ
    try:
        cod = int(cod_text)
        if cod < 0:
            raise ValueError
    except:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    district = district.strip().lower()
    count = 0

    for order in orders:
        if order[2].strip().lower() == district:
            count += 1

    return count
