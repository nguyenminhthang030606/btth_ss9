branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] #("Đơn vị: VNĐ")
target_achieved = [True, True, False, True, False] #(True là Đạt chỉ tiêu, False là Không đạt)
total_revenue = 0
while True:
    choice = int(input("""===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): _"""))
    match choice:
        case 4:
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        case 1:
                print("BÁO CÁO DOANH THU TỔNG HỢP")
                print(f"{'Chi nhánh':<25}| {'Doanh thu':<15}| {'Đạt chỉ tiêu':<10}")
                print("-"*50)
                for index , value in enumerate(branch_names,start=0):
                    name = branch_names[index]
                    revenue = daily_revenues[index]
                    total_revenue = total_revenue + daily_revenues[index]
                    if target_achieved[index] == True:
                        target = "Đạt"
                    else:
                        target = "Không đạt"
                    print(f"{name:<24} | {revenue:<14} | {target:<10}")
                print("-"*50)
                print(f"TỔNG DOANH THU CỦA CỬA HÀNG LÀ: {total_revenue}")
        case 2:
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)
            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)
            print("THỐNG KÊ CHI NHÁNH CÓ DOANH THU CAO NHẤT VÀ THẤP NHẤT")
            print(f"Chi nhánh có doanh thu CAO NHẤT: {branch_names[max_index]}  ({max_revenue} VNĐ)")
            print(f"Chi nhánh có doanh thu THẤP NHẤT: {branch_names[min_index]}  ({min_revenue} VNĐ)")
        case 3:
            failed_branches = []
            for index,target in enumerate(target_achieved):
                if target_achieved[index] == False:
                    failed_branches.append(branch_names[index])
            print("------DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC")
            print(failed_branches)
              