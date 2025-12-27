from fastapi import FastAPI
from routers import user,login
from database.base import Base
from database.database import engine

app=FastAPI(title="RegestrationForm")

Base.metadata.create_all(bind=engine)


app.include_router(user.router)
app.include_router(login.router)
