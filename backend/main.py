from typing import List
from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session

from backend.database.database import get_db
from backend.models.athlete import Athlete
from backend.schemas.athlete import AthleteCreate, AthleteResponse




app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Athletica AI!"}


# Temporary in-memory coach data
coaches_data = {
    1: {
        "id": 1,
        "name": "Coach Sarah",
        "sport": "Basketball",
    },
    2: {
        "id": 2,
        "name": "Coach Ahmed",
        "sport": "Football",
    },
}


@app.get("/coaches")
def list_coaches(sport: str | None = None):
    coaches = list(coaches_data.values())

    if sport is not None:
        coaches = [
            coach
            for coach in coaches
            if coach["sport"].lower() == sport.lower()
        ]

    return {
        "count": len(coaches),
        "coaches": coaches,
    }



@app.get("/coaches/{coach_id}")
def get_coach(coach_id: int):
    coach = coaches_data.get(coach_id)

    if coach is None:
        raise HTTPException(
            status_code=404,
            detail="Coach not found",
        )

    return coach




@app.get("/athletes")
def list_athletes(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    sport: str | None = None,
    school_id: int | None = None,
    search: str | None = None,
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db),
):
    query = db.query(Athlete)

    # Filter by sport
    if sport is not None:
        query = query.filter(Athlete.sport.ilike(sport))

    # Filter by school
    if school_id is not None:
        query = query.filter(Athlete.school_id == school_id)

    # Search by first or last name
    if search is not None:
        query = query.filter(
            (Athlete.first_name.ilike(f"%{search}%"))
            | (Athlete.last_name.ilike(f"%{search}%"))
        )

    # Allowed sorting fields
    sort_columns = {
        "id": Athlete.id,
        "first_name": Athlete.first_name,
        "date_of_birth": Athlete.date_of_birth,
        "height_cm": Athlete.height_cm,
        "weight_kg": Athlete.weight_kg,
    }

    sort_column = sort_columns.get(sort_by, Athlete.id)

    if order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    total = query.count()

    athletes = (
        query
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "items": athletes,
    }




@app.get("/athletes/{athlete_id}", response_model=AthleteResponse)
def get_athlete(
    athlete_id: int,
    db: Session = Depends(get_db),
):
    athlete = (
        db.query(Athlete)
        .filter(Athlete.id == athlete_id)
        .first()
    )

    if athlete is None:
        raise HTTPException(
            status_code=404,
            detail="Athlete not found",
        )

    return athlete



@app.post(
    "/athletes",
    response_model=AthleteResponse,
    status_code=201,
)
def create_athlete(
    athlete_data: AthleteCreate,
    db: Session = Depends(get_db),
):
    athlete = Athlete(
        first_name=athlete_data.first_name,
        last_name=athlete_data.last_name,
        date_of_birth=athlete_data.date_of_birth,
        sport=athlete_data.sport,
        position=athlete_data.position,
        height_cm=athlete_data.height_cm,
        weight_kg=athlete_data.weight_kg,
        school_id=athlete_data.school_id,
    )

    db.add(athlete)
    db.commit()
    db.refresh(athlete)

    return athlete


@app.put(
    "/athletes/{athlete_id}",
    response_model=AthleteResponse,
)
def update_athlete(
    athlete_id: int,
    athlete_data: AthleteCreate,
    db: Session = Depends(get_db),
):
    athlete = (
        db.query(Athlete)
        .filter(Athlete.id == athlete_id)
        .first()
    )

    if athlete is None:
        raise HTTPException(
            status_code=404,
            detail="Athlete not found",
        )

    athlete.first_name = athlete_data.first_name
    athlete.last_name = athlete_data.last_name
    athlete.date_of_birth = athlete_data.date_of_birth
    athlete.sport = athlete_data.sport
    athlete.position = athlete_data.position
    athlete.height_cm = athlete_data.height_cm
    athlete.weight_kg = athlete_data.weight_kg
    athlete.school_id = athlete_data.school_id

    db.commit()
    db.refresh(athlete)

    return athlete


@app.delete("/athletes/{athlete_id}")
def delete_athlete(
    athlete_id: int,
    db: Session = Depends(get_db),
):
    athlete = (
        db.query(Athlete)
        .filter(Athlete.id == athlete_id)
        .first()
    )

    if athlete is None:
        raise HTTPException(
            status_code=404,
            detail="Athlete not found",
        )

    db.delete(athlete)
    db.commit()

    return {
        "message": "Athlete deleted successfully"
    }




