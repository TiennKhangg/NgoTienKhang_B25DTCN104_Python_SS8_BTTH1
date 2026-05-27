while True:
    print("Hệ Thống Quản Lý Nội Dung TikTok")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    choice = int(input("Mời bạn chọn chức năng (1-5): "))
    match choice:
        case 1:
            user_name = str(input("Nhập tên tài khoản người dăng video: ")).strip()
            if user_name.strip == " ":
                print("Tên tài khoản không được dể trống")
                continue
            else:
                titel = str(input("Nhập tiêu đề video: "))
                describe = str(input("Nhập mô tả video: "))
                hashtag = str(input("Nhập hashtag ( cách nhau bởi dấu phẩy ): "))
                parts = user_name + "|" + titel + "|" + describe + "|" + hashtag
                describe_vip = describe.strip().split(" ")
                hashtag_vip = hashtag.strip().split(",")
                print(f"{user_name}")
                print(f"{titel.strip().title()}")
                print(f"{describe.strip()}")
                print(f"ĐỘ dài mô tả video : {len(describe)}")
                print(f"Số lượng từ trong mô tả video : {len(describe_vip)}")
                print(f"Danh sách hashtag : {hashtag.strip()}")
                print(f"Số lượng hashtag : {len(hashtag_vip)}")
                print(f"Mô tả video được chuyển toàn bộ sang chữ thường : {describe.lower()}")
                print(f"Mô tả video được chuyển toàn bộ sang chữ hoa : {describe.upper()}")
        case 2:
            if user_name not in locals():
                print("Vui lòng nhập thông tin video trước")
            else:
                user_name_vip = "@" + user_name
                print(f"Tên tài khoản ban đầu : {user_name}")
                print(f"Tên tài khoản sau khi được chuẩn hóa : {user_name_vip}")
        case 3:
            found = False
            if hashtag.strip() == " ":
                found = True
                print("Hashtag không được rỗng")
            elif not hashtag.startswith("#"):
                found = True
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif " " in hashtag:
                found = True
                print("Hashtag không được chứa khoảng trắng")
            elif len(hashtag) <= 2:
                found = True
                print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
            elif not hashtag.startswith("#") and hashtag[1:].replace("_", "").isalnum():
                found = True
                print("Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
            if found == False:
                print("Hashtag hợp lệ")

        case 4:
            keyword = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ thay thế: ")

            if "describe" not in locals():
                print("Vui lòng nhập thông tin video trước")
            else:
                new_describe = describe.replace(keyword, replace_word)

                print("Mô tả sau khi thay thế:")
                print(new_describe)
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, nhập lại ( 1 - 5 ): ")