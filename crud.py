from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import MenuItem
from schemas import MenuItemCreate, MenuItemUpdate

def create_menu_item(db: Session, item: MenuItemCreate):
    check = db.query(MenuItem).filter(MenuItem.dish_code == item.dish_code).first()
    if check:
        raise HTTPException(status_code=400, detail="Dish code already exists")
    new_item = MenuItem(**item.model_dump())
    try:
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return new_item
    except Exception:
        db.rollback()
        raise

def get_all_menu_items(db: Session):
    return db.query(MenuItem).all()

def get_menu_item(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return item

def update_menu_item(db: Session, item_id: int, menu: MenuItemUpdate):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    update_data = menu.model_dump(exclude_unset=True)
    if "dish_code" in update_data:
        check = db.query(MenuItem).filter(MenuItem.dish_code == update_data["dish_code"], MenuItem.id != item_id).first()
        if check:
            raise HTTPException(status_code=400, detail="Dish code already exists")

    for key, value in update_data.items():
        setattr(item, key, value)
    try:
        db.commit()
        db.refresh(item)
        return item
    except Exception:
        db.rollback()
        raise

def delete_menu_item(db: Session, item_id: int):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="Menu item not found")
    try:
        db.delete(item)
        db.commit()
    except Exception:
        db.rollback()
        raise