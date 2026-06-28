# Phần 1: Phân tích Input/Output
# 1. Input của bài toán là gì?

# Input là danh sách các quyển sách:

# books = [
#     {"id": 1, "title": "Python Basic", "quantity": 12},
#     {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
#     {"id": 3, "title": "Clean Code", "quantity": 5},
#     {"id": 4, "title": "Database Design", "quantity": 0},
#     {"id": 5, "title": "Web API Design", "quantity": 20}
# ]

# Mỗi quyển sách gồm các thông tin:

# id: Mã sách.
# title: Tên sách.
# quantity: Số lượng tồn kho.
# 2. Output mong muốn là gì?

# Khi gọi API:

# GET /books/low-stock

# API trả về một đối tượng JSON gồm:

# message: Thông báo kết quả.
# data: Danh sách các sách sắp hết hàng.

# Ví dụ:

# {
#     "message": "Danh sách sách sắp hết hàng",
#     "data": [
#         {
#             "id": 2,
#             "title": "FastAPI Beginner",
#             "quantity": 3
#         },
#         {
#             "id": 3,
#             "title": "Clean Code",
#             "quantity": 5
#         },
#         {
#             "id": 4,
#             "title": "Database Design",
#             "quantity": 0
#         }
#     ]
# }
# 3. Điều kiện để xác định sách sắp hết hàng là gì?

# Một quyển sách được xem là sắp hết hàng khi:

# book["quantity"] <= 5

# Ngoài ra cần xử lý các trường hợp:

# Nếu thiếu trường quantity thì bỏ qua.
# Nếu quantity < 0 thì xem là dữ liệu không hợp lệ và bỏ qua.
# Phần 2: Đề xuất ít nhất 2 giải pháp
# Giải pháp 1: Sử dụng vòng lặp for

# Duyệt từng quyển sách bằng vòng lặp for.

# Các bước:

# Khởi tạo danh sách rỗng.
# Duyệt từng quyển sách.
# Kiểm tra có trường quantity hay không.
# Kiểm tra quantity có hợp lệ không.
# Nếu quantity <= 5 thì thêm vào danh sách kết quả.

# Ưu điểm:

# Dễ đọc.
# Dễ bổ sung điều kiện.
# Dễ xử lý các trường hợp đặc biệt.
# Giải pháp 2: Sử dụng List Comprehension

# Ví dụ:

# low_stock_books = [
#     book
#     for book in books
#     if "quantity" in book
#     and book["quantity"] >= 0
#     and book["quantity"] <= 5
# ]

# Ưu điểm:

# Ngắn gọn.
# Viết nhanh.
# Hiệu quả với bài toán lọc dữ liệu đơn giản.

# Nhược điểm:

# Khi điều kiện nhiều sẽ khó đọc.
# Khó bảo trì hơn vòng lặp for.

# Con người rất thích nén mọi thứ vào một dòng rồi sáu tháng sau nhìn lại như đang giải mật mã của chính mình.

# Phần 3: So sánh và lựa chọn giải pháp
# Tiêu chí	Vòng lặp for	List Comprehension
# Độ dễ hiểu	✅ Cao	⚠️ Trung bình
# Độ ngắn gọn	❌ Dài hơn	✅ Ngắn gọn
# Dễ xử lý bẫy dữ liệu	✅ Rất dễ	⚠️ Khó hơn
# Dễ bảo trì	✅ Cao	⚠️ Trung bình
# Giải pháp được lựa chọn

# Chọn vòng lặp for.

# Lý do:

# Dễ bổ sung nhiều điều kiện kiểm tra.
# Dễ đọc và dễ bảo trì.
# Phù hợp với các API xử lý nghiệp vụ thực tế.
# Phần 4: Thiết kế các bước xử lý
# Khởi tạo ứng dụng FastAPI.
# Khai báo danh sách books.
# Tạo endpoint:
# GET /books/low-stock
# Khởi tạo danh sách low_stock_books.
# Duyệt từng quyển sách.
# Nếu sách thiếu trường quantity thì bỏ qua.
# Nếu quantity < 0 thì bỏ qua.
# Nếu quantity <= 5 thì thêm vào danh sách kết quả.

# Nếu danh sách kết quả rỗng thì trả về:

# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }
# Nếu có dữ liệu thì trả về danh sách sách sắp hết hàng.
# Phần 5: Triển khai code
from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},
    {"id": 7, "title": "Spring Boot", "quantity": -2}
]


@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []

    for book in books:
        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] <= 5:
            low_stock_books.append(book)

    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }