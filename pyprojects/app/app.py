from fastapi import FastAPI,HTTPException
from app.schemas import PostCreate,PostResponce
from app.db import post,create_db_and_tables,get_async_session
from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield





app = FastAPI(lifespan=lifespan)
text_posts = {
    1:{"title": "New Post","content":"cool test post"}}

@app.get("/posts")
def get_all_posts(limit: int = 10):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id: int) -> PostResponce:
    if id not in text_posts:
        raise HTTPException(status_code=404,detail="post not found")
    return text_posts.get(id)

@app.post("/posts")
def create_post(post : PostCreate)-> PostResponce:
    new_posts = {"title": post.title, "content" : post.content}
    text_posts[max(text_posts.keys()) + 1] = new_posts 
    return new_posts

