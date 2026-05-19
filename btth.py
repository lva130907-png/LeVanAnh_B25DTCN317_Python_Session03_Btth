""" 
    Nhập số lượng nhân viên
    sau đó nhập thôg tin nhân viên:
        + tên
        + số ngày đi làm
            +kiểm tra số ngày đi làm
            + dưới 70: hiển thị cần cải thiện chuyên cần
            + trên 20: nhân viên chuyên cần tốt
 """

while True:
    count = int(input("Nhập số lượng nhân viên"))
    for i in range (1, count+1):
        print(f"Nhập thông tin nhân viên thứ {i}: ")
        name = input("Nhập tên nhân viên: ")
        work_day = int(input("Nhập số ngày đi làm: "))
        if work_day >=20:
            print("nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")
        print(f"Thông tin nhân viên thứ {i}: tên {name} , ngày làm việc {work_day}")
    choose = input("Bạn có muốn tiếp tục y/n: ")
    if choose != "y":
        print("Chương trình kết thúc")
        break