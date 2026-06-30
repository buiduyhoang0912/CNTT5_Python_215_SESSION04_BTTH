from fastapi import FastAPI , Query 
from typing import Optional 
app = FastAPI(
    title=" Xây dựng API quản lý khóa học ",
    version="1.1.1"
)
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]
@app.get("/courses")
def lay():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def loc(
    mode : Optional[str] = Query(None,description="Loc theo hinh thuc"),
    category : Optional[str] = Query(None,description="Loc theo nhom khoa")
) :
    ketqua = []
    for i in courses :
        flag = True
        if mode is not None :
            if mode.strip() not in i["mode"].strip() :
                flag = False
        if category is not None:
            if category.strip() not in i["category"].strip() :
                flag = False
        if flag == True :
            ketqua.append(i)
    return ketqua

@app.get("/courses/{course_id}")
def timkiem(course_id : int ) :
    ketqua = []
    for i in courses :
        if course_id == i["id"] :
            ketqua.append(i)
            break
    if len(ketqua) == 0 :
        return {
  "message": "Không tìm thấy khóa học"
}
    else :
        return {
    "message": "Tìm thấy khóa học",
    "data": ketqua
    }
