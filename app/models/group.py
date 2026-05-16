import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, String, Integer

from app.models.base import Base


class Group(Base):
    __tablename__ = "groups"

    id = Column(Integer, primary_key=True, autoincrement=True)
    uuid = Column(String, default=lambda: str(uuid.uuid4()), unique=True, index=True)
    group_id = Column(String, nullable=False, unique=True, index=True)
    group_name = Column(String, nullable=False)
    service_url = Column(String, nullable=False)
    contact_email = Column(String, nullable=True)
    api_key = Column(String, nullable=False, unique=True, index=True)
    registered_at = Column(DateTime, default=datetime.utcnow, nullable=False)
