from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base = declarative_base()

class MenuModels(Base):
    __table__ = "menu_items"
    id = Column(Integer, autoincrement=True,primary_key=True)
    item_name = Column(String(50))
    category  = Column(String(20))
    price  = Column(Float(10.2))
    status  = Column(String(20))