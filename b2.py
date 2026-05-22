password = "123456"
for i in range(3):
    input_pass = input("Vui lòng nhập mật khẩu:")
    if input_pass == password:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai,vui lòng nhập lại!")

    if i==2:
        print("Tài khoản đã bị khóa!") 