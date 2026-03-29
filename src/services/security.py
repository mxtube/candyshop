import structlog
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError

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
