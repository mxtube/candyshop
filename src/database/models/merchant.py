from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from database.helper import Base


class Merchant(Base):
    """Поставщик."""

    __tablename__ = 'merchant'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    address: Mapped[str] = mapped_column(String, nullable=True)
    delivery_time: Mapped[int] = mapped_column(Integer, nullable=False)
