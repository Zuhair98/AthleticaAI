from datetime import date

from pydantic import BaseModel


class AthleteCreate(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: date
    sport: str
    position: str | None = None
    height_cm: float | None = None
    weight_kg: float | None = None
    school_id: int | None = None


class AthleteResponse(AthleteCreate):
    id: int

    model_config = {
        "from_attributes": True
    }
