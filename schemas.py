from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Persons(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None


class ReadPersons(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None
    class Config:
        from_attributes = True




class PostPersons(BaseModel):
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None

    class Config:
        from_attributes = True



class PutPersonsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    age: Optional[int]=None
    is_student: Optional[int]=None

    class Config:
        from_attributes = True

