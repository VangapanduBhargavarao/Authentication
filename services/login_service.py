from fastapi import FastAPI,status,HTTPException,Response
from sqlalchemy.orm import Session
from models.user import User
from scheams.login import LoginRequest
from helper import generate_otp,send_otp



def login_service(request:LoginRequest,db: Session,response:Response):
    # write the logic here 
    # step-1 check if the number is exists in db or not if not exists return error
    user=(
        db.query(User)
        .filter(User.phone_number==request.phone_number)
        .first()
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Register First"
        )
    # step-2 if the number exists generate the otp and store the otp in reids cache
    
    # otp generation and hashed otp

    otp=generate_otp()

    # we will tore otp in Redis so need to know hash the otp
    #hashed_otp=hash_otp(otp)
    send_otp(request.phone_number,otp,response)
    
    return {"message":"sucess"}