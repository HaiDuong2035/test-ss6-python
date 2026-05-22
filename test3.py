total_boxes = 0
total_products = 0
while True:
    product_amount = int(input(f'Nhập số lượng sản phẩm: '))

    if product_amount < 0:
        print('Số lượng không hợp lệ, bỏ qua thùng này')
        continue
    elif product_amount == 0:
        print('Kết thúc quá trình nhập')
        break
    else:
        print('Thêm thùng hàng thành công')
        total_products += product_amount
        total_boxes += 1
print(f'Tổng số thùng hàng hợp lệ đã đếm: {total_boxes}')
print(f'Tổng số lượng sản phẩm thu được: {total_products}')