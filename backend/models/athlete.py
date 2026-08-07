from sqlalchemy import Column, Integer, String, Date, Numeric

from backend.database.database import Base


class Athlete(Base):
    __tablename__ = "athletes"

    id = Column(Integer, primary_key=True, index=True)

    first_name = Column(String)

    last_name = Column(String)

    date_of_birth = Column(Date)

    sport = Column(String)

    position = Column(String)

    height_cm = Column(Numeric)

    weight_kg = Column(Numeric)

    school_id = Column(Integer)

