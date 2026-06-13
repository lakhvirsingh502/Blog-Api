# Project Name
Blog Api
#Description
This is a backend API for a simple blog system built using FastAPI.

Users can register, login, and create posts. Authentication is handled using JWT tokens.
#Features

- User registration and login
- JWT authentication
- Create, update, delete posts
- Each user can manage their own posts

#Tech Stack
- FastAPI
- SQLAlchemy
- JWT
- Python

## How to Run
1. pip install -r requirements.txt
2. Run uvicorn main:app --reload
3. Open browser

#Api Endpoints
POST /register
POST /login
POST /posts
GET /posts
PUT /posts/{id}
DELETE /posts/{id}


