from fastapi import FastAPI
from recipie.models import  Base
from recipie.database import engine
from  recipie.routers import recipie, user, authentication

app = FastAPI()

Base.metadata.create_all(engine)

app.include_router(authentication.router)
app.include_router(recipie.router)
app.include_router(user.router)