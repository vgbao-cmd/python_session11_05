product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue
    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách trống")
            else:
                for i in range(len(product_list)):

                    if product_list[i]["quantity"] == 0:
                        status = "Hết hàng"

                    elif product_list[i]["quantity"] <= 5:
                        status = "Sắp hết hàng"

                    else:
                        status = "Còn hàng"

                    print(
                        f"{i+1}. "
                        f"Mã: {product_list[i]['product_id']} | "
                        f"Tên: {product_list[i]['product_name']} | "
                        f"Giá: {product_list[i]['price']} | "
                        f"Tồn: {product_list[i]['quantity']} | "
                        f"Đã bán: {product_list[i]['sold']} | "
                        f"Đổi trả: {product_list[i]['returned']} | "
                        f"Giảm giá: {product_list[i]['discount']}% | "
                        f"{status}"
                    )

        case 2:
            product_id_wbuy = input(
                "Nhập mã sản phẩm muốn mua: "
            ).strip().upper()

            found = False

            for item in product_list:

                if item["product_id"] == product_id_wbuy:

                    found = True

                    try:
                        quantity_wbuy = int(
                            input("Nhập số lượng muốn mua: ")
                        )
                    except ValueError:
                        print("Số lượng không hợp lệ")
                        break

                    if quantity_wbuy <= 0:
                        print("Số lượng phải > 0")
                        break

                    if quantity_wbuy > item["quantity"]:
                        print("Không đủ hàng")
                        break

                    item["quantity"] -= quantity_wbuy
                    item["sold"] += quantity_wbuy

                    final_price = item["price"] * (
                        1 - item["discount"] / 100
                    )

                    total_money = quantity_wbuy * final_price

                    print("Bán hàng thành công")
                    print(
                        f"Khách cần thanh toán: {total_money}"
                    )

                    break

            if found == False:
                print("Không tìm thấy sản phẩm")

        case 3:
            product_id = input(
                "Nhập mã sản phẩm khách muốn đổi/trả: "
            ).strip().upper()
            found = False
            for item in product_list:
                if item["product_id"] == product_id:
                    found = True
                    try:
                        quantity_return = int(
                            input(
                                "Nhập số lượng đổi/trả: "
                            )
                        )
                    except ValueError:
                        print("Số lượng không hợp lệ")
                        break

                    if quantity_return <= 0:
                        print("Phải nhập số dương")
                        break

                    if quantity_return > item["sold"]:
                        print(
                            "Số lượng đổi trả vượt quá số đã bán"
                        )
                        break

                    item["sold"] -= quantity_return
                    item["quantity"] += quantity_return
                    item["returned"] += quantity_return

                    refund_price = item["price"] * (
                        1 - item["discount"] / 100
                    )

                    refund_money = (
                        quantity_return * refund_price
                    )

                    print("Đổi trả thành công")
                    print(
                        f"Số tiền hoàn: {refund_money}"
                    )

                    break

            if found == False:
                print("Không tìm thấy sản phẩm")

        case 4:
            product_id = input(
                "Nhập mã sản phẩm cần giảm giá: "
            ).strip().upper()
            found = False
            for item in product_list:
                if item["product_id"] == product_id:
                    found = True
                    try:
                        discount = int(
                            input(
                                "Nhập phần trăm giảm giá: "
                            )
                        )
                    except ValueError:
                        print("Phải nhập số")
                        break
                    if discount < 0 or discount > 70:
                        print(
                            "Giảm giá chỉ từ 0 - 70%"
                        )
                        break
                    item["discount"] = discount
                    print(
                        "Cập nhật giảm giá thành công"
                    )
                    break
            if found == False:
                print("Không tìm thấy sản phẩm")
        case 5:
            product_id = input(
                "Nhập mã sản phẩm cần nhập thêm: "
            ).strip().upper()
            found = False
            for item in product_list:
                if item["product_id"] == product_id:
                    found = True
                    try:
                        quantity_add = int(
                            input(
                                "Nhập số lượng nhập thêm: "
                            )
                        )
                    except ValueError:
                        print("Dữ liệu sai")
                        break
                    if quantity_add <= 0:
                        print(
                            "Số lượng phải lớn hơn 0"
                        )
                        break
                    item["quantity"] += quantity_add
                    print(
                        "Nhập thêm hàng thành công"
                    )
                    break
            if found == False:
                print("Không tìm thấy sản phẩm")
        case 6:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")