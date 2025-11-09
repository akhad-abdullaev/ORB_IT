import uvicorn
from fastapi import FastAPI
from app.routers import user
from sqlalchemy.ext.declarative import declarative_base
from database import Base, engine


app = FastAPI()

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(user.router, prefix="/auth")



if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


