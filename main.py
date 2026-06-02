from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "DriftBoard Test API"}

@app.get("/users")
def get_users():
    return [
        {
            "id": 1,
            "name": "Harshal"
            
        }
    ]

@app.post("/products")
def create_product():
    return {
        "id": 101,
        "name": "Laptop",
        "email": "harshal@gmail.com",
        "phone": "1234567890"
    }