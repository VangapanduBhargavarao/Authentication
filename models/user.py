from database.base import Base
from sqlalchemy import String,Integer,Date,Text,Column
from sqlalchemy.orm import Mapped,mapped_column
from datetime import date

class User(Base):
    __tablename__="users"
    # common fileds for both users
    id:Mapped[int] =mapped_column(Integer, primary_key=True, index=True)
    name:Mapped[str]=mapped_column(String(200),nullable=False)
    phone_number:Mapped[str]=mapped_column(String(15),nullable=False,unique=True,index=True)
    dob:Mapped[date]=mapped_column(Date,nullable=False)
    gender:Mapped[str]=mapped_column(String(20),nullable=False)
    gotram:Mapped[str]=mapped_column(String(100),nullable=False)

    #Devotee-specific fileds
    maritalstatus:Mapped[str]=mapped_column(String(100),nullable=True)
    spouse:Mapped[str]=mapped_column(String(100),nullable=True)
    kidsname:Mapped[str]=mapped_column(String(100),nullable=True)
    email:Mapped[str]=mapped_column(String(100),nullable=True,unique=True)
    address:Mapped[str]=mapped_column(Text,nullable=True)

    #Priest specific fields
    type_of_priest:Mapped[str]=mapped_column(String(100),nullable=True)
    temple_name:Mapped[str]=mapped_column(String(100),nullable=True)
    temple_location:Mapped[str]=mapped_column(String(100),nullable=True)
    years_of_exp:Mapped[int]=mapped_column(Integer,nullable=True)
    current_association:Mapped[str]=mapped_column(String(100),nullable=True)

