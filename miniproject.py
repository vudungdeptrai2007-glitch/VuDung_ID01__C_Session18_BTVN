

orders = [

    {
        'id': 'HD01',
        'name': 'Dai ly Hoang Long',
        'price': 45000000,
        'status': 'Paid'
    },

    {
        'id': 'HD02',
        'name': 'Tap hoa Minh Thu',
        'price': 15000000,
        'status': 'Unpaid'
    }

]


def display_order():

    # kiểm tra danh sách rỗng
    if len(orders) == 0:

        print("Danh sách đơn hàng trống")
        return

    print("\n========== DANH SÁCH ĐƠN HÀNG ==========\n")


    print(
        f"{'MÃ ĐƠN':<10}"
        f"{'TÊN ĐẠI LÝ':<25}"
        f"{'GIÁ TIỀN':<20}"
        f"{'TRẠNG THÁI':<15}"
    )

    print("=" * 70)
    for order in orders:

        print(
            f"{order['id']:<10}"
            f"{order['name']:<25}"
            f"{order['price']:<20}"
            f"{order['status']:<15}"
        )


def add_order():

    # nhập mã đơn
    while True:

        order_id = input("Nhập mã đơn hàng: ")

        if order_id == "":

            print("Mã đơn hàng không được để trống")

        else:
            break

    for order in orders:

        if order["id"] == order_id:

            print("ERR-01 : mã đơn hàng đã tồn tại")
            return

    while True:

        name = input("Nhập tên đại lý: ")

        if name == "":

            print("Tên đại lý không được để trống")

        else:
            break
    while True:

        try:

            price = int(input("Nhập giá trị đơn hàng: "))

            if price > 0:
                break

            else:
                print("Giá trị phải lớn hơn 0")

        except:

            print("Vui lòng nhập số")

    new_order = {

        "id": order_id,
        "name": name,
        "price": price,
        "status": "Unpaid"

    }

    orders.append(new_order)

    print("Thêm đơn hàng thành công")


def update_order():

    order_id = input("Nhập mã đơn hàng cần cập nhật: ")

    for order in orders:


        if order["id"] == order_id:

            if order["status"] == "Paid":

                print("ERR-04 : đơn hàng đã thanh toán")
                return

            # cập nhật trạng thái
            order["status"] = "Paid"

            print("Cập nhật thanh toán thành công")
            return

    print("ERR-03 : không tìm thấy đơn hàng")


def calculate_revenue():

    total = 0

    for order in orders:

        if order["status"] == "Paid":

            total += order["price"]

    if total >= 100000000:

        discount_percent = 5

    else:

        discount_percent = 0

    discount_money = total * discount_percent / 100

    return total, discount_percent, discount_money



while True:

    print("""
================================================          
          QUẢN LÝ ĐƠN HÀNG - AGENT ORDER
================================================  
1. Xem danh sách đơn hàng hiện có
2. Tạo mới đơn hàng đại lý
3. Cập nhật trạng thái thanh toán
4. Tính tổng doanh thu & Chiết khấu
5. Thoát chương trình
================================================  
""")

    try:

        choice = int(input("Nhập lựa chọn : "))

    except:

        print("Vui lòng nhập số từ 1 đến 5")
        continue

    if choice == 1:

        display_order()

    elif choice == 2:

        add_order()

    elif choice == 3:

        update_order()

    elif choice == 4:
        total, percent, discount = calculate_revenue()
        print("\n========== THỐNG KÊ DOANH THU ==========\n")
        print("Tổng doanh thu :", total)
        print("Phần trăm chiết khấu :", percent, "%")
        print("Tiền chiết khấu :", discount)
    elif choice == 5:

        print("Thoát chương trình")
        break
    else:

        print("Lựa chọn không hợp lệ")