from fastapi import FastAPI
from .mock_data import products

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/products")
def get_products():
    return products
