password = "123456"
for i in range(3):
    input_pass = input("Vui lòng nhập mật khẩu: ")
    if input_pass == password:
        print("Đăng nhập thành công!")
        break
    else:
        if i == 2:
            print("Tài khoản đã bị khóa!")
        else:
            print(f"Mật khẩu sai! Bạn còn {2 - i} lần thử.")
