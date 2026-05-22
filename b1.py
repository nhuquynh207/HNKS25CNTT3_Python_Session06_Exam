price = int(input("Nhập đơn giá của sản phẩm:"))
quantity =  int(input("Nhập số lượng sản phẩm:"))

sum=price*quantity

if sum >= 1000000:
    sum = sum*0.9
    print("Khách được giảm giá 10%!")
    
print("Số tiền khách cần phải trả:",sum)
