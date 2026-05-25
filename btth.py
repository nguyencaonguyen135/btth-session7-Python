raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    choice = input('''
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): 
''').strip()
    
    match choice:
    
        case "1":
            print(raw_input)

        case "2":
            parts = raw_input.split(";")
            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()
            
            current_year = "2026"
            age = int(current_year) - int(birth_year) 

            print()
            print("=" * 30)
            print("[Kết quả chuẩn hóa dữ liệu]")
            print(f"Họ và tên:{full_name}")
            print(f"Tuổi hiện tại:{age}")
            print("=" * 30)

        case "3":
            parts = raw_input.split(";")
            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()
            part_name = full_name.split(" ")

            first_name = part_name[0]
            middle_name = part_name[1]
            last_name = part_name[2]
            
            print()
            print("=" * 30)
            print("THẺ THÀNH VIÊN MỚI")
            print(f"Họ và tên: {full_name}")
            print(f"Mã ID    : {last_name.upper() + birth_year[-2:]}")
            print(f"Email    : {first_name.lower()[:1] + middle_name.lower()[:1] + last_name.lower()}@company.com")
            print("=" * 30)

        case "4":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")
