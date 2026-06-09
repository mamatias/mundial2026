from datetime import date, datetime

from sqlalchemy import Column, Date, Integer, String, DateTime

from backend.database.base import Base


class Encounter(Base):
    __tablename__ = "encounters"

    id = Column(String(100), primary_key=True)
    round_name = Column(String(100), nullable=False)
    round_num = Column(Integer, nullable=True)
    match_date = Column(Date, nullable=False)
    match_time = Column(String(50), nullable=True)
    team_local = Column(String(100), nullable=False)
    team_visitor = Column(String(100), nullable=False)
    group_code = Column(String(20), nullable=True)
    venue = Column(String(200), nullable=True)
    local_goals = Column(Integer, nullable=True)
    visitor_goals = Column(Integer, nullable=True)
    actual_result = Column(String(10), nullable=True)
    actual_classified = Column(String(10), nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
