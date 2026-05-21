branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):

    total_students = 0

    print(f"Chi nhánh {branch}")

    for classroom in range(1, class_count + 1):
        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")
    """ 
    1. Phân tichs
    - Vì sao Chi nhánh 1 hiển thị đúng 83 học viên?
    vì ban đầu total_students = 0 nên khi chi nhánh 1 nhập 30 - > total_students = 30, 25 -> total = 55, 28 -> total = 83
    - Vì sao Chi nhánh 2 đúng là 60 nhưng hệ thống hiển thị 143 học viên?
    vì sau chi nhánh 1 total_students = 83, nên khi chi nhánh 2 nhập vào đã cộng dồn dữ liệu
    - Vì sao Chi nhánh 3 đúng là 97 nhưng hệ thống hiển thị 240 học viên?
    do tiếp tục cộng dồn dữ liệu sau chi nhánh 2
    
    """