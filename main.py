# import fast API
from fastapi import FastAPI

# import register routes
from app.register_routes import register_routes

app = FastAPI() # মূল application তৈরি

register_routes(app) # app-টা পাঠানো হলো, যেন সব route যোগ হয়
    
# পুরো flow GET /test → app → test_router → function() → response