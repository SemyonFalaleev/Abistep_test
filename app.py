from fastapi import FastAPI
from src.routers.user_router import router as user_router
import uvicorn

app = FastAPI()

app.include_router(user_router)

uvicorn.run(app=app, host="127.0.0.1", port=8000)



