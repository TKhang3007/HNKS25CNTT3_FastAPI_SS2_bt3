# Input của bài toán là gì?
# Dữ liệu đầu vào là danh sách students.
# Mỗi sinh viên có các thông tin:
# id
# name
# status

# Output mong muốn là gì?
# API sẽ trả về danh sách các sinh viên có trạng thái "active".

# Điều kiện nào dùng để xác định sinh viên đang học?
# Một sinh viên được xem là đang học khi:
# student.get("status") == "active"
# Nghĩa là giá trị của trường status phải bằng "active".

# Các bước xử lý API GET /students/active
# Tạo một danh sách rỗng students_active.
# Duyệt qua từng sinh viên trong danh sách students.
# Kiểm tra nếu status của sinh viên bằng "active" thì thêm sinh viên đó vào students_active.
# Sau khi duyệt xong:
# Nếu students_active rỗng thì trả về thông báo "Không có sinh viên đang học" cùng danh sách rỗng.
# Nếu có dữ liệu thì trả về thông báo "Danh sách sinh viên đang học" và danh sách các sinh viên đang học.

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get('/students/active')
def get_student_active():
    students_active = []
    for student in students:
        if student.get("status") == "active":
            students_active.append(student)
    if students_active == []:
        return {"message": "Không có sinh viên đang học",
                "data": []
                }
    else:
        return {"message": "Danh sách sinh viên đang học",
                "data": students_active
                }