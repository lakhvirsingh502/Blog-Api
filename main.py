
from fastapi import FastAPI, Depends, HTTPException
from routers import users,posts

app = FastAPI()

app.include_router(users.router)
app.include_router(posts.router)








         
