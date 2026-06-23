from typing import Optional, List

from fastapi import FastAPI, Body, Response, status, HTTPException, Depends
from pydantic import BaseModel
from random import randrange
import psycopg
from psycopg.rows import dict_row
import time

from sqlalchemy.orm import Session

from . import models, schemas, utils
from .database import engine, get_db
from .routers import post, user, auth

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

while True:
    try:
        conn = psycopg.connect(host="localhost", dbname="fastapi", user="postgres", password="postgresql1$",
                               row_factory=dict_row)
        cursor = conn.cursor()
        print("Connection to database successful")
        break
    except Exception as exception:
        print("Connection to database unsuccessful")
        print("Error: ", exception)
        time.sleep(2)

# Just to keep it simple for now. Next step is implementing database.
my_posts = [{"title": "title of the post 1", "content": "content of the post 1", "id": 1},
            {"title": "favourite food", "content": "I like pizza", "id": 2}]


def find_post(id):
    id = int(id)

    for p in my_posts:
        if p["id"] == id:
            return p


def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p["id"] == id:
            return i

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI!"}
