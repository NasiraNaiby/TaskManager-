from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models import User
from app.repo import user_repo
from app.schemas.user_schema import (
    UserCreate,
    UserResponse,
    Token
)
from app.security import (
    hash_password,
    verify_password,
    create_access_token
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# REGISTER
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201,
    summary="Créer un compte utilisateur",
    responses={
        409: {"description": "Email déjà utilisé"}
    }
)
def register(
    data: UserCreate,
    db: Session = Depends(get_db)
):
    email = data.email.strip().lower()

    if user_repo.get_by_email(db, email):
        raise HTTPException(
            status_code=409,
            detail="Email déjà utilisé"
        )

    user = User(
        username=data.username,
        email=email,
        password_hash=hash_password(data.password)
    )

    try:
        return user_repo.create(db, user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email déjà utilisé"
        )


# LOGIN
@router.post(
    "/login",
    response_model=Token,
    summary="Authentifier un utilisateur",
    responses={
        401: {"description": "Identifiants incorrects"}
    }
)
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = user_repo.get_by_email(
        db,
        form.username.strip().lower()
    )

    if not user or not verify_password(
        form.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Identifiants incorrects",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return {
        "access_token": create_access_token(user.user_id),
        "token_type": "bearer"
    }