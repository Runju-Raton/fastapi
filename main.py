# import fast API
from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse
from pathlib import Path

# import register routes
from app.register_routes import register_routes

app = FastAPI() # মূল application তৈরি

register_routes(app) # app-টা পাঠানো হলো, যেন সব route যোগ হয়
    
# পুরো flow GET /test → app → test_router → function() → response

@app.get("/set-cookie")
async def setCookie(response: Response):
    response.set_cookie(key='token', value='123456')
    return {
        "msg": "Cookie set"
    }
    