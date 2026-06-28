from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx
import uvicorn
 
app = FastAPI(title='QuickCart Order Service', version='1.0')
 
PRODUCT_SERVICE_URL = 'http://product-service:8001'
 
orders = {}
order_counter = 1
 
class OrderRequest(BaseModel):
    product_id: int
    quantity: int
    customer_name: str
 
@app.get('/health')
def health(): return {'status': 'ok', 'service': 'order-service'}
 
@app.get('/orders')
def list_orders(): return list(orders.values())
 
@app.post('/orders')
async def create_order(order_req: OrderRequest):
    global order_counter
    # Verify product exists
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(f'{PRODUCT_SERVICE_URL}/products/{order_req.product_id}')
            if resp.status_code != 200:
                raise HTTPException(status_code=404, detail='Product not found')
            product = resp.json()
        except Exception as e:
            raise HTTPException(status_code=503, detail=f'Product service unavailable: {str(e)}')
 
    order = {
        'id': order_counter,
        'product_id': order_req.product_id,
        'product_name': product['name'],
        'quantity': order_req.quantity,
        'customer_name': order_req.customer_name,
        'total': product['price'] * order_req.quantity,
        'status': 'confirmed'
    }
    orders[order_counter] = order
    order_counter += 1
    return order
 
if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8002)

