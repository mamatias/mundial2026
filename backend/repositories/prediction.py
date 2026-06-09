from sqlalchemy.orm import Session

from backend.models.prediction import Prediction


class PredictionRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_user_and_encounter(self, user_id: str, encounter_id: str) -> Prediction | None:
        return (
            self.db.query(Prediction)
            .filter(Prediction.user_id == user_id, Prediction.encounter_id == encounter_id)
            .first()
        )

    def create(self, prediction: Prediction) -> Prediction:
        self.db.add(prediction)
        self.db.commit()
        self.db.refresh(prediction)
        return prediction

    def update(self, prediction: Prediction, updates: dict) -> Prediction:
        for key, value in updates.items():
            setattr(prediction, key, value)
        self.db.add(prediction)
        self.db.commit()
        self.db.refresh(prediction)
        return prediction

    def list_by_user(self, user_id: str) -> list[Prediction]:
        return self.db.query(Prediction).filter(Prediction.user_id == user_id).all()
