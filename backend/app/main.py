from fastapi import FastAPI
from app.auth.router import router as auth_router
from app.chats.router import router as chats_router

app = FastAPI()
app.include_router(auth_router)
app.include_router(chats_router)

@app.get('/health')
async def root():
    return {'message': 'ok'}