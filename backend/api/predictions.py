from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.api.deps import get_current_user, get_db
from backend.schemas.prediction import PredictionCreate, PredictionOut, PredictionUpdate
from backend.services.prediction import PredictionService

router = APIRouter()


@router.post("/", response_model=PredictionOut, status_code=201)
def create_prediction(
    payload: PredictionCreate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = PredictionService(db)
    prediction = service.create_prediction(
        user_id=str(current_user.id),
        encounter_id=payload.encounter_id,
        data=payload.model_dump(exclude={"encounter_id"}),
    )
    if not prediction:
        existing = service.get_prediction(str(current_user.id), payload.encounter_id)
        if existing:
            raise HTTPException(status_code=409, detail="Prediction already exists")
        raise HTTPException(status_code=404, detail="Encounter not found")
    return prediction


@router.put("/{encounter_id}", response_model=PredictionOut)
def update_prediction(
    encounter_id: str,
    payload: PredictionUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = PredictionService(db)
    prediction = service.update_prediction(
        user_id=str(current_user.id),
        encounter_id=encounter_id,
        data=payload.model_dump(exclude_unset=True),
    )
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    return prediction


@router.get("/me", response_model=list[PredictionOut])
def read_my_predictions(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    service = PredictionService(db)
    return service.get_my_predictions(str(current_user.id))


@router.get("/{encounter_id}", response_model=PredictionOut)
def read_prediction(encounter_id: str, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    service = PredictionService(db)
    prediction = service.get_prediction(str(current_user.id), encounter_id)
    if not prediction:
        raise HTTPException(status_code=404, detail="Prediction not found")
    return prediction
