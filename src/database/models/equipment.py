from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from database.helper import Base


class EquipmentType(Base):

    __tablename__ = 'equipment_types'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False, unique=True)

    equipments = relationship('Equipment', back_populates='type')


class Equipment(Base):

    __tablename__ = 'equipment'

    id = Column(Integer, primary_key=True, autoincrement=True)
    article = Column(String, nullable=False)
    type_id = Column(Integer, ForeignKey('equipment_types.id'), nullable=False)
    description = Column(String, nullable=True)

    type = relationship('EquipmentType', back_populates='equipments')
