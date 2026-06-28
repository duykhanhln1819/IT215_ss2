# (1) Phân tích lỗi
# a. Trace luồng xử lý khi gọi /getStudents

# Khi người dùng truy cập:

# GET /getStudents

# Quá trình xử lý diễn ra như sau:

# Client (Frontend/Postman/Browser) gửi HTTP GET đến:
# /getStudents
# FastAPI tìm route
# @app.get("/getStudents")
# Gọi hàm
# def get_students():
# Hàm trả về
# return "Danh sach sinh vien: " + str(students)
# FastAPI gửi kết quả về client dưới dạng
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"

# Đây không phải là JSON Array, mà chỉ là một chuỗi (string).

# b. Vì sao FastAPI không nên trả về String?

# Frontend thường mong đợi dữ liệu như:

# [
#     "An",
#     "Binh",
#     "Cuong"
# ]

# để có thể xử lý như:

# students.forEach(...)

# Nhưng API hiện tại trả về

# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"

# Đây chỉ là một chuỗi văn bản.

# Frontend sẽ nhận được

# typeof data

# là

# string

# chứ không phải

# array

# nên sẽ xảy ra lỗi khi hiển thị dữ liệu.

# c. Lỗi thiết kế REST Endpoint

# Hiện tại

# @app.get("/getStudents")

# Theo chuẩn RESTful:

# Không dùng động từ (get, create, delete,...)
# Chỉ dùng tên tài nguyên (resource)

# Sai:

# /getStudents

# Đúng:

# /students

# Vì HTTP Method đã thể hiện hành động:

# GET    /students
# POST   /students
# PUT    /students/{id}
# DELETE /students/{id}
# (2) Sửa lỗi
# Code đúng
from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students