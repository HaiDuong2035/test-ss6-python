password = '123456'
count = 0
while True:
    input_pass = input('Nhập mật khẩu: ')

    if input_pass == password:
        print('Đăng nhập thành công')
        break
    elif count == 3:
        print('Tài khoản đã bị khóa')
        break
    else:
        print('Mật khẩu sai, vui lòng nhập lại')
        count += 1
