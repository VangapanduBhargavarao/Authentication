from fastapi import APIRouter,status,Depends,Response
from dependencies.db import get_db
from sqlalchemy.orm import Session
from scheams.login import LoginRequest,VerifyRequest
from services.login_service import login_service
from services.verify_service import verifyrequest


# router for login 
router=APIRouter(
    prefix='/user',
    tags=["Login"]
)

@router.post('/login',status_code=status.HTTP_201_CREATED)
async def login(request:LoginRequest,db: Session=Depends(get_db),response:Response=None):
    # write the logic to login
    # do not write the logic here
    login_service(request,db,response)
    return {"message":"Sucess"}


@router.post('/verify',status_code=status.HTTP_201_CREATED)
async def verify(request:VerifyRequest,response:Response):
    verifyrequest(request,response)
    return {"message":"sucesslogin"}