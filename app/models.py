from .database import base
from sqlalchemy import Column,String,Integer,TIMESTAMP,text,Text,Boolean,ForeignKey

class Users(base):
    __tablename__="Users"
    id=Column(Integer,primary_key=True,autoincrement=True)
    username=Column(String,nullable=False,unique=True)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    is_active=Column(Boolean,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))

class Tasks(base):
    __tablename__="Tasks"
    id=Column(Integer,primary_key=True,autoincrement=True)
    title=Column(String,nullable=False)
    description=Column(Text,nullable=False)
    status=Column(String,nullable=False)
    owner_id=Column(Integer,ForeignKey("Users.id",ondelete="CASCADE"),nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))

class Comments(base):
    __tablename__="Comments"
    id=Column(Integer,primary_key=True,autoincrement=True)
    content=Column(Text,nullable=False)
    task_id=Column(Integer,ForeignKey("Tasks.id",ondelete="CASCADE"),nullable=False)
    owner_id=Column(Integer,ForeignKey("Users.id",ondelete="CASCADE"),nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))

