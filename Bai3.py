students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def find_student_by_id(student_list, student_id):
    search_id = student_id.strip().upper()

    for student in student_list:
        if student["student_id"] == search_id:
            return student

    return None


def display_students(student_list):
    number = 1
    for student in student_list:
        print(f"{number}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']} ")
        number += 1

def add_student(student_list):      
    student_id = input("Mã Học Viên: ").upper().strip()
    full_name = input("Tên Học viên: ").title().strip()
    while True: 
        math = float(input("Nhập Điểm Toán: "))
        english = float(input("Nhập Điểm Anh: "))

        if 0 <= math <= 10 and 0 <= english <= 10:
            break
        else:
            print("Điểm số phải từ 0 đến 10. Vui lòng nhập lại!")

    print("Đã Thêm học sinh mới vào danh sách !!")
    
    new_student = {
        "student_id": student_id,
        "name": full_name,
        "math_score": math,
        "english_score": english
    }

    student_list.append(new_student)

def update_score(student_list):
    search_id_update = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    student = find_student_by_id(student_list, search_id_update)
    
    if student is None:
        print(f"Không tìm thấy học viên !!")
        return

    while True:
        math_input = float(input("Nhập điểm Toán mới: "))
        
        if 0 <= math_input <= 10:
            student['math_score'] = math_input 
            break
        else:
            print("Điểm phải nằm trong khoảng từ 0 đến 10!")

    while True:
        english_input = float(input("Nhập điểm Tiếng Anh mới: "))
        
        if 0 <= english_input <= 10:
            student['english_score'] = english_input 
            break
        else:
            print("Điểm phải nằm trong khoảng từ 0 đến 10!")

    print(f"Cập nhật điểm thành công cho học viên!")

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên trống!")
        return

    print("\n--- KẾT QUẢ XẾP LOẠI HỌC VIÊN ---")
    
    for student in student_list:
        math_score = student['math_score']
        english_score = student['english_score']
        
        average_score = (math_score + english_score) / 2
        
        rank = get_rank(average_score)
        
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {average_score:.2f} | Xếp loại: {rank}")


while True:
    print()
    print(f"""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình""")
    choice = int(input("Nhập lựa chọn của bạn: "))

    if choice == 1:
        display_students(students)
    elif choice == 2:
        add_student(students)
    elif choice == 3:
        update_score(students)
    elif choice == 4:
        evaluate_students(students)
    elif choice == 5:
        print("Thoát chương trình !!")
        break
    else:
        print("Nhập lại lựa chọn của bạn")