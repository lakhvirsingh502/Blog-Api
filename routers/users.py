from fastapi import APIRouter
from database import get_db
from models import User, Post
from schemas import CreateUser, CreatePost, UserLogin, UpdatePost, PostResponse
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends, HTTPException
from password_hashing import create_hash_password, verify_hash_password
from authentication import create_token, access_token
from dependency import get_user

router = APIRouter()

@router.post("/register")
def create_user(st : CreateUser, db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.name == st.name).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail = "already exist"
        )
    hash_password = create_hash_password(st.password)
   
    new_user = User(
        name = st.name,
        password = hash_password

    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "message" : "User created successfully!"
    }

    

@router.post("/login")
def create_login(st : UserLogin, db : Session = Depends(get_db)):
    user = db.query(User).filter(User.name == st.name).first()
    if user is None:
        raise HTTPException(
            status_code=404,
            detail = "User not found."
        )
    password = verify_hash_password(st.password,user.password)
    
    if not password:
        raise HTTPException(
            status_code=401,
            detail = "Invalid Credentials."
        )
    token = create_token(user.id)
    return{
        "access_token" : token
    }