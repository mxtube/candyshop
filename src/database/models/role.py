from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from database.helper import Base


class Role(Base):

    __tablename__ = 'roles'

    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)

    users = relationship('Users', back_populates='role')
