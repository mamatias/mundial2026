from sqlalchemy.orm import Session

from backend.models.encounter import Encounter


class EncounterRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get(self, encounter_id: str) -> Encounter | None:
        return self.db.query(Encounter).filter(Encounter.id == encounter_id).first()
