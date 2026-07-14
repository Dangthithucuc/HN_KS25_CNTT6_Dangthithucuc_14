from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine
from database import get_db
from services import (
    get_all_menu_items_services,
    create_item_sevices,
    get_items_by_category_services,
    get_item_by_id_services
    
    
)
from schemas import CreateMenuitems
from models import Base




app = FastAPI()

Base.metadata.create_all(engine)


@app.get("/heath")
def start():
    return {
        "message": "API đang chạy"
    }
@app.get("/menu_items")
def get_all_menu_items(db: Session = Depends(get_db)):
    menu_items = get_all_menu_items_services(db)
    return {
        "message": "Success!",
        "data": menu_items
    }
    
    
    
@app.get("/menu_items/search")
def get_item_category(category: str,db: Session = Depends(get_db)):
    item = get_items_by_category_services(category,db)
    return {
        "message": "Success!",
        "data":  item
    }


@app.get("/menu_items/{item_id}")
def get_all_menu_items(db: Session = Depends(get_db)):
    item = get_item_by_id_services
    return {
        "message": "Success!",
        "data": item 
    }
    
@app.post("/menu_items")
def create_item(new_item: CreateMenuitems, db: Session = Depends(get_db) ):
    item = create_item_sevices(db,new_item)
    return {
        "message": "Success!",
        "data": item 
    }

# @app.put("")










































