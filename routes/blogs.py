from fastapi import APIRouter, HTTPException, status, Depends
from database.crud import create_blog_crud, get_blogs_crud, get_blog_crud, delete_blog_crud, update_blog_crud
from sqlalchemy.orm import Session
from typing import List
from database.session import get_db
import database.schemas
from security import get_current_user

router = APIRouter(tags=["Blogs"])

@router.post("/create", response_model=database.schemas.ShowBlog)
def create_blog(
        request: database.schemas.ShowBlog,
        db: Session = Depends(get_db),
        current_user = Depends(get_current_user)):

    return create_blog_crud(
        db,
        request,
        owner_id=current_user.id)

@router.get("/get_all", response_model=List[database.schemas.ShowBlog])
def get_blogs(db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if not get_blogs_crud(db):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="There are no blogs for this user.")
    return get_blogs_crud(db)

# response model is used to showcase only what we want to the user (in this case we dont want to show the id number)
@router.get("/get_one/{blog_id}", response_model=database.schemas.ShowBlog)
def get_blog(blog_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    # Check if the blog even exists in the database, if it doesnt return this error
    if not get_blog_crud(db, blog_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Blog with the ID of {blog_id} doesn't exist.")

    # if it does exists return it
    return get_blog_crud(db, blog_id)

@router.delete("/delete")
def delete_blog(blog_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if not delete_blog_crud(db, blog_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Blog with the ID of {blog_id} doesn't exist.")

    return {"success": True, "message": "Item deleted successfully"}

@router.put("/update", response_model=database.schemas.ShowBlog)
def update_blog(request: database.schemas.UpdateBlog, blog_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if not update_blog_crud(db, request, blog_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Blog with the ID of {blog_id} doesn't exist.")

    return update_blog_crud(db, request, blog_id)
