from sqlalchemy import Boolean, Column, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Category(BaseModel):
    __tablename__ = 'categories'

    name = Column(String(100), unique=True, nullable=False)
    is_active = Column(Boolean, default=True)

    products = relationship('Product', back_populates='category')
