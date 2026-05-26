# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# input: id (str), name (str), department (str)
# output: hợp lệ -> in phiếu hồ sơ hợp lệ, không hợp lệ -> cảnh báo
# Đề xuất giải pháp: Cách sử dụng vòng lặp, kiểm tra dữ liệu hợp lệ và in phiếu.
# dùng for lặp 3 nv range(1, 4), bẫy 1 -> strip() xóa khoảng trắng, bẫy 2 -> strip() == "" với id và tên
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# lặp 1 đến 3 -> nhập id, tên, phòng ban -> nếu id hoặc tên rỗng: in cảnh báo và bỏ qua in
# phiếu hồ sơ -> nếu hợp lệ: in phiếu hồ sơ

# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý Edge cases:
# Nếu Mã nhân viên hoặc Họ tên bị bỏ trống hoặc chỉ chứa khoảng trắng → Hiển thị cảnh báo lỗi rõ ràng và không in phiếu.
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment.
# Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.

for i in range (1, 4):
    print(f'--- Nhập thông tin nhân viên số {i} ---')
    id = input('Nhập mã nhân viên: ')
    name = input('Nhập tên nhân viên: ')
    department = input('Nhập phòng ban: ')

    if id.strip() == '' or name.strip() == '':
        print('\n CẢNH BÁO: Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này \n')
    else:
        print('\n --- PHIẾU HỒ SƠ ĐIỆN TỬ ---')
        print(f'Mã nhân viên: {id}')
        print(f'Họ tên: {name}')
        print(f'Phòng ban: {department}')
        print('------------------------------------ \n')

print('Hoàn tất quá trình')