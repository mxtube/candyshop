from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from api.schemas import AuthRequest, SignUpRequest, TokenResponse, User
from database.helper import get_db_session
from services.security import SecurityService
from services.user import UserService

router = APIRouter()


@router.post(
    path='/signin',
    summary='Login',
    description='Авторизация пользователя',
    tags=['Auth'],
)
async def sign_in(
    db_session: Annotated[AsyncSession, Depends(get_db_session)],
    request_body: AuthRequest,
) -> TokenResponse:
    user = await UserService.login(
        db_session=db_session, email=str(request_body.email), password=request_body.password.get_secret_value()
    )
    scope = [user.role.code]
    access_token_string = SecurityService.create_access_token(subject=str(user.id), scope=scope)
    refresh_token_string = SecurityService.create_refresh_token(subject=str(user.id), scope=scope)
    return TokenResponse(access_token=access_token_string, refresh_token=refresh_token_string)


@router.post(
    path='/signup',
    summary='Register new user',
    description='Регистрация нового пользователя',
    tags=['Auth'],
    status_code=HTTPStatus.CREATED,
)
async def sign_up(
    db_session: Annotated[AsyncSession, Depends(get_db_session)],
    request_body: SignUpRequest,
) -> User:
    user = await UserService.add_new_user(
        dbs=db_session,
        email=str(request_body.email),
        password=request_body.password.get_secret_value(),
        firstname=request_body.firstname,
        lastname=request_body.lastname,
        middlename=request_body.middlename,
    )
    return User.model_validate(user, from_attributes=True)
