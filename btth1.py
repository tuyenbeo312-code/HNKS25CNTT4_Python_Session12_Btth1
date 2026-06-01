cart_items = [
    {"id": "P001", "name": "Dien thoai iPhone 15", "number": 1, "price": 25000000},
    {"id": "P002", "name": "Op lung Silicon", "number": 2, "price": 150000},
]

while True:
    print("""==========================================    
        SHOPEE CART MANAGEMENT SYSTEM 
==========================================
1. Xem chi tiết giỏ hàng & Tính tông tiền 
2. Thêm sản phẩm mới / Cộng dồn số lượng 
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
==========================================""")
    choice = input("Mời bạn chọn chức năng (1-5): ")
    match choice:
        case "1":
            if cart_items == []:
                print("Danh sách hiện tại đang rỗng")
                continue
            print("CHI TIẾT GIỎ HÀNG: ")
            print(
                f"{'STT':<5} | {'Mã SP' :<5} | {'Tên sản phẩm':<30} | {'Số lượng' :<5} | {'Giá':<10} | {'Thành tiền' :<10}"
            )
            print("-" * 83)
            total_quantity = 0
            total_amount = 0

            for index, item in enumerate(cart_items):
                amount = item["number"] * item["price"]
                print(
                    f"{index + 1 :<5} | {item['id']:<5} | {item['name']:<30} | {item['number']:<8} | {item['price']:<10,}Đ | {amount:,}Đ"
                )
                total_quantity += item["number"]
                total_amount += amount
            print("-" * 83)

            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"=> TỔNG SỐ TIỀN THANH TOÁN: {total_amount:,}Đ")
        case "2":
            new_id = input("Nhập mã sản phẩm: ").strip().upper()
            new_name = input("Nhập tên sản phẩm: ").strip()
            new_number = int(input("Nhập số lượng sản phẩm: "))
            new_price = int(input("Nhập giá của sản phẩm: "))

            if new_number < 0 and new_price <= 0:
                print("Số lượng sản phẩm phải > 0 và Giá sản phẩm phải >= 0 ")
            else:
                found = False
                for item in cart_items:
                    if new_id == item["id"]:
                        item["number"] += new_number
                        found = True
                        print("Đã cộng dồn số lượng sản phẩm")
                        break
                if found == False:
                    new_item = {
                        "id": new_id,
                        "name": new_name,
                        "number": new_number,
                        "price": new_price,
                    }
                    cart_items.append(new_item)
                    print("Đã thêm sản phẩm mới")
        case "3":
            update_item_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            new_number = int(input("Nhập vào số lượng sản phẩm cần thay đổi: "))

            if new_number <= 0:
                print("Lỗi! Số lượng sản phẩm không hợp lệ")
            else:
                found = False
                for item in cart_items:
                    if update_item_id == item["id"]:
                        item["number"] = new_number
                        found = True
                        print("Đã cập nhật số lượng sản phẩm")
                        break
                if found == False:
                    print("Mã sản phẩm không tồn tại")
        case "4":
            delete_id = input("Nhập mã sản phẩm cần xóa: ").upper()

            found = False

            for item in cart_items:
                if item["id"] == delete_id:
                    cart_items.remove(item)
                    found = True
                    print("Xóa sản phẩm thành công.")
                    break

            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 5:
            print("Thoát chương trình")
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn ")
