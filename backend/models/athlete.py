from pydantic import BaseModel


class Athlete(BaseModel):
    id: int
    name: str
    age: int
    sport: str
    