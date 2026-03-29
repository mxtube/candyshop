from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from common.http_errors import ConflictError, NotFoundError
from database.models import Role, Users
from services.security import SecurityService


class UserService:

    @classmethod
    async def get_user(
        cls,
        dbs: AsyncSession,
        email: str | None = None,
        id_: int | None = None,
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
        check_user = (await dbs.execute(select(Users).where(Users.email == email))).scalar_one_or_none()
        if check_user is not None:
            raise ConflictError('Пользователь с таким email уже существует')

        hash_password = SecurityService.get_password_hash(plain_password=password)
        user = Users()
        user.email = email.lower()
        user.password = hash_password

        if firstname is not None:
            user.firstname = firstname.capitalize()
        if lastname is not None:
            user.lastname = lastname.capitalize()
        if middlename is not None:
            user.middlename = middlename.capitalize()
        if role is not None:
            user.role = await cls.get_role(dbs=dbs, role_code=role)

        dbs.add(user)
        await dbs.commit()
        return user
