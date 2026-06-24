class CourseRegistration:
    def __init__(self, id, student_name, course_name, tuition_fee, discount, extra_fee):
        self.id = id
        self.student_name = student_name
        self.course_name = course_name
        self.tuition_fee = tuition_fee
        self.discount = discount
        self.extra_fee = extra_fee
        self.total_fee = 0
        self.fee_type = ""
        self.calculate_total_fee()
        self.classify_fee()

    def calculate_total_fee(self):
        self.total_fee = self.tuition_fee - self.discount + self.extra_fee

    def classify_fee(self):
        if self.total_fee < 3000000:
            self.fee_type = "Thấp"
        elif self.total_fee < 7000000:
            self.fee_type = "Trung bình"
        elif self.total_fee < 15000000:
            self.fee_type = "Cao"
        else:
            self.fee_type = "Rất cao"

class CourseRegistrationManager:
    def __init__(self):
        self.registrations = []

    def add_registration(self):
        while True:
            id = input("Nhập vào mã đăng ký: ").strip().lower()
            if not id:
                print("Mã đăng ký không được để trống")
                continue
            check = False
            for course in self.registrations:
                if course.id == id:
                    check = True
                    break
            if check:
                print("Mã đăng ký đã tồn tại")
            else:
                break
        while True:
            student_name = input("Nhập vào tên học viên: ").strip()
            if student_name:
                break
            print("Tên học viên không được để trống")
        while True:
            course_name = input("Nhập vào tên khóa học: ")
            if course_name:
                break 
            print("Tên khóa học không được để trống")
        while True:
            try: 
                tuition_fee = float(input("Nhập vào học phí gốc: "))
                if tuition_fee <= 0:
                    print("Học phí gốc phải lớn hơn 0")
                    continue
                discount = float(input("Nhập vào số tiền giảm giá: "))
                if discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0")
                    continue
                extra_fee = float(input("Nhập vào phụ phí: "))
                if extra_fee < 0:
                    print("Phụ phí phải lớn hơn hoặc bằng 0")
                    continue
                new_course = CourseRegistration(id, student_name, course_name, tuition_fee, discount, extra_fee)
                self.registrations.append(new_course)
                print("Đã thêm thành công")
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
            
    def show_all(self):
        if not self.registrations:
            print("Hiện không có khóa học nào")
            return
        print(f"{"Mã đăng ký":<15} | {"Họ tên học viên":<25} | {"Tên khóa học":<18} | {"Học phí gốc":<15} | {"Giảm giá":<15} | {"Phụ phí":<15} | {"Tổng học phí":<15} | {"Phân loại học phí"}")
        for course in self.registrations:
            print(f"{course.id:<15} | {course.student_name:<25} | {course.course_name:<18} | {course.tuition_fee:<15} | {course.discount:<15} | {course.extra_fee:<15} | {course.total_fee:<15} | {course.fee_type}")
    
    def update_registration(self):
        id = input("Nhập vào mã đăng ký: ").strip()
        for course in self.registrations:
            if course.id == id:
                while True:
                    try:
                        tuition_fee = float(input("Nhập vào học phí gốc: "))
                        if tuition_fee <= 0:
                            print("Học phí gốc phải lớn hơn 0")
                            continue
                        discount = float(input("Nhập vào số tiền giảm giá: "))
                        if discount < 0:
                            print("Giảm giá phải lớn hơn hoặc bằng 0")
                            continue
                        extra_fee = float(input("Nhập vào phụ phí: "))
                        if extra_fee < 0:
                            print("Phụ phí phải lớn hơn hoặc bằng 0")
                            continue
                        self.tuition_fee = tuition_fee
                        self.discount = discount
                        self.extra_fee = extra_fee
                        self.calculate_total_fee()
                        self.classify_fee()
                        print("Cập nhật dữ liệu thành công")
                        break
                    except ValueError:
                        print("Dữ liệu không hợp lệ")
        print("Không tìm thấy")
    
    def delete_registration(self):
        id = input("Nhập vào mã đăng ký: ").strip()
        for course in self.registrations:
            if course.id == id:
                while True:
                    confirm = input("Xác nhận xóa Y/N").lower()
                    if confirm == "y":
                        self.registrations.remove(course)
                        print("Đã xóa")
                        return
                    elif confirm == "n":
                        print("Đã hủy xóa")
                        return
                    else:
                        print("Không hợp lệ")
                        continue
        print("Không tìm thấy")



def menu():
    print("================= MENU ===============")
    print("1. Hiển thị danh sách đăng ký khóa học")
    print("2. Thêm đăng ký khóa học mới")
    print("3. Cập nhật học phí")
    print("4. Xóa đăng ký khóa học")
    print("5. Tìm kiếm đăng ký")
    print("6. Thoát")
    print("======================================")
    
def main():
    manager = CourseRegistrationManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_registration()
            case "3":
                manager.update_registration()
            case "4":
                manager.delete_registration()
            case "5":
                print
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý khóa học!")
                break
            case _:
                print("Lựa chọn không hợp lệ")
if __name__ == "__main__":
    main()