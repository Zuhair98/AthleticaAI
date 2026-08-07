from backend.database.database import SessionLocal

from backend.models.athlete import Athlete

db = SessionLocal()

athletes = db.query(Athlete).all()

print("Number of athletes:", len(athletes))

for athlete in athletes:
    print(
        athlete.id,
        athlete.first_name,
        athlete.last_name,
        athlete.sport,
    )

db.close()
