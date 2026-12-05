from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Product Service")


class Product(BaseModel):
    id: int
    name: str
    price: float
    stock: int


# Temporary in-memory "database". We will replace this with a real database later.
PRODUCTS = {
    1: Product(id=1, name="Wireless Mouse", price=499.0, stock=50),
    2: Product(id=2, name="Mechanical Keyboard", price=2499.0, stock=20),
    3: Product(id=3, name="USB-C Cable", price=199.0, stock=100),
}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products() -> list[Product]:
    return list(PRODUCTS.values())


@app.get("/products/{product_id}")
def get_product(product_id: int) -> Product:
    product = PRODUCTS.get(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product