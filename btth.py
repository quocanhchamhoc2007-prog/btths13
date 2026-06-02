grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
] 
print('''
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
''')
def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-" * 71)

    for student in book:
        student_id = student["id"]
        name = student["name"]

        math_score = student["info"][0]
        english_score = student["info"][1]

        average = (math_score + english_score) / 2

        print(f"{student_id:<6} | "
              f"{name:<20} | "
              f"{math_score:<10} | "
              f"{english_score:<9} | "
              f"{average:.2f}")

    print("-" * 71)
def add_student(books) :
    tim_thay = False
    new_id = input("nhập mã sinh viên mới  ").strip().upper()
    for i in grade_book :
        if i['id'] == new_id :
            print("lỗi đã có sinh viên này rồi vui lòng nhập mã khác")
            tim_thay = True
    if not tim_thay :
        new_name = input("nhập tên sinh viên mới").strip().title()
        score_match = float(input("nhập điểm toán cho sinh viên"))
        score_english = float(input("nhập điểm tiếng anh cho sinh viên"))
        new_books = {
            'id' : new_id ,
            'name' : new_name ,
            'info': [score_match, score_english],
        }
        grade_book.append(new_books)
        print("đã thêm sinh viên thành công")
def update_scores(books) :
    tim_thay = False
    id_update = input("Nhập mã học sinh cần cập nhật").strip().upper()
    for i in grade_book :
        if i['id'] == id_update :
            new_math = float(input("nhập điểm toán mới cho sinh viên"))
            new_enghlish = float(input("nhập điểm tiếng anh mới cho sinh viên"))
            i['info'][0] = new_math
            i['info'][1] = new_enghlish
            print("đã cập nhật điểm cho sinh viên thành công")
            tim_thay = True
    if not tim_thay :
        print("không tìm thấy sinh viên cần cập nhật")
def delete_student(books) :
    tim_thay = False
    remove_id = input("nhập id cần xoá").strip().upper()
    for i in grade_book :
        if i['id'] == remove_id :
            grade_book.remove(i)
            print(f"xoá thành công sinh viên {i}")
            tim_thay = True
    if not tim_thay :
        print("không tìm thấy sinh viên này")
while True:
    choice = input("vui lòng chọn (1-5)")
    match choice : 
        case "1" :
            display_grades(grade_book)
        case "2" :
            add_student(grade_book)
        case "3" :
            update_scores(grade_book)
        case "4" :
            delete_student(grade_book)
        case "5" :
            print("thoát chương trình")
            break
        case _ :
            print("chỉ được phép chọn từ 1 -5")