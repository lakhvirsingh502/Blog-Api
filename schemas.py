from pydantic import BaseModel
class CreateUser(BaseModel):
    name : str
    password : str

class CreatePost(BaseModel):
    title : str
    post : str

class UserLogin(BaseModel):
    name : str
    password : str

class UpdatePost(BaseModel):
    title : str
    post : str

class PostResponse(BaseModel):
    title :str
    post: str

    class Config:
        from_attributes = True
