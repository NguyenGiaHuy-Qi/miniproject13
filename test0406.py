vehicles =[]
next_id = 1
while True:
   print("=========================================")
   print("  QUẢN LÍ BÃI XE - SMART PARKING SYSTEM  ")
   print("=========================================")
   print("1.Thêm xe mới vào bãi")
   print("2.Hiển thị danh sách xe trong bãi")
   print("3.Xóa xe khỏi bãi(khi xe ra)")
   print("4.Thoát chương trình")
   choice = int(input("Nhập lựa chọn của bạn (1-4):"))
   if choice == 1:
    while True:
        vehicle_type = input ("Nhập loại xe: ")
        if vehicle_type:
            break
        print("Loại xe ko dc bỏ trống")
    while True:
        owner = input("Nhập chủ xe: ")
        if owner:
            break
        print("CHủ xe ko dc để trống")
    vehicle = {
        "id" : next_id,
        "type" : vehicle_type,
        "owner" : owner
    }
    vehicles.append(vehicle)
    print("Đã thêm xe thành công")
    next_id += 1
   elif choice == 2:
    if len(vehicles) == 0:
        print("Bãi xe hiện đang trống")
    else:
        print(f"{'ID':<5}|{'Loại xe':<20}|{'Chủ xe':<25}")
        print("-"*40)
        for vehicle in vehicles:
                print(
                    "{:<5}|{:<20}|{:<25}".format(
                        vehicle["id"],
                        vehicle["type"],
                        vehicle["owner"]
                    )
                )
   elif choice == 3:
    delete = input("Nhập ID xe cần xóa:")
    found = False
    for vehicle in vehicles:
        if vehicle[id] == delete:
            vehicles.remove(vehicle)
            print("Đã xóa thành công")
            found = True
            break
    if not found:
        print("Ko tìm thấy ID xe")
   else:
    print("Hello tạm biệt")
    break