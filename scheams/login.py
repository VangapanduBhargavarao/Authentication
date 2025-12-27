from pydantic import BaseModel


class LoginRequest(BaseModel):
    phone_number:str



class VerifyRequest(BaseModel):
    otp:str
    otp_id:str