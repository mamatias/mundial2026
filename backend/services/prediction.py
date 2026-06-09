from sqlalchemy.orm import Session

from backend.models.prediction import Prediction
from backend.repositories.encounter import EncounterRepository
from backend.repositories.prediction import PredictionRepository


class PredictionService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.prediction_repo = PredictionRepository(db)
        self.encounter_repo = EncounterRepository(db)

    def create_prediction(self, user_id: str, encounter_id: str, data: dict) -> Prediction | None:
        encounter = self.encounter_repo.get(encounter_id)
        if not encounter:
            return None
        existing = self.prediction_repo.get_by_user_and_encounter(user_id, encounter_id)
        if existing:
            return None
        prediction = Prediction(user_id=user_id, encounter_id=encounter_id, **data)
        return self.prediction_repo.create(prediction)

    def update_prediction(self, user_id: str, encounter_id: str, data: dict) -> Prediction | None:
        prediction = self.prediction_repo.get_by_user_and_encounter(user_id, encounter_id)
        if not prediction:
            return None
        return self.prediction_repo.update(prediction, data)

    def get_my_predictions(self, user_id: str) -> list[Prediction]:
        return self.prediction_repo.list_by_user(user_id)

    def get_prediction(self, user_id: str, encounter_id: str) -> Prediction | None:
        return self.prediction_repo.get_by_user_and_encounter(user_id, encounter_id)
