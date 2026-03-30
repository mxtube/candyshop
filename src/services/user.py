import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from common.http_errors import ConflictError, NotFoundError, UnauthorizedError
from database.models import Role, Users
from services.security import SecurityService


class UserService:

    @classmethod
    async def login(cls, db_session: AsyncSession, email: str, password: str) -> Users:
        user = (
            await db_session.execute(select(Users).options(selectinload(Users.role)).where(Users.email == email))
        ).scalar_one_or_none()
        if not user:
            raise UnauthorizedError('Неверный логин или пароль')
        verify_password = SecurityService.verify_password(plain_password=password, hashed_password=user.password)
        if not verify_password:
            raise UnauthorizedError('Неверный логин или пароль')
        return user

    @classmethod
    async def get_user(
        cls,
        dbs: AsyncSession,
        email: str | None = None,
        id_: uuid.UUID | None = None,
    ) -> Users:
        stmt = select(Users)

        if email is not None:
            email = email.lower()
            stmt = stmt.where(Users.email == email)
        if id_ is not None:
            stmt = stmt.where(Users.id == id_)

        db_user = (await dbs.execute(stmt)).scalar_one_or_none()
        if db_user is None:
            raise NotFoundError('Пользователь не найден')
        return db_user

    @classmethod
    async def get_role(cls, dbs: AsyncSession, role_code: str | None = None) -> Role:
        stmt = select(Role)
        if role_code is not None:
            stmt = stmt.where(Role.code == role_code)
        else:
            stmt = stmt.where(Role.code == 'customer')
        db_role = (await dbs.execute(stmt)).scalar_one_or_none()
        if db_role is None:
            raise NotFoundError('Роль не найдена')
        return db_role

    @classmethod
    async def add_new_user(
        cls,
        dbs: AsyncSession,
        email: str,
        password: str,
        firstname: str | None = None,
        lastname: str | None = None,
        middlename: str | None = None,
        role: str | None = None,
    ) -> Users:
        normalized_email = email.lower()
        check_user = (await dbs.execute(select(Users).where(Users.email == normalized_email))).scalar_one_or_none()
        if check_user is not None:
            raise ConflictError('Пользователь с таким email уже существует')

        hash_password = SecurityService.get_password_hash(plain_password=password)
        user = Users()
        user.email = normalized_email
        user.password = hash_password

        if firstname is not None:
            user.firstname = firstname.capitalize()
        if lastname is not None:
            user.lastname = lastname.capitalize()
        if middlename is not None:
            user.middlename = middlename.capitalize()
        if role is None:
            user.role = await cls.get_role(dbs=dbs)
        else:
            user.role = await cls.get_role(dbs=dbs, role_code=role)

        dbs.add(user)
        await dbs.commit()
        await dbs.refresh(user)
        return user
