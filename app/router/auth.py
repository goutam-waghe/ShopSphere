
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserUpdate, UserResponse, PasswordUpdate
from app.core.database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user=Depends()
):
    return current_user

# login api 


# regiter api 

