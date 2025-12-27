from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from dependencies.db import get_db
from scheams.user import UserCreate
from services.user_service import create_user

# router for user registration
router=APIRouter(
    prefix='/user',
    tags=["User"]
)

@router.post('/register',status_code=status.HTTP_201_CREATED)
async def create(user:UserCreate,db:Session=Depends(get_db)):
    create_user(user,db)
    return {"message":"user created Suceesfully"}
