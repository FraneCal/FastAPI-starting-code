from sqlalchemy.orm import Session
from database.models import Blog,User
import database.models, database.schemas
from security import hash_password, verify_password

# ------------------- BLOGS ------------------- #
def get_blogs_crud(db: Session):
    return db.query(Blog).all()

def get_blog_crud(db: Session, blog_id: int):
    return db.query(Blog).filter(Blog.id == blog_id).first()

def create_blog_crud(db: Session, request: database.schemas.ShowBlog, owner_id: int):
    db_blog = database.models.Blog(title=request.title, description=request.description, owner_id=owner_id)
    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)
    return db_blog

def update_blog_crud(db: Session, request: database.schemas.UpdateBlog, blog_id: int):
    db_item = db.query(database.models.Blog).filter(database.models.Blog.id == blog_id).first()

    if not db_item:
        return None

    if request.title is not None:
        db_item.title = request.title
    if request.description is not None:
        db_item.description = request.description

    db.commit()
    db.refresh(db_item)
    return db_item

def delete_blog_crud(db: Session, blog_id: int):
    db_blog = db.query(database.models.Blog).filter(database.models.Blog.id == blog_id).first()
    if not db_blog:
        return None
    db.delete(db_blog)
    db.commit()

    return True



# ------------------- USERS ------------------- #
def get_user_crud(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(database.models.User).filter(database.models.User.email == email).first()

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    # ako korisnik ne postoji ili sifra koja je unesena (password) nije jednaka onoj u bazi podataka (user.hased_password) vrati nista
    # error je handle-an u auth.py
    if not user or not verify_password(password, user.password):
        return None
    return user

def create_user_crud(db: Session, request: database.schemas.ShowUser):
    hashed_pw = hash_password(request.password)
    db_user = database.models.User(email=request.email, password=hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user