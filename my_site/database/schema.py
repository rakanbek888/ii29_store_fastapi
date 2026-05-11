from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime
from .models import Status_Choices


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: str
    status: Optional[Status_Choices] = Status_Choices.simple


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    age: Optional[int]
    phone_number: str
    status: Status_Choices
    dete_register: date


class UserProfileLoginSchema(BaseModel):
    email: EmailStr
    password: str


class CategoryInputSchema(BaseModel):
    id: int
    category_name: str
    category_image: str


class CategoryOutSchema(BaseModel):
    id: int
    category_name: str
    category_image: str


class SubCategoryInputSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int


class SubCategoryOutSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int


class ProductInputSchema(BaseModel):
    id: int
    product_name:str
    price: int
    description: str
    subcategory_id: str
    product_type: bool
    article: int
    created_date: datetime


class ProductOutSchema(BaseModel):
    id: int
    product_name:str
    price: int
    description: str
    subcategory_id: str
    product_type: bool
    article: int
    created_date: datetime


class ProductImageInputSchema(BaseModel):
    id: int
    product_id: int
    product_image: str


class ProductImageOutSchema(BaseModel):
    id: int
    product_id: int
    product_image: str


class ReviewInputSchema(BaseModel):
    id: int
    user_id:int
    product_id: int
    star: int
    text: str
    created_date: datetime


class ReviewOutSchema(BaseModel):
    id: int
    user_id:int
    product_id: int
    star: int
    text: str
    created_date: datetime