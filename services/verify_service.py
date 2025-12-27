from fastapi import Response,HTTPException,status
from dependencies.redis_client import redis_client


def verifyrequest(request,response: Response):
    if not request.otp_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OTP session Expired"
        )
    key=f"otp:{request.otp_id}"
    stored_otp=redis_client.get(key)

    if not stored_otp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OTP Expired"
        )
    if stored_otp!=request.otp:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid OTP"
        )
    
    

