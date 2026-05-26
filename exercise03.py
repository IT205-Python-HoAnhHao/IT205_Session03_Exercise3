#input 
# mã nhân viên (kiển chữ string)
# họ và tên nhân viên (kiểu chữ string)
# phòng ban công tác (kiểu chữ string)

# #output
# nếu dữ liệu lỗi(trống hoặc chỉ có khoảng trắng): iin ra dòng thông báo:
# Cảnh báo dữ liệu tên hoặc mã không hợp lệ! Hủy khởi tạo hồ sơ cho nhân viên này
# nếu dữ liệu đúng: in ra "Phiếu hồ sơ nhân sự điện tử"


#Đề xuất giải pháp: Cách sử dụng vòng lặp, kiểm tra dữ liệu hợp lệ và in phiếu:
# cách kiểm tra dữ liệu trống hoặc toàn khoảng trắng, sử dụng hàm .strip() hàm này sẽ xóa toàn bộ dấu cách thừa, nếu sau khi xóa mà chữ bị rỗng là dữ liệu đó vi phạm bẫy dữ liệu (Edge Cases)
# Xử lý: sử dụng if/else lồng bên trong vòng lặp for, nếu vi phạm điều kiện lỗi của mã nhân viên hoặc họ tên, hệ thống lập tưc in cảnh báo bà không in ra phiếu.



#Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình:
"""
lặp 3 lần tương ứng 3 nhân viên:
    nhập mã nhân viên, họ tên , phòng ban 
    xóa khoảng trắng thừa của mã nhân viên và họ tên

    Nếu mã nhân viên bằng rỗng hoặc họ tên bằng rỗng thì:
        ỉn ra dòng cảnh báo hủy khỏi tạo hồ sơ
    Ngược lại (dữ liệu hợp lệ) :
        in ra phiếu hồ sơ nhân sự điện tử 
"""

# triển khai code:
print("---Hệ thống khởi tạo hồ sơ nhân sự tự động")

for i in range(1, 4):
    print("Nhập thông tin nhân viênn: ",i)

    ma_vn = input("Nhập mã nhân viên (ví dụ: nv001): ")
    ho_ten = input("Nhập họ và tên nhân viên: ")
    phong_ban = input("Nhập phòng ban công tác: ")

    ma_vn_clean = ma_vn.strip()
    ho_ten_clean = ho_ten.strip()

    if ma_vn_clean == "" or ho_ten_clean == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy khởi tạo hồ sơ cho nhân viên này.")
    else:
        print("====PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ====")
        print("Mã nhân viên:", ma_vn_clean)
        print("Họ và tên:", ho_ten_clean)
        print("Phòng ban:",phong_ban.strip())
        print("Trạng thái: Onboarding Thành Công ")
print("Chương trìn hoàn thành quản lý 3 nhân viên!")