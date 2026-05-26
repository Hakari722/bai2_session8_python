# Khởi tạo:
#     product_description = ""
#     keyword_list = []
#     discount_codes = []

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu lựa chọn không phải số:
#         Báo lỗi
#         Tiếp tục

#     Chuyển lựa chọn sang int

#     match choice:

#         case 1:
#             Nhập tên shop
#             Kiểm tra rỗng

#             Nhập tên sản phẩm
#             Nhập mô tả
#             Kiểm tra mô tả rỗng

#             Nhập danh mục
#             Nhập từ khóa

#             Chuẩn hóa dữ liệu

#             Hiển thị thống kê

#         case 2:
#             Nhập tên shop
#             Chuẩn hóa tên shop
#             Hiển thị kết quả

#         case 3:
#             Nhập mã giảm giá

#             Kiểm tra:
#                 - Không rỗng
#                 - Không chứa khoảng trắng
#                 - Độ dài 6-12
#                 - Viết hoa
#                 - Chỉ chứa chữ và số
#                 - Bắt đầu bằng SALE

#             Nếu hợp lệ:
#                 Thêm vào danh sách

#         case 4:
#             Kiểm tra mô tả đã tồn tại chưa

#             Nhập từ khóa cần tìm
#             Nhập từ khóa thay thế

#             Nếu tồn tại:
#                 Replace
#                 Count
#                 Hiển thị kết quả

#             Ngược lại:
#                 Thông báo không tìm thấy

#         case 5:
#             Thoát chương trình

#         case _:
#             Báo lỗi menu


product_description = ""
keyword_list = []
discount_codes = []

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5")
        continue

    choice = int(choice)

    match choice:
        case 1:
            shop_name = input("Nhập tên shop: ").strip()
            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue
            product_name = input("Nhập tên sản phẩm: ")
            description = input("Nhập mô tả sản phẩm: ")
            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            category = input("Nhập danh mục sản phẩm: ")
            keywords = input(
                "Nhập danh sách từ khóa tìm kiếm (cách nhau bằng dấu phẩy): "
            )
            clean_shop_name = shop_name.strip()
            clean_product_name = product_name.strip().title()
            clean_description = description.strip()
            clean_category = category.strip().lower()
            keyword_list = keywords.split(",")
            clean_keywords = []
            for keyword in keyword_list:
                clean_keywords.append(keyword.strip())
            keyword_list = clean_keywords
            product_description = clean_description
            description_length = len(clean_description)
            keyword_count = len(keyword_list)
            lower_description = clean_description.lower()
            upper_description = clean_description.upper()
            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print("Tên shop:", clean_shop_name)
            print("Tên sản phẩm:", clean_product_name)
            print("Mô tả sản phẩm:", clean_description)
            print("Độ dài mô tả:", description_length)
            print("Danh mục sản phẩm:", clean_category)
            print("Danh sách từ khóa:", keyword_list)
            print("Số lượng từ khóa:", keyword_count)
            print("Mô tả chữ thường:", lower_description)
            print("Mô tả chữ hoa:", upper_description)
        case 2:
            shop_name = input("Nhập tên shop: ")
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            original_shop_name = shop_name
            normalized_shop = shop_name.strip().lower()
            normalized_shop = "-".join(normalized_shop.split())
            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop
            print("\n===== CHUẨN HÓA TÊN SHOP =====")
            print("Tên shop ban đầu:", original_shop_name)
            print("Tên shop sau chuẩn hóa:", normalized_shop)

 
        case 3:

            discount_code = input("Nhập mã giảm giá cần kiểm tra: ").strip()
            if discount_code == "":
                print("Mã giảm giá không được rỗng")
                continue
            if " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
                continue
            if len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
                continue
            if not discount_code.isupper():
                print("Mã giảm giá phải viết hoa toàn bộ")
                continue
            if not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
                continue
            if not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")
                continue
            print("Mã giảm giá hợp lệ")
            discount_codes.append(discount_code)
            print("Danh sách mã giảm giá hiện tại:")
            print(discount_codes)
        case 4:
            if product_description == "":
                print("Chưa có mô tả sản phẩm để tìm kiếm")
                continue
            find_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")
            if find_keyword in product_description:
                keyword_count = product_description.count(
                    find_keyword
                )
                new_description = product_description.replace(
                    find_keyword,
                    replace_keyword
                )
                print("\n===== KẾT QUẢ THAY THẾ =====")
                print("Số lần xuất hiện của từ khóa:")
                print(keyword_count)
                print("Mô tả sau khi thay thế:")
                print(new_description)
            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5")