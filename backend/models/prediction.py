from datetime import datetime

from sqlalchemy import BIGINT, Column, DateTime, ForeignKey, Integer, String, UniqueConstraint

from backend.database.base import Base


class Prediction(Base):
    __tablename__ = "predictions"
    __table_args__ = (UniqueConstraint("user_id", "encounter_id", name="uq_user_encounter"),)

    id = Column(BIGINT, primary_key=True, autoincrement=True)
    user_id = Column(ForeignKey("users.id"), nullable=False)
    encounter_id = Column(ForeignKey("encounters.id"), nullable=False)
    predicted_local_goals = Column(Integer, nullable=True)
    predicted_visitor_goals = Column(Integer, nullable=True)
    predicted_result = Column(String(10), nullable=True)
    predicted_classified = Column(String(10), nullable=True)
    awarded_points = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
