raw_input = "   nGuyen vaN aN  ;  2004   "


while True : 
    print("=== HỆ THỐNG XỬ LÍ THÀNH VIÊN ===")
    print("1.Hiển thị chuỗi dữ liệu gốc ")
    print("2.Chuẩn hoá hộ tên và tính tuổi")
    print("3.Tạo Mã ID và Email tự động ")
    print("4.Thoát chương trình")
    print("============================")
    choice = int(input('Nhập lựa chọn của bạn (1-4): '))
    match choice: 
        case 1 : 
            print('chuỗi dữ liệu gốc hiện tại ')
            print(f'dữ liệu tho {raw_input}')
        case 2 : 
            parts = raw_input.split(";")
            name = parts[0].strip().title()
            age = 2026-int(parts[1])

            print("[KẾT QUẢ CHUẨN HOÁ DỮ LIỆU]")
            print("Họ và tên :", name)
            print("tuổi hiện tại :",age)
        case 3 : 
            parts = raw_input.split(";")
            full_name = parts[0].strip().title()
            birth_year = (parts[1]).strip()

            name_parts = full_name.split()
            # tách họ và tên

            first_name = name_parts[0]
            middle_name = name_parts[1]
            last_name = name_parts[2]

            # tạo email 
            email = (first_name[0] + middle_name[0] + last_name[0]).lower() + "@company.com"

            # tạo mã 
            member_id = last_name.upper() + birth_year[-2:]
            

            print("================================")
            print("THẺ THÀNH VIÊN MỚI")
            print("================================")
            print(f"Họ và tên :   {full_name}")
            print(f"Mã ID     :   {member_id}")
            print(f"Email     :   {email}")
        case 4 : 
            print("chương trình đã dừng lại ")
            break 
        case _: 
            print("lựa chọn không hợp lệ , vui lòng nhập lại!")


           

   
