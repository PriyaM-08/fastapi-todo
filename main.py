# from fastapi import FastAPI, Depends#create fast api app
# from schemas import Todo as TodoSchema, TodoCreate
# from sqlalchemy.orm import Session
# from database import SessionLocal, Base , engine
# from models import Todo
# Base.metadata.create_all(bind = engine)
# app = FastAPI()
# #dependency for db session
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
# # post router - create todo
# @app.post("\todos", response_model=TodoSchema)
# def create(todo:TodoCreate, db: Session =Depends(get_db)): 
#     db_todo = Todo(**todo.dict())
#     db.add(db_todo)
#     db.commit()# db la store seiradhuku
#     db.refresh(db_todo)# store anadhum eduthutu varum
#     return db_todo


from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, Base, engine
from models import Todo
from schemas import Todo as TodoSchema, TodoCreate

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create Todo
@app.post("/todos", response_model=TodoSchema)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


#get route
@app.get("/todos", response_model=list[TodoSchema])
def read_todos(db: Session = Depends(get_db)):
    return db.query(Todo).all()

#get single todo
@app.get("/todos/{todo_id}", response_model=TodoSchema)
def read_todo(todo_id: int,db: Session = Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id ==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not founded")
    return todo


#put update todo
@app.put("/todos/{todo_id}", response_model=TodoSchema)
def update_todo(todo_id:int, updated:TodoCreate,db: Session = Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in updated.model_dump().items():
        setattr(todo,key, value)
    db.commit()
    db.refresh(todo)
    return todo

    # delete todo

@app.delete("/todos/{todo_id}")
def delete_tood(todo_id:int,db: Session = Depends(get_db)):
    todo=db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="toto not found")
    db.delete(todo)
    db.commit()
    return{"message":"todo deleted successfully"}