total_product = 0
count = 0
while True:
    quantity_product = int(input("Nhập số lượng sản phẩm của thùng:"))
    if quantity_product < 0:
        print("Số lượng không hợp lệ,bỏ qua thùng này !")
    elif quantity_product==0:
        print("Đã kiểm đếm xong")
        break
    elif quantity_product > 0:
        count +=1
        total_product +=quantity_product

print("Tổng số thùng hàng hợp lệ đã đếm:",count)
print("Tổng số lượng sản phẩm thu được:",total_product)
