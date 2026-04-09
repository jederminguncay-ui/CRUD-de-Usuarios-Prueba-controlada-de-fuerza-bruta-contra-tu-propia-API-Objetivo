from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Field, create_engine, Session, select

app = FastAPI()

class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    password: str
    email: str | None = None
    is_active: bool = True

engine = create_engine("sqlite:///database.db")

def create_db():
    SQLModel.metadata.create_all(engine)

@app.on_event("startup")
def on_startup():
    create_db()

@app.post("/users")
def create_user(user: User):
    with Session(engine) as session:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

@app.get("/users")
def get_users():
    with Session(engine) as session:
        return session.exec(select(User)).all()

@app.get("/users/{user_id}")
def get_user(user_id: int):
    with Session(engine) as session:
        user = session.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="No existe")
        return user

@app.put("/users/{user_id}")
def update_user(user_id: int, updated: User):
    with Session(engine) as session:
        user = session.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="No existe")

        user.username = updated.username
        user.email = updated.email
        user.is_active = updated.is_active

        session.add(user)
        session.commit()
        return user

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    with Session(engine) as session:
        user = session.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="No existe")

        session.delete(user)
        session.commit()
        return {"mensaje": "Eliminado"}

@app.post("/login")
def login(username: str, password: str):
    with Session(engine) as session:
        user = session.exec(
            select(User).where(User.username == username)
        ).first()

        if not user or user.password != password:
            return {"mensaje": "Login fallido"}
        
        return {"mensaje": "Login exitoso"}