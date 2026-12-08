from pydantic import BaseModel

class Products(BaseModel):
    id:int
    name:str
    about:str
    price:float
    quantity:int