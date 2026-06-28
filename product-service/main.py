from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uvicorn
 
app = FastAPI(title='QuickCart Product Service', version='1.0')
 
# In-memory store (no DB needed for demo)
products = {
    1: {"id": 1, "name": "Laptop", "price": 999.99, "stock": 10},
    2: {"id": 2, "name": "Mouse", "price": 29.99, "stock": 50},
    3: {"id": 3, "name": "Keyboard", "price": 79.99, "stock": 30},
}
 
class Product(BaseModel):
    name: str
    price: float
    stock: int
 
@app.get('/health')
def health(): return {'status': 'ok', 'service': 'product-service'}
 
@app.get('/products')
def list_products(): return list(products.values())
 
@app.get('/products/{product_id}')
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    return products[product_id]
 
@app.post('/products')
def create_product(product: Product):
    new_id = max(products.keys()) + 1
    products[new_id] = {'id': new_id, **product.dict()}
    return products[new_id]
 
if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8001)

