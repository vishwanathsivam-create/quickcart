from fastapi import FastAPI, Request
import httpx
import uvicorn
 
app = FastAPI(title='QuickCart API Gateway', version='1.0')
 
PRODUCT_SERVICE = 'http://product-service:8001'
ORDER_SERVICE   = 'http://order-service:8002'
 
@app.get('/health')
def health(): return {'status': 'ok', 'service': 'api-gateway'}
 
@app.get('/api/products')
async def get_products():
    async with httpx.AsyncClient() as c:
        r = await c.get(f'{PRODUCT_SERVICE}/products')
        return r.json()
 
@app.get('/api/products/{product_id}')
async def get_product(product_id: int):
    async with httpx.AsyncClient() as c:
        r = await c.get(f'{PRODUCT_SERVICE}/products/{product_id}')
        return r.json()
 
@app.get('/api/orders')
async def get_orders():
    async with httpx.AsyncClient() as c:
        r = await c.get(f'{ORDER_SERVICE}/orders')
        return r.json()
 
@app.post('/api/orders')
async def create_order(request: Request):
    body = await request.json()
    async with httpx.AsyncClient() as c:
        r = await c.post(f'{ORDER_SERVICE}/orders', json=body)
        return r.json()
 
if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)

