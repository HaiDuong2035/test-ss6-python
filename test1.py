price = float(input('Nhập vào đơn gái của 1 sản phẩm: '))
amount = int(input('Nhập số lượng mua: '))
total_price = price * amount
if total_price >= 1000000:
    total_price = total_price * 0.9
print(f'Số tiền cần thanh toán: {total_price}')