from fastapi import APIRouter

router = APIRouter() # route গুলোর একটা আলাদা group

@router.get('/test') # GET /test request এলে নিচের function চলবে
def function():
    return "This is test route conencted with app router"