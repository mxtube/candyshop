from http import HTTPStatus
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from api.schemas import SignUpRequest, User
from database.helper import get_db_session
from services.user import UserService

router = APIRouter()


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
