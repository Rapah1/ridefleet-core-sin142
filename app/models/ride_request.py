import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String, ForeignKey


from app.models.base import Base


class RideRequest(Base):

    __tablename__ = "ride_requests"

    id = Column(Integer, primary_key=True, autoincrement=True)
    uuid = Column(String, default=lambda: str(uuid.uuid4()), unique=True, index=True)
    origin_service_id = Column(String, nullable=False, index=True)
    passenger_id = Column(String, nullable=False, index=True)
    origin_lat = Column(Float, nullable=False)
    origin_lng = Column(Float, nullable=False)
    origin_address = Column(String, nullable=True)
    destination_lat = Column(Float, nullable=False)
    destination_lng = Column(Float, nullable=False)
    destination_address = Column(String, nullable=True)
    logical_timestamp = Column(Integer, nullable=False, index=True)
    requested_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    status = Column(String, nullable=False, default="pending", index=True)
    assigned_group_id = Column(String,ForeignKey("groups.group_id"),nullable=True,index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, nullable=False)

