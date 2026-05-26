branch_names = ["Nhà Thờ","Bà Triệu","Nguyễn Du","Landmark 81","Trần Hưng Đạo"]
daily_revenues = [15500000,28000000,9200000,45000000,11000000]
target_achieved = [True,True,False,True,False]

while True:
    print("\n1.Báo cáo")
    print("2.Cao nhất / Thấp nhất")
    print("3.Cơ sở không đạt")
    print("4.Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        for i in range(len(branch_names)):

            status = "Đạt"
            if target_achieved[i] == False:
                status = "Không đạt"

            print(branch_names[i], daily_revenues[i], status)

        print("Tổng:", sum(daily_revenues))


    elif choice == "2":

        max_index = daily_revenues.index(max(daily_revenues))
        min_index = daily_revenues.index(min(daily_revenues))

        print("Cao nhất:",
              branch_names[max_index],
              max(daily_revenues))

        print("Thấp nhất:",
              branch_names[min_index],
              min(daily_revenues))


    elif choice == "3":

        failed_branches = []

        for i in range(len(target_achieved)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])

        print(failed_branches)


    elif choice == "4":
        print("Tạm biệt")
        break


    else:
        print("Lựa chọn không hợp lệ")