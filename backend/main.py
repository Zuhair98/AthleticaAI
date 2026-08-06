from fastapi import FastAPI, HTTPException

from backend.models.athlete import Athlete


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


athletes_data: dict[int, Athlete] = {
    1: Athlete(
        id=1,
        name="Ali Hassan",
        age=17,
        sport="Football",
    )
}



@app.get("/athletes/{athlete_id}")
def get_athlete(athlete_id: int):
    athlete = athletes_data.get(athlete_id)

    if athlete is None:
        raise HTTPException(
            status_code=404,
            detail="Athlete not found",
        )

    return athlete

@app.post("/athletes", status_code=201)
def create_athlete(athlete: Athlete):
    if athlete.id in athletes_data:
        raise HTTPException(
            status_code=409,
            detail="Athlete already exists",
        )

    athletes_data[athlete.id] = athlete
    return athlete

@app.put("/athletes/{athlete_id}")
def update_athlete(athlete_id: int, athlete: Athlete):
    if athlete_id not in athletes_data:
        raise HTTPException(
            status_code=404,
            detail="Athlete not found",
        )

    if athlete.id != athlete_id:
        raise HTTPException(
            status_code=400,
            detail="Athlete ID in the request body must match the URL",
        )

    athletes_data[athlete_id] = athlete
    return athlete

@app.delete("/athletes/{athlete_id}")
def delete_athlete(athlete_id: int):
    athlete = athletes_data.pop(athlete_id, None)

    if athlete is None:
        raise HTTPException(
            status_code=404,
            detail="Athlete not found",
        )

    return {
        "message": "Athlete deleted successfully"
    }
