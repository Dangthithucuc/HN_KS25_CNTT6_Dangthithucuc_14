from pydantic import BaseModel


class CreateMenuitems(BaseModel):
    
    item_name : str
    category : str
    price  : str
    status  : str