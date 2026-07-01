from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Manager Student",
    description="API quản lý sinh viên RIKKEI",
    version="1.0.1"
)

# Định nghĩa dữ liệu người dùng
class StudentSchema(BaseModel):
    username: str
    password: str
    age: int
    status: bool = True

# Tạo Mock Data (dữ liệu mẫu)
student_dtb = [
    {"id": 1, "username": "Bảo Ngân", "password": "123", "age": 18, "status": True},
    {"id": 2, "username": "Thiên Phú", "password": "456", "age": 19, "status": False},
    {"id": 3, "username": "Bảo Phú", "password": "678", "age": 19, "status": False},
    {"id": 4, "username": "Thiên Ngân", "password": "789", "age": 19, "status": True}
]

# Tạo API để lấy danh sách sinh viên
@app.get("/student", tags=["Student"])
def get_all_student():
    return {
        "status_code": 200,
        "message": "Lấy danh sách thành công",
        "data": student_dtb
    }
    
# Tạo API để thêm sinh viên
@app.post("/student", tags=["Student"])
def add_students(student: StudentSchema):
    student_id = len(student_dtb) + 1
    new_student = {
        "id": student_id,
        "username": student.username,
        "password": student.password,
        "age": student.age,
        "status": student.status
    }
    
    student_dtb.append(new_student)
    return {
        "status_code": 200,
        "message": "Thêm sinh viên thành công",
        "data": student_dtb
    }

# Tạo API để lấy danh sách sinh viên cụ thể
# path parameter
@app.get("/student/{student_id}", tags=["Student"])
def get_student(student_id: int):
    for student in student_dtb:
        if student_id == student.get("id"):
            return {
                "status_code": 200,
                "message": "Lấy sinh viên thành công",
                "data": student
            }
            
    raise HTTPException(status_code=404, detail="Không tìm thấy")
    
# Lấy danh sách sinh viên nhưng lọc theo điều kiện
# Query parameter
@app.get("/students", tags=["Student"], summary="Lấy danh sách sinh viên theo điều kiện")
def get_students(
    keyword: str,
    limit: int,
    status: bool
):
    list_student = []
    for student in student_dtb:
        # Lowercase cả keyword và username để tìm kiếm chính xác không phân biệt hoa thường
        if keyword.lower() in student.get("username").lower() and student.get("status") == status:
            list_student.append(student)
            
    if not list_student:
        raise HTTPException(status_code=404, detail="Không tìm thấy")
        
    result = list_student[:limit]
    return {
        "status_code": 200,
        "message": "Lấy danh sách thành công",
        "data": result 
    }
    
# Tạo API để xóa 1 sinh viên theo ID
@app.delete("/student/delete/{student_id}", tags=["Student"])
def delete_students(student_id: int):
    for value in student_dtb:
        if value.get("id") == student_id:
            student_dtb.remove(value)
            return {
                "status_code": 200,
                "message": "Xóa sinh viên thành công",
            }
            
    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy"
    )
    
# Tạo API để cập nhật 1 sinh viên theo ID
