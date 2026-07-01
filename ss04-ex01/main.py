# PHẦN 1: Phân tích
# 1. Khi gọi GET /products/1, API trả về 404 Not Found vì route đang được khai báo cứng là một chuỗi ký tự, không có endpoint nào trên server khớp với số "1".
# 2. Dòng code khai báo sai: @app.get("/products/product_id")
# 3. "/products/product_id" không phải Path Parameter vì thiếu cặp dấu ngoặc nhọn {}. Không có {}, FastAPI sẽ hiểu "product_id" là một text tĩnh của URL chứ không phải là một biến để nhận giá trị.
# 4. Endpoint đúng cần bọc tên biến vào ngoặc nhọn: @app.get("/products/{product_id}")

# Phần 2: Code
from fastapi import FastAPI
app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product.get("id") == product_id:
            return product
    return {
        "message": "Không tìm thấy sản phẩm"
    }