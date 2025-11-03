from fastapi import FastAPI
from database.session import engine
from database.models import Base
from routes import blogs, users

# Create tables in the database
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blogs API")

app.include_router(blogs.router, prefix="/blogs")
app.include_router(users.router, prefix="/users")

@app.get("/")
def root():
    return {"message": "Welcome to my Blog page. Please continue on the /docs endpoint."}

