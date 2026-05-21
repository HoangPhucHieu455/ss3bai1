
print("_____phần mềm tính tổng quỹ lương____")
total_budget =0 
for employee_number in range (1,4):
    print(f"Đang xử lí nhân viên số : {employee_number}")
    salary = int(input("Nhập vào lương cuả nhân viên : "))
    total_budget = total_budget + salary ;
print(f"Tổng quỹ lương là: {total_budget}")
#việc tạo biến total_budget  =0 sẽ reset lại giá trị sau mỗi lần lặp hệ thống gây ra lỗi nghiêm trọng ở đầu bài 