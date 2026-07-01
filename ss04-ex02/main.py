# PHẦN 1: Phân tích
# 1. Endpoint hiện tại có Path Parameter không? Có.
# 2. Path Parameter trong bài này là gì? Là {status}.
# 3. Khi gọi /orders/status/pending, biến status nhận giá trị gì? Nhận giá trị chuỗi là "pending".
# 4. Vì sao API hiện tại trả về sai dữ liệu? Vì hàm chưa xử lý logic kiểm tra và lọc dữ liệu bên trong mảng orders theo biến status truyền vào.
# 5. Dòng code nào đang khiến API bỏ qua giá trị status? Dòng "return orders", vì nó lấy và trả về nguyên mảng dữ liệu ban đầu.


# Phần 2: Code
from fastapi import FastAPI
app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_status = ["pending", "paid", "cancelled"]
    if status not in valid_status:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
    list_order = []
    for order in orders:
        if order.get("status") == status:
            list_order.append(order)
    return list_order