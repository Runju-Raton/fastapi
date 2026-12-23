from fastapi import FastAPI
# test module-এর router-কে test_router নামে আনা হয়েছে, কারণ পরে অনেক module থাকলে সবার router নামে সংঘর্ষ হবে।
from app.modules.test.routes import router as test_router

def register_routes(app:FastAPI):
    app.include_router(test_router) # এই router-এর সব route app-এ যোগ হলো