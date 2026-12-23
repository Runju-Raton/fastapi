from fastapi import APIRouter

# services import from test module
from app.modules.test import services

router = APIRouter() # route গুলোর একটা আলাদা group

@router.get('/test') # GET /test request এলে নিচের function চলবে
def greetings():
    response = services.greetings() # service এর greetings
    return response