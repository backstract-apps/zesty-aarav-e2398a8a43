from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None


class ReadContactSubmissions(BaseModel):
    name: str
    email: str
    subject: Optional[str]=None
    message: str
    submitted_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Test(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None


class ReadTest(BaseModel):
    test2: Optional[datetime.time]=None
    test3: Optional[datetime.time]=None
    test4: Optional[str]=None
    test5: Optional[int]=None
    test6: Optional[Any]=None
    test8: Optional[str]=None
    test9: Optional[Any]=None
    test10: Optional[Any]=None
    test11: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[int]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    updated_at: Optional[datetime.time]=None
    age: Optional[int]=None
    file_data: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    is_active: Optional[Any]=None
    description: Optional[str]=None
    rating: Optional[Any]=None
    reference_id: Optional[str]=None
    class Config:
        from_attributes = True


