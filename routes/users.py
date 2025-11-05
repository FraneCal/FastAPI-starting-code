from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from database.crud import create_user_crud, get_user_crud, authenticate_user
from sqlalchemy.orm import Session
from database.session import get_db
import database.schemas
from security import create_access_token, get_current_user

router = APIRouter(tags=["Users"])

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """OAuth2-compatible login endpoint"""
    db_user = authenticate_user(db, form_data.username, form_data.password)
    if not db_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    token = create_access_token({"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}


@router.post("/create", response_model=database.schemas.ShowUser)
def create_user(request: database.schemas.ShowUser, db: Session = Depends(get_db)):
    if db.query(database.models.User).filter(database.models.User.email == request.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    return create_user_crud(db, request)

@router.get("/get_one/{user_id}", response_model=database.schemas.ShowUserWithBlogs)
def get_user(user_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if not get_user_crud(db, user_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with the ID of {user_id} doesn't exist.")

    return get_user_crud(db, user_id)