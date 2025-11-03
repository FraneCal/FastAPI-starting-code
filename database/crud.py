from sqlalchemy.orm import Session
from database.models import Blog,User
import database.models, database.schemas

# ------------------- BLOGS ------------------- #
def get_blogs_crud(db: Session):
    return db.query(Blog).all()

def get_blog_crud(db: Session, blog_id: int):
    return db.query(Blog).filter(Blog.id == blog_id).first()

def create_blog_crud(db: Session, request: database.schemas.ShowBlog):
    db_blog = database.models.Blog(title=request.title, description=request.description)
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

def create_user_crud(db: Session, request: database.schemas.ShowUser):
    db_user = database.models.User(email=request.email, password=request.password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user