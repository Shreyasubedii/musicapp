from tokenize import String
from fastapi import FastAPI
from models.base import Base
from routes import auth
from database import engine

app = FastAPI()

app.include_router(auth.router, prefix='/auth')

    #if not, add user to the db
    # db.add()

#This is how sqlalchemy creates the tables in the database else it would not know which classes to map to tables
Base.metadata.create_all(engine)
