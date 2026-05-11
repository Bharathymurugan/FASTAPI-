from database.py import Base
from sqlalchemy import Column, Integer, String, Boolean

class Todo(Base):
    __tablename__="fastapi_backend"
    id= Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable= False)
    description= Column(String)
    completed= Column(Boolean, default= False)