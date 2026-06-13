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


@router.post("/posts")
def create_post(st : CreatePost,data = Depends(get_user),db:Session=Depends(get_db)):
    
    existing_user = db.query(User).filter(User.id == data.id).first()
    if existing_user is None:
        raise HTTPException(
            status_code=400,
            detail="User not found."
        )
    
    
    
    new_post = Post(
        title = st.title,
        post = st.post

    )
    user = db.query(User).filter(User.id == existing_user.id).first()
    user.posts.append(new_post)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return {
        "message" : "Post created Successfully."
    }
@router.get("/posts")
def showall(db:Session = Depends(get_db)):
    posts = db.query(Post).all()
    return posts

@router.get("/post/{id}", response_model=PostResponse)
def show_post(id:int, db:Session=Depends(get_db)):
    post = db.query(Post).filter(Post.id==id).first()
    return post

@router.put("/update/{id}")
def update(id:int,st : UpdatePost,data = Depends(get_user),db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(User.id == data.id).first()
    if existing_user is None:
        raise HTTPException(
            status_code=400,
            detail = "User not found."
        )
    
       
    post = db.query(Post).filter(Post.id == id).first()
    if post is None:
        raise HTTPException(
            status_code =400,
            detail="Post not found." 
        )
    if post.user_id != data.id:
         return {
            "message" : "You are not to authorized to do this action."
        }
    post.title = st.title
    post.post = st.post
    db.commit()
    db.refresh(post)
    return{
        "message" : "Updated Successfully."
    }
        
@router.delete("/deletepost/{id}")
def dlt_post(id:int,data = Depends(get_user),db:Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.id == data.id).first()
    if existing_user is None:
        raise HTTPException(
            status_code=400,
            detail = "User not found."
        )
   
    post = db.query(Post).filter(Post.id == id).first()
    if post is None:
        raise HTTPException(
            status_code =400,
            detail="Post not found." 
        )
    
    if post.user_id != data.id:
         return {
            "message" : "You are not to authorized to do this action."
        }
    db.delete(post)
    db.commit()
    return {
        "message" : "Deleted successfully."
    }
