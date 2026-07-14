from sqlalchemy.orm import Session
from models import MenuModels
from schemas import CreateMenuitems



def get_all_menu_items_services(db: Session):
    menu_items = db.query(MenuModels).all()
    return menu_items

def get_items_by_category_services(category: str, db: Session):
    items = db.query(MenuModels).filter(MenuModels.category == category)
    
    return items
    
    
def get_item_by_id_services(id: int,db: Session):
    items = db.query(MenuModels).filter(MenuModels.id == id).first()
    return items
    
# def get_all_menu_items_services(db: Session):
#     menu_items = db.query(MenuModels).all()
#     return items


def create_item_sevices(new_item : CreateMenuitems,db: Session ):
    item = MenuModels(**new_item.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item
    
    
    
