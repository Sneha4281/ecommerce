from fastapi import FastAPI
from service import user_service
import uvicorn
app = FastAPI()
app.include_router(user_service.router,tags=["user"])


if __name__ == '__main__':
        uvicorn.run("main:app", host="localhost", port=59904)

