from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.responses import FileResponse

from parser import extract_pdf_text
from ai_engine import fill_template, ask_document_question
from pdf_generator import create_pdf

import os
import json
import re

app = FastAPI()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

DOCUMENT_TEXT = ""
BOARD_NOTE_DATA = {}


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():

    return {
        "message": "Bank Document AI Running"
    }


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    global DOCUMENT_TEXT

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    extracted_text = extract_pdf_text(file_path)

    DOCUMENT_TEXT = extracted_text

    return {
        "filename": file.filename,
        "text": extracted_text
    }


@app.post("/generate-draft")
async def generate_draft(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    extracted_text = extract_pdf_text(file_path)

    draft = fill_template(extracted_text)

    return {
        "filename": file.filename,
        "draft": draft
    }


def extract_json(ai_result):

    match = re.search(
        r'\{.*\}',
        ai_result,
        re.DOTALL
    )

    if not match:
        raise Exception("No JSON found in AI response")

    json_text = match.group()

    return json.loads(json_text)


@app.post("/generate-board-note")
async def generate_board_note(file: UploadFile = File(...)):

    global BOARD_NOTE_DATA

    try:

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(file_path, "wb") as buffer:
            buffer.write(await file.read())

        extracted_text = extract_pdf_text(file_path)

        print("TEXT EXTRACTED SUCCESSFULLY")

        ai_result = fill_template(extracted_text)

        print("========== AI OUTPUT ==========")
        print(ai_result)
        print("================================")

        data = extract_json(ai_result)

        BOARD_NOTE_DATA = data

        pdf_file = create_pdf(data)

        return FileResponse(
            path=pdf_file,
            filename="Board_Note.pdf",
            media_type="application/pdf"
        )

    except Exception as e:

        print("ERROR:", str(e))

        return {
            "status": "error",
            "message": str(e)
        }


@app.post("/ask-question")
async def ask_question(data: QuestionRequest):

    global BOARD_NOTE_DATA

    if not BOARD_NOTE_DATA:

        return {
            "message": "Please generate board note first"
        }

    question = data.question.lower()

    if "reference" in question:
        answer = BOARD_NOTE_DATA.get("reference_no", "")

    elif "department" in question:
        answer = BOARD_NOTE_DATA.get("department", "")

    elif "subject" in question:
        answer = BOARD_NOTE_DATA.get("subject", "")

    elif "executive" in question:
        answer = BOARD_NOTE_DATA.get(
            "executive_summary",
            ""
        )

    elif "scope" in question:
        answer = BOARD_NOTE_DATA.get(
            "scope_of_note",
            ""
        )

    elif "purpose" in question:
        answer = BOARD_NOTE_DATA.get(
            "purpose",
            ""
        )

    elif "agenda" in question:
        answer = BOARD_NOTE_DATA.get(
            "agenda_number",
            ""
        )

    elif "meeting" in question:
        answer = BOARD_NOTE_DATA.get(
            "meeting_date",
            ""
        )

    elif "prepared" in question:
        answer = BOARD_NOTE_DATA.get(
            "prepared_by",
            ""
        )

    elif "approved" in question:
        answer = BOARD_NOTE_DATA.get(
            "approved_by",
            ""
        )

    else:
        answer = ask_document_question(
            DOCUMENT_TEXT,
            data.question
        )

    return {
        "question": data.question,
        "answer": answer
    }