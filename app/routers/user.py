from fastapi import APIRouter,Depends,HTTPException,status
from .. import schemas
from .. import models,utils
from sqlalchemy.orm import Session
from ..database import get_db



router=APIRouter(prefix="/user",tags=['User'])

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.registerrespo)
def new_user (user:schemas.register,db:Session=Depends(get_db)):
    hash_pass=utils.hash(user.password)
    user.password=hash_pass
    user=models.Users(**user.model_dump())

    db.add(user)
    db.commit()
    db.refresh(user)
    return user
