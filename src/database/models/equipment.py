from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.helper import Base


class EquipmentType(Base):
    """Тип оборудования."""

    __tablename__ = 'equipment_types'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)

    equipments = relationship('Equipment', back_populates='type')


class Equipment(Base):
    """Оборудование."""

    __tablename__ = 'equipment'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    article: Mapped[str] = mapped_column(String, nullable=False)
    type_id: Mapped[int] = mapped_column(Integer, ForeignKey('equipment_types.id'), nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=True)

    type = relationship('EquipmentType', back_populates='equipments')
