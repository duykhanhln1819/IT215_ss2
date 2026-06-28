# Phần 1: Phân tích lỗi
# 1. Endpoint hiện tại trong source code là gì?

# Trong chương trình hiện tại, endpoint được khai báo là:

# @app.get("/student")

# Khi client gửi yêu cầu:

# GET /student

# FastAPI sẽ gọi hàm:

# def get_student():

# để xử lý yêu cầu.

# 2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?

# Trong mã nguồn chỉ khai báo:

# @app.get("/student")

# Trong khi tester gọi:

# GET /students

# Hai đường dẫn này khác nhau:

# /student (số ít)
# /students (số nhiều)

# FastAPI chỉ xử lý đúng những route đã được khai báo. Vì không có route /students, nên hệ thống trả về lỗi:

# 404 Not Found
# 3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?

# Theo yêu cầu của khách hàng, API dùng để lấy toàn bộ danh sách sinh viên.

# Endpoint:

# /student

# mang ý nghĩa là một sinh viên.

# Trong RESTful API:

# /student thường dùng cho một đối tượng sinh viên.
# /students biểu diễn tập hợp (danh sách) sinh viên.

# Do đó endpoint hiện tại chưa phản ánh đúng nghiệp vụ.

# 4. Vì sao dòng return students[0] chưa đúng với yêu cầu?

# Trong chương trình:

# return students[0]

# students[0] chỉ lấy phần tử đầu tiên trong danh sách.

# Kết quả trả về:

# {
#     "id": 1,
#     "name": "An"
# }

# Trong khi yêu cầu của khách hàng là trả về toàn bộ danh sách sinh viên.

# Do đó cần trả về:

# return students
# 5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

# Theo yêu cầu:

# GET /students

# Đây là endpoint đúng chuẩn RESTful để lấy danh sách sinh viên.

# Phần 2: Sửa lỗi
# Mã nguồn đúng
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]

@app.get("/students")
def get_students():
    return students
# Giải thích các thay đổi
# 1. Đổi endpoint

# Trước:

# @app.get("/student")

# Sau:

# @app.get("/students")

# Đúng với yêu cầu của khách hàng và chuẩn RESTful.

# 2. Đổi tên hàm

# Trước:

# def get_student():

# Sau:

# def get_students():

# Tên hàm phản ánh đúng chức năng là lấy danh sách sinh viên.

# 3. Trả về toàn bộ danh sách

# Trước:

# return students[0]

# Chỉ trả về:

# {
#     "id":1,
#     "name":"An"
# }

# Sau:

# return students

# FastAPI tự động chuyển danh sách Python thành JSON:

# [
#     {
#         "id": 1,
#         "name": "An"
#     },
#     {
#         "id": 2,
#         "name": "Binh"
#     },
#     {
#         "id": 3,
#         "name": "Cuong"
#     }
# ]