from ..mock_data import products
from fastapi import FastAPI, Request
from .dtos import ProductDTO

app = FastAPI()


@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}


@app.post("/create_product")
def create_product(product_data: ProductDTO):
    product_data = product_data.model_dump()  # Convert Pydantic model to dictionary
    products.append(product_data)
    print(f"Received product data: {product_data}")
    return {"status": "Product created successfully", "product": product_data}


@app.put("/update_product/{product_id}")
def update_product(product_id: int, product_data: ProductDTO):
    for product in products:
        if product["id"] == product_id:
            product.update(
                product_data.model_dump()
            )  # Update the product with new data
            return {"status": "Product updated successfully", "product": product}
    return {"error": "Product not found"}


@app.delete("/delete_product/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"status": "Product deleted successfully"}
    return {"error": "Product not found"}
