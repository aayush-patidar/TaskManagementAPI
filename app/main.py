from fastapi import FastAPI
from .import models 
from .database import engine
from .routers import user

models.base.metadata.create_all(bind=engine)



app=FastAPI()
app.include_router(user.router)
