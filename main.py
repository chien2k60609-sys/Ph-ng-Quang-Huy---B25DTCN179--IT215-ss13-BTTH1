from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from database import Base, engine, get_db
from schemas import MenuItemCreate, MenuItemUpdate
import crud

app = FastAPI()

Base.metadata.create_all(bind=engine)

def response(status_code, message, error, data, path):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/menu-items")
def create_menu_item(item: MenuItemCreate, request: Request, db: Session = Depends(get_db)):
    menu = crud.create_menu_item(db, item)
    return response(201, "Thêm món ăn thành công", None, {
        "id": menu.id,
        "dish_code": menu.dish_code,
        "dish_name": menu.dish_name,
        "calorie_count": menu.calorie_count,
        "price": menu.price,
        "status": menu.status
    }, request.url.path)

@app.get("/menu-items")
def get_all_menu_items(request: Request, db: Session = Depends(get_db)):
    menus = crud.get_all_menu_items(db)
    data = []
    for menu in menus:
        data.append({
            "id": menu.id,
            "dish_code": menu.dish_code,
            "dish_name": menu.dish_name,
            "calorie_count": menu.calorie_count,
            "price": menu.price,
            "status": menu.status
        })

    return response(200, "Lấy danh sách món ăn thành công", None, data, request.url.path)

@app.get("/menu-items/{item_id}")
def get_menu_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    menu = crud.get_menu_item(db, item_id)

    return response(200, "Lấy thông tin món ăn thành công", None, {
        "id": menu.id,
        "dish_code": menu.dish_code,
        "dish_name": menu.dish_name,
        "calorie_count": menu.calorie_count,
        "price": menu.price,
        "status": menu.status
    }, request.url.path)

@app.put("/menu-items/{item_id}")
def update_menu_item(item_id: int, item: MenuItemUpdate, request: Request, db: Session = Depends(get_db)):
    menu = crud.update_menu_item(db, item_id, item)

    return response(200, "Cập nhật món ăn thành công", None, {
        "id": menu.id,
        "dish_code": menu.dish_code,
        "dish_name": menu.dish_name,
        "calorie_count": menu.calorie_count,
        "price": menu.price,
        "status": menu.status
    }, request.url.path)

@app.delete("/menu-items/{item_id}")
def delete_menu_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    crud.delete_menu_item(db, item_id)
    return response(
        200,
        "Xóa món ăn thành công",
        None,
        None,
        request.url.path
    )