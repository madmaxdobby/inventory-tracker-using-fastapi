from fastapi import FastAPI,Depends
from models import Products
from database import session,engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000","https://inventory-tracker-using-fastapi.vercel.app/"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)
database_models.base.metadata.create_all(bind=engine)
def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()
 
@app.get("/")
def home():
    return "This is the home page"

@app.get("/all_products")
def get_all(db:Session=Depends(get_db)):
    all_products=db.query(database_models.Products).all()
    return all_products

@app.get("/about")
def about():
    return "this is me ,, this is about page"


@app.get("/product/{id}")
def get_product(id:int,db:Session=Depends(get_db)):
    product=db.query(database_models.Products).filter(database_models.Products.id==id).first()
    if product:
        return product
    else:
        return f"product with id={id} not found"

@app.post("/product")
def add_product(product:Products,db:Session=Depends(get_db)):
    db.add(database_models.Products(**product.model_dump()))
    db.commit()
    return get_all(db)

@app.put("/product/{id}")
def update_product(product:Products,id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Products).filter(database_models.Products.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.price=product.price
        db_product.about=product.about
        db_product.quantity=product.quantity
        db.commit()
        return f"product with id={id} has been updated."
    else:
        return f"id={id} did not found in products"

@app.delete("/product/{id}")
def delete(id:int,db:Session=Depends(get_db)):
    product=db.query(database_models.Products).filter(database_models.Products.id==id).first()
    if product:
        db.delete(product)
        db.commit()
        return f"product with id={id} has been deleted."
    else:
        return f"product with id={id} not found."