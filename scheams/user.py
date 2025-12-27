from pydantic import BaseModel
from typing import Optional
from datetime import date


class UserCreate(BaseModel):
    #combined Fileds for both of them
    name:str
    phone_number:str
    dob:date
    gender:str
    gotram:str

    ##Additional fields for devotee
    maritalstatus:str=None
    spouse:Optional[str]=None
    kidsname:Optional[str]=None
    email:str=None
    address:str=None

    ## Additional fields for Priest
    type_of_priest:str=None
    temple_name:str=None
    temple_location:str=None
    years_of_exp:int=None
    current_association:str=None
    

