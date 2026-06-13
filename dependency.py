from fastapi import Depends
from sqlalchemy.orm import Session
from authentication import access_token
from database import get_db
from models import User
from fastapi.security import HTTPBearer

security = HTTPBearer()

def get_user(credentials = Depends(security), db : Session = Depends(get_db)):

    token = credentials.credentials

    data = access_token(token)

    user = db.query(User).filter(User.id == data["user_id"]).first()

    return user
    
    




