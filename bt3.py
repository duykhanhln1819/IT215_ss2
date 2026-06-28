# Phần 1: Báo cáo phân tích
# 1. Input của bài toán là gì?

# Input là danh sách sinh viên:

# students = [
#     {"id": 1, "name": "An", "status": "active"},
#     {"id": 2, "name": "Binh", "status": "inactive"},
#     {"id": 3, "name": "Cuong", "status": "active"},
#     {"id": 4, "name": "Dung", "status": "pending"}
# ]

# Mỗi sinh viên gồm các thuộc tính:

# id: Mã sinh viên
# name: Tên sinh viên
# status: Trạng thái học tập
# 2. Output mong muốn là gì?

# Khi gọi API:

# GET /students/active

# API trả về một đối tượng JSON gồm:

# message: Thông báo kết quả.
# data: Danh sách các sinh viên có trạng thái "active".

# Ví dụ:

# {
#     "message": "Danh sách sinh viên đang học",
#     "data": [
#         {
#             "id": 1,
#             "name": "An",
#             "status": "active"
#         },
#         {
#             "id": 3,
#             "name": "Cuong",
#             "status": "active"
#         }
#     ]
# }
# 3. Điều kiện nào dùng để xác định sinh viên đang học?

# Sinh viên được xem là đang học khi:

# student["status"] == "active"

# Chỉ những sinh viên có giá trị status bằng "active" mới được đưa vào kết quả.

# 4. Các bước xử lý API GET /students/active
# Khởi tạo API bằng FastAPI.
# Khai báo endpoint:
# GET /students/active
# Duyệt toàn bộ danh sách students.
# Lọc các sinh viên có:
# status == "active"
# Kiểm tra kết quả:
# Nếu có sinh viên đang học thì trả về thông báo và danh sách.

# Nếu không có thì trả về:

# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
# Phần 2: Triển khai code
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():
    active_students = [
        student for student in students
        if student["status"] == "active"
    ]

    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }