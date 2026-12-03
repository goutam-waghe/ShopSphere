
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.user import UserUpdate, UserResponse, PasswordUpdate
from app.core.database import get_db

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)
from app.models.user import User
from app.schemas.auth import (
    RegisterSchema,
    LoginSchema,
    UserResponse,
    TokenResponse
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.get("/me", response_model=UserResponse)
def get_my_profile(
    current_user=Depends()
):
    return current_user


# REGISTER API
@router.post("/register", response_model=UserResponse)
def register(
    user_data: RegisterSchema,
    db: Session = Depends(get_db)
):

    # Check existing user
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Hash password
    hashed_password = hash_password(user_data.password)

    # Create new user

    new_user = User(
     name=user_data.name,
     email=user_data.email,
     phone=user_data.phone,
     password=hash_password(user_data.password)
)

    
   

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# LOGIN API
@router.post("/login", response_model=TokenResponse)
def login(
    login_data: LoginSchema,
    db: Session = Depends(get_db)
):

    # Find user
    user = db.query(User).filter(
        User.email == login_data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(
        login_data.password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Generate JWT
    access_token = create_access_token(
        data={"sub": user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }




