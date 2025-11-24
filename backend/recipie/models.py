from .database import Base
from sqlalchemy import Column, Integer, String, ForeignKey 
from sqlalchemy.orm import relationship



class Recipie (Base):
    __tablename__= "Recipie"
    id = Column(Integer, primary_key=True, index=True)
    name=Column(String)
    description=Column(String)
    user_id = Column(Integer, ForeignKey("User.id"))

    creator = relationship("User", back_populates="recipies")


class User(Base):
    __tablename__= "User"
    id = Column(Integer, primary_key=True, index=True)
    username=Column(String)
    email=Column(String)
    password=Column(String)

    recipies = relationship("Recipie", back_populates="creator")

