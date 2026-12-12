from fastapi import FastAPI, Request
from .mock_data import products

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/products")
def get_products():
    return products


# Path params
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}


# Query params
@app.get("/greet")
def greet_user(name: str = "Guest", age: int = 0):
    return {"message": f"Hello, {name}! You are {age}."}


@app.get("/products/search")
def search_products(name: str = None, min_price: float = None, max_price: float = None):
    results = products
    if name:
        results = [
            product for product in results if name.lower() in product["name"].lower()
        ]
    if min_price is not None:
        results = [product for product in results if product["price"] >= min_price]
    if max_price is not None:
        results = [product for product in results if product["price"] <= max_price]
    return results


@app.get("/greet_with_query")
def greet_user_with_query(request: Request):
    name = request.query_params.get("name", "Guest")
    age = request.query_params.get("age", 0)
    return {"message": f"Hello, {name}! You are {age}."}


@app.get("/products/filter")
def filter_products(request: Request):
    name = request.query_params.get("name")
    min_price = request.query_params.get("min_price")
    max_price = request.query_params.get("max_price")

    results = products
    if name:
        results = [
            product for product in results if name.lower() in product["name"].lower()
        ]
    if min_price is not None:
        results = [
            product for product in results if product["price"] >= float(min_price)
        ]
    if max_price is not None:
        results = [
            product for product in results if product["price"] <= float(max_price)
        ]
    return results
