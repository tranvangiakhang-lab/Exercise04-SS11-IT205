product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]



def get_product_by_id(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


def get_positive_integer(message):
    try:
        value = int(input(message))

        if value <= 0:
            return None

        return value

    except ValueError:
        return None



def display_products():
    if len(product_list) == 0:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("\nDanh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):

        quantity = product["quantity"]

        if quantity == 0:
            status = "Hết hàng"
        elif quantity <= 5:
            status = "Sắp hết hàng"
        else:
            status = "Còn hàng"

        print(
            f"{index}. "
            f"Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Tồn kho: {quantity} | "
            f"Đã bán: {product['sold']} | "
            f"Trạng thái: {status}"
        )



def sell_product():
    product_id = input(
        "Nhập mã sản phẩm khách muốn mua: "
    ).strip().upper()

    product = get_product_by_id(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần bán")
        return

    quantity_buy = get_positive_integer(
        "Nhập số lượng khách mua: "
    )

    if quantity_buy is None:
        print("Số lượng mua/Nhập kho không hợp lệ")
        return

    if quantity_buy > product["quantity"]:
        print("Số lượng trong kho không đủ để bán")
        return

    product["quantity"] -= quantity_buy
    product["sold"] += quantity_buy

    total_payment = quantity_buy * product["price"]

    print("Bán sản phẩm thành công")
    print("Khách cần thanh toán:", total_payment)



def import_product():
    product_id = input(
        "Nhập mã sản phẩm cần nhập thêm: "
    ).strip().upper()

    product = get_product_by_id(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần Nhập kho")
        return

    quantity_import = get_positive_integer(
        "Nhập số lượng nhập thêm: "
    )

    if quantity_import is None:
        print("Số lượng mua/Nhập kho không hợp lệ")
        return

    product["quantity"] += quantity_import

    print("Nhập kho thành công")
    print("Tồn kho mới:", product["quantity"])



def revenue_report():

    total_sold = 0

    for product in product_list:
        total_sold += product["sold"]

    if total_sold == 0:
        print("Chưa có doanh thu phát sinh.")
        return

    print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

    total_revenue = 0

    best_seller = product_list[0]

    for index, product in enumerate(product_list, start=1):

        revenue = product["price"] * product["sold"]

        total_revenue += revenue

        if product["sold"] > best_seller["sold"]:
            best_seller = product

        print(
            f"{index}. "
            f"{product['product_name']} | "
            f"Đã bán: {product['sold']} | "
            f"Doanh thu: {revenue}"
        )

    print("\nTổng doanh thu:", total_revenue)
    print(
        "Sản phẩm bán chạy nhất:",
        best_seller["product_name"]
    )



while True:

    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        display_products()

    elif choice == "2":
        sell_product()

    elif choice == "3":
        import_product()

    elif choice == "4":
        revenue_report()

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")