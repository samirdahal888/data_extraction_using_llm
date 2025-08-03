# create a database like sqlite or postgresql
import json
from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

from module import Userdata

DATABASE_URL = "sqlite:///./test.db"  # Example for SQLite, change as needed

engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# create a session to interact with the database
def get_session():
    with Session(engine) as session:
        yield session


# make dependency for session

SessionDep = Annotated[Session, Depends(get_session)]


def save_extracted_data_to_db(extracted_data: dict, session: Session):
    """Save extracted data to the database."""
    userdata = Userdata(
        name=extracted_data.get("name"),
        age=extracted_data.get("age"),
        salary=extracted_data.get("salary"),
        experience=extracted_data.get("experience"),
        skills=json.dumps(
            extracted_data.get("skills", [])
        ),  # Convert list to JSON string
    )
    session.add(userdata)
    session.commit()
    session.refresh(userdata)
    return userdata
