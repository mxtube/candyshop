from datetime import datetime, timedelta, timezone

import jwt
import structlog
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError
from jwt import PyJWTError

from common.http_errors import UnauthorizedError
from config import settings

log = structlog.getLogger()

password_hasher = PasswordHasher()


class SecurityService:

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Проверка пароля.

        :param plain_password: Пароль.
        :param hashed_password: Хэш пароля.
        :return: True, если пароль верный, иначе False.
        """
        if not hashed_password:
            return False
        try:
            return password_hasher.verify(password=plain_password, hash=hashed_password)
        except VerifyMismatchError:
            return False
        except InvalidHashError:
            log.warning('Invalid password hash encountered')
            return False

    @staticmethod
    def get_password_hash(plain_password: str) -> str:
        """Получение хэша пароля.

        :param plain_password: Пароль.
        :return: Хэш пароля.
        """
        return password_hasher.hash(password=plain_password)

    @staticmethod
    def create_access_token(subject: str, scope: list[str]) -> str:
        """Создание токена доступа.

        :param subject: Тело JWT.
        :param scope: JWT Scope.
        :return: Access token.
        """
        now = datetime.now(timezone.utc)
        expire = now + timedelta(seconds=settings.ACCESS_TOKEN_LIFETIME_SECONDS)
        to_encode = {
            'sub': subject,
            'type': 'access',
            'scope': scope,
            'iat': int(now.timestamp()),
            'exp': int(expire.timestamp()),
        }
        return jwt.encode(to_encode, settings.JWT_PRIVATE_KEY, algorithm=settings.ALGORITHM)

    @staticmethod
    def create_refresh_token(subject: str, scope: list[str]) -> str:
        """Создание refresh токена.

        :param subject: Тело JWT.
        :param scope: JWT Scope.
        :return: Refresh token.
        """
        now = datetime.now(timezone.utc)
        expire = now + timedelta(seconds=settings.REFRESH_TOKEN_LIFETIME_SECONDS)
        to_encode = {
            'sub': subject,
            'type': 'refresh',
            'scope': scope,
            'iat': int(now.timestamp()),
            'exp': int(expire.timestamp()),
        }
        return jwt.encode(to_encode, settings.JWT_PRIVATE_KEY, algorithm=settings.ALGORITHM)

    @staticmethod
    def decode_token(token: str) -> dict:
        """Декодирование JWT токена.

        :param token: JWT
        :return: dict
        """
        try:
            payload = jwt.decode(token, settings.JWT_PUBLIC_KEY, algorithms=[settings.ALGORITHM])
            return payload
        except PyJWTError:
            raise UnauthorizedError('Неверный логин или пароль')
