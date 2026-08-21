from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class LaundryOrders(BaseModel):
    order_number: str
    customer_name: str
    contact_number: str
    items: Optional[str]=None
    special_instructions: Optional[str]=None
    status: str
    pickup_date_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLaundryOrders(BaseModel):
    order_number: str
    customer_name: str
    contact_number: str
    items: Optional[str]=None
    special_instructions: Optional[str]=None
    status: str
    pickup_date_dt: Any
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLaundryOrders(BaseModel):
    order_number: str = Field(..., max_length=50)
    customer_name: str = Field(..., max_length=100)
    contact_number: str = Field(..., max_length=20)
    items: Optional[str]=None
    special_instructions: Optional[str]=None
    status: str = Field(..., max_length=20)
    pickup_date_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLaundryOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    order_number: str = Field(..., max_length=50)
    customer_name: str = Field(..., max_length=100)
    contact_number: str = Field(..., max_length=20)
    items: Optional[str]=None
    special_instructions: Optional[str]=None
    status: str = Field(..., max_length=20)
    pickup_date_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLaundryOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_laundry_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLaundryOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_laundry_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
