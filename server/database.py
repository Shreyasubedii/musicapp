from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


DATABASE_URL = 'postgresql://postgres:9861688014@localhost:5432/fluttermusicapp'

#Engine is a starting point for the sql alchemy application to work/connect with the database
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)\


#Creating a get_db function to pass as a dependency, instance of "session local"
# created to manage database sessions, in the try block it yields the db session for use,
# and in the finally block it ensures that the session is closed after use to prevent resource leaks
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:    
        db.close()