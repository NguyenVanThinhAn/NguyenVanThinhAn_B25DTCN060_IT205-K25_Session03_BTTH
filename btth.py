running = True

while running:
    loop_times = int(input("Nhập số nhân viên mới trong tháng này "))

    while loop_times <= 0:
        loop_times = int(input("Nhập lại số nhân viên mới trong tháng này "))

    for v in range(loop_times):
        employe_fullname = input("Nhập họ tên nhân viên ")
        work_days = int(input("Nhập số ngày đi làm "))

        print("\nThông tin nhân viên")
        print("Tên nhân viên:",employe_fullname)
        print("Số ngày đi làm:",work_days)
        print(f"{"Nhân viên chuyên cần tốt" if work_days > 20 else "Cần cải thiện chuyên cần"}")

    print("Bạn muốn tiếp tục?")
    running = True if input("Có muốn tiếp tục không(y/n): ") == "y" else False