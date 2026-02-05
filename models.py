#models create pananum(db la tables la pandra vela inga nama class la panikalam)====orm model

# from sqlalchemy import Column, Integer, String, Boolean # class ula kuripita filed seivom adhoda type
# from database import Base;

# class Todo(Base):
#     __tablename__ = "todos" # table a create agum
#     id = Column( Integer, primary_key=True, index=True) #database la table oda coloumn
#     title= Column(String, nullable=False)
#     description = Column(String)
#     completed= Column(Boolean, default=False)

from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
