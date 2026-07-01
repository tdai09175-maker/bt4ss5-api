from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class Product(BaseModel):
    id:int
    code:str=Field(...)
    name:str=Field(...)
    price:int=Field(...,gt=0)
    stock:int=Field(...,gt=0)

@app.put('/student')
def update_product(product:Product):
    data=[]
    for i in range(0,len(products)):
        if product.id == products[i]['id']:
            if product.code.upper() == products[i]['code']:
                raise HTTPException(
                    status_code=400,
                    detail='Không được trùng mã code'
                )
            else:
                products[i]['code']=product.code.upper()
                products[i]['name']=product.name.title()
                products[i]['price']=product.price
                products[i]['stock']=product.stock

                data.append(products[i])
    
    return{
        'message':'Cập nhập thành công',
        'data':data
    }