# pydantic validation, joson to py obj , py to json response
# from pydantic import BaseModel
# class TodoBase(BaseModel):
#     title: str
#     description: str | None=None
#     completed:bool=False

# class TodoCreate(TodoBase):
#     pass 

# class Todo(TodoBase):
#     id: int
#     class Config:
#         # py to json
#         orm_mode=True

from pydantic import BaseModel

class TodoBase(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id: int

    class Config:
        from_attributes = True
