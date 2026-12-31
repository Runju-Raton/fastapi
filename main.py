# import fast API
from fastapi import FastAPI, HTTPException, Response, Request
from fastapi.responses import FileResponse
from pathlib import Path

# import register routes
from app.register_routes import register_routes

app = FastAPI() # মূল application তৈরি

register_routes(app) # app-টা পাঠানো হলো, যেন সব route যোগ হয়
    
# পুরো flow GET /test → app → test_router → function() → response

@app.get("/set-cookie")
async def setCookie(response: Response):
    response.set_cookie(
        key='token', 
        value='123456',
        httponly=True           #httponly=True: ব্রাউজারের JavaScript (document.cookie) এই cookie-টি পড়তে বা বদলাতে পারবে না। তবে request-এর সাথে ব্রাউজার নিজেই সেটা server-এ পাঠাবে। httponly=False (default): JavaScript দিয়ে cookie পড়া এবং পরিবর্তন করা যাবে। লগইন বা Auth token-এর ক্ষেত্রে সবসময় httponly=True দিন। এতে কোনো ক্ষতিকর স্ক্রিপ্ট (XSS attack) পেজে ঢুকে গেলেও টোকেন চুরি করতে পারবে না।
                                # থিম (dark/light) বা ভাষার মতো সাধারণ ডাটা, যা Frontend-এর JS-এর পড়া দরকার—শুধু সেখানেই False রাখুন।
        secure=True             # Cookie শুধু নিরাপদ HTTPS কানেকশনে পাঠানো হবে, সাধারণ HTTP-তে যাবে না। secure=False (default): HTTP এবং HTTPS দুইটাতেই যাবে।
        )
    return {
        "msg": "Cookie set"
    }
@app.get("/get-cookie")
async def getCookie(request: Request):
    return {
        "request_cookie": request.cookies,
        "token": request.cookies.get('token'),
        "msg": "Cookie get successful"
    }

"""
# delete cookie
@app.get("/logout")
async def logout(response: Response):
    response.delete_cookie(key="access_token")
    return {"message": "Logged out"}

"""

"""
standard format of cookie
@app.post("/login")
async def login(response: Response):
    token = "your_jwt_or_session_token"
    
    response.set_cookie(
        key="access_token",
        value=token,
        max_age=3600,          # 1 hour (second-e)
        path="/",              # Puro site-e kaj korbe, আপনি যদি চান একটি cookie শুধু admin প্যানেলের API-গুলোতেই যাক, অন্য কোথাও না যাক, তখন আপনি path="/admin" দেবেন । মনে রাখবেন: যে path দিয়ে cookie সেট করবেন, delete_cookie() করার সময়ও ঠিক সেই একই path দিতে হবে, নাহলে cookie ডিলিট হবে না।
        httponly=True,         # JS (document.cookie) porte parbe na (XSS protection)
        secure=True,           # Shudhu HTTPS-e jabe (Production-e must)
        samesite="lax",        # CSRF protection (Frontend/Backend alada domain hole "none" hobe but secure True tokhon compulsory)
    )
    return {"message": "Login successful"}
"""