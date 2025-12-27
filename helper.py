import random,uuid
from passlib.context import CryptContext
from dependencies.redis_client import redis_client
from twilio.rest import Client
from fastapi import Response

"""
pwd_context=CryptContext(
    schemes=["argon2"],
    deprected="auto"
)"""


from core.config import (
    TWILIO_ACCOUNT_SID,
    TWILIO_AUTH_TOKEN,
    TWILIO_PHONE_NUMBER
)
client=Client(TWILIO_ACCOUNT_SID,TWILIO_AUTH_TOKEN)


def generate_otp():
    return str(random.randint(1000,9999))
"""
def hash_otp(otp):
    return pwd_context.hash(otp)

def verify_otp(otp,hashed):
    return pwd_context.verify(otp,hashed)
"""
def send_otp(phone_number:str,otp:str,response:Response):
    # generate an random id winget install -e --id Docker.DockerDesktop

    otp_id=str(uuid.uuid4())
    #stroe in redis
    redis_client.set(
        f"otp:{otp_id}",
        otp,
        ex=240
    )
    #print(type(response))

    ## set cookies

    response.set_cookie(
        key="otp_id",
        value=otp_id,
        httponly=True,
        max_age=240,
        samesite='lax'
    )
    

    ## send message to client

    message=f"your otp is :{otp}"
    phone_number=f"+91{phone_number}"
    client.messages.create(
        to=phone_number,
        from_=TWILIO_PHONE_NUMBER,
        body=message
    )

    
