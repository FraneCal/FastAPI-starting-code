from typing import Optional
from pydantic import BaseModel, EmailStr

class ORMBase(BaseModel):
    class Config:
        from_attributes = True

class ShowBlog(ORMBase):
    title:str
    description: str

class UpdateBlog(ORMBase):
    title: Optional[str] = None
    description: Optional[str] = None

class ShowUser(ORMBase):
    email: EmailStr
    password: str

class ShowUserWithBlogs(ORMBase):
    email: EmailStr
    blogs: list[ShowBlog] = []
