from fastapi import FastAPI

from azure import extract_data_from_llm
from database import SessionDep, create_db_and_tables, save_extracted_data_to_db

app = FastAPI()


@app.on_event("startup")
def startup_event():
    create_db_and_tables()


@app.post("/extract")
def extract_data(data: str, session: SessionDep):
    """extract data from the input using llm"""
    extraction = extract_data_from_llm(data)
    # save the extracted data to the database
    saved_user = save_extracted_data_to_db(extraction, session)
    return {
        "extracted_data": extraction,
        "saved_user_id": saved_user.id,
        "message": "Data extracted and saved successfully",
    }
