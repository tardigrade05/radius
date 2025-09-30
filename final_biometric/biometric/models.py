
from sqlalchemy.orm import DeclarativeBase, Mapped , mapped_column , relationship
from sqlalchemy import Table,String,ForeignKey,Integer
from biometric import login_manager,db
from flask_login import UserMixin
from datetime import datetime
from typing import List

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User,int(user_id))

class Base(DeclarativeBase):
    pass

class User(Base,UserMixin):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    firstname : Mapped[str] = mapped_column(String(20))
    lastname : Mapped[str] = mapped_column(String(20))
    gender : Mapped[str] = mapped_column(String(10))
    username: Mapped[str] = mapped_column(String(20))
    password: Mapped[str] = mapped_column(String(20))
    log_in: Mapped[bool] = mapped_column(default=False)
    session_name : Mapped[str] = mapped_column(String)
    requested : Mapped[bool] = mapped_column(default=False)

class Attendance(Base):
    __tablename__ = "attendance"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id : Mapped[int] = mapped_column(Integer)
    date: Mapped[str] = mapped_column(default=datetime.now().strftime("%m-%d-%Y"))
    time: Mapped[str] = mapped_column(default=datetime.now().strftime("%H:%M"))
    category:Mapped[str] = mapped_column(String(10))
    firstname : Mapped[str] = mapped_column(String(20))
    lastname : Mapped[str] = mapped_column(String(20))
    gender : Mapped[str] = mapped_column(String(10))
