from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A",
        "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B",
        "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]


class StudentCreate(BaseModel):
    code: str
    name: str
    email: str
    age: int


# 1. Thêm học viên
@app.post('/students')
def add_new_student(newData: StudentCreate, response: Response):
    if newData.name == "" or newData.email == "":
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"error": "Bad Request", "message": "Tên và email không được rỗng."}

    if newData.age <= 0:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"error": "Bad Request", "message": "Tuổi phải lớn hơn 0."}

    for item in students:
        if item['code'] == newData.code:
            response.status_code = status.HTTP_400_BAD_REQUEST
            return {
                "error": "Bad Request",
                "message": f"Mã học viên '{newData.code}' đã tồn tại."
            }

    max_id = 0
    for item in students:
        if item['id'] > max_id:
            max_id = item['id']

    new_id = max_id + 1

    new_student = {
        'id': new_id,
        'code': newData.code,
        'name': newData.name,
        'email': newData.email,
        'age': newData.age
    }
    students.append(new_student)
    response.status_code = status.HTTP_201_CREATED
    return {
        'message': 'Thêm thành công',
        'data': new_student
    }


# 2. Lấy danh sách học viên
@app.get('/students')
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):
    results = []

    for s in students:
        match_keyword = True
        match_min = True
        match_max = True

        if keyword is not None:
            if keyword.lower() not in s['name'].lower() and keyword.lower() not in s['code'].lower() and keyword.lower() not in s['email'].lower():
                match_keyword = False

        if min_age is not None:
            if s['age'] < min_age:
                match_min = False

        if max_age is not None:
            if s['age'] > max_age:
                match_max = False

        if match_keyword and match_min and match_max:
            results.append(s)

    return results


# 3. Lấy chi tiết học viên
@app.get('/students/{student_id}')
def get_student_by_id(student_id: int, response: Response):
    for student in students:
        if student['id'] == student_id:
            return {
                'message': 'Đã tìm thấy học viên',
                'data': student
            }

    response.status_code = status.HTTP_404_NOT_FOUND
    return {
        'error': 'Student not found',
        'message': f'Không thấy học viên có ID {student_id}'
    }


# 4. Cập nhật học viên
@app.put('/students/{student_id}')
def update_student(student_id: int, newData: StudentCreate, response: Response):
    if newData.name == "" or newData.email == "":
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"error": "Bad Request", "message": "Tên và email không được rỗng."}

    if newData.age <= 0:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"error": "Bad Request", "message": "Tuổi phải lớn hơn 0."}

    for item in students:
        if item['code'] == newData.code and item['id'] != student_id:
            response.status_code = status.HTTP_400_BAD_REQUEST
            return {
                'error': 'Bad Request',
                'message': f"Mã học viên '{newData.code}' đã tồn tại ở học viên khác."
            }

    for student in students:
        if student['id'] == student_id:
            student['code'] = newData.code
            student['name'] = newData.name
            student['email'] = newData.email
            student['age'] = newData.age
            return {
                'message': 'Cập nhật thành công',
                'data': student
            }

    response.status_code = status.HTTP_404_NOT_FOUND
    return {
        'error': 'Student not found',
        'message': f'Không thấy học viên có ID {student_id}'
    }


# 5. Xóa học viên
@app.delete('/students/{student_id}')
def delete_student(student_id: int, response: Response):
    for student in students:
        if student['id'] == student_id:
            students.remove(student)
            return {
                'message': f'Xóa thành công học viên có ID {student_id}'
            }

    response.status_code = status.HTTP_404_NOT_FOUND
    return {
        'error': 'Student not found',
        'message': f'Không thấy học viên có ID {student_id}'
    }
