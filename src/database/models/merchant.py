from sqlalchemy import Column, Integer, String
from database.helper import Base


class Merchant(Base):

    __tablename__ = 'merchant'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False, unique=True)
    address = Column(String, nullable=True)
    delivery_time = Column(Integer, nullable=False)
