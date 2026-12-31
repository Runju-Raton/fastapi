# import fast API
from fastapi import FastAPI
from fastapi.responses import FileResponse

# import register routes
from app.register_routes import register_routes

app = FastAPI() # মূল application তৈরি

register_routes(app) # app-টা পাঠানো হলো, যেন সব route যোগ হয়
    
# পুরো flow GET /test → app → test_router → function() → response

@app.get("/hello")
async def hello():
    return FileResponse(
        path="sample.pdf",                  # কোন file পাঠাবো
        filename="download_sample.pdf",     # user কোন নামে পাবে
        media_type = "application/pdf"      # file-এর type
    )