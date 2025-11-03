from fastapi import APIRouter, HTTPException, status, Depends
from database.crud import create_user_crud, get_user_crud
from sqlalchemy.orm import Session
from typing import List
from database.session import get_db
import database.schemas

router = APIRouter(tags=["Users"])

@router.post("/create", response_model=database.schemas.ShowUser)
def create_user(request: database.schemas.ShowUser, db: Session = Depends(get_db)):
    if db.query(database.models.User).filter(database.models.User.email == request.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    return create_user_crud(db, request)

@router.get("/get_one/{user_id}", response_model=database.schemas.ShowUser)
def get_blog(user_id: int, db: Session = Depends(get_db)):
    if not get_user_crud(db, user_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with the ID of {user_id} doesn't exist.")

    return get_user_crud(db, user_id)