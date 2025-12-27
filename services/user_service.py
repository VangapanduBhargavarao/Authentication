from sqlalchemy.orm import Session
from models.user import User
from scheams.user import UserCreate
from fastapi import HTTPException,status
from sqlalchemy.exc import IntegrityError

def create_user(user_data:UserCreate,db:Session):
    try:
        # store all the data into table coming from frontend
        # common fileds for both the users
        db_user_data=User(
        name=user_data.name,
        phone_number=user_data.phone_number,
        dob=user_data.dob,
        gender=user_data.gender,
        gotram=user_data.gotram,

        #specific fileds for the devotee
        maritalstatus=user_data.maritalstatus,
        spouse=user_data.spouse,
        kidsname=user_data.kidsname,
        email=user_data.email,
        address=user_data.address,
        
        ## specific field for priest
        type_of_priest=user_data.type_of_priest,
        temple_name=user_data.temple_name,
        temple_location=user_data.temple_location,
        years_of_exp=user_data.years_of_exp,
        current_association=user_data.current_association

        )
        # add data to the current session to store in database
        db.add(db_user_data)
        db.commit()
        db.refresh(db_user_data)
    # if any error comes throw the error
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email or phone number already exists"
        )
    # if any internal error comes throw this error.
    except Exception as e:
        print(e)
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )