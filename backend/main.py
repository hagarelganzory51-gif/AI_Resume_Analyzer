
import os
import shutil
import tempfile
import uuid

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    HTTPException
)
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.pdf_reader import extract_text_from_pdf
from rag.text_splitter import split_text
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store

from agent.workflow import run_resume_workflow
from agent.conversation_memory import (
    create_conversation_chain,
    chat_with_resume
)


app = FastAPI(
    title="AI Resume Analyzer",
    description="An AI-powered application that analyzes resumes and compares them with job descriptions.",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


embedding_model = get_embedding_model()


resume_stores = {}
conversation_chains = {}


class ChatRequest(BaseModel):
    resume_id: str
    question: str
    session_id: str | None = None


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Analyzer API",
        "status": "Running"
    }


@app.post("/analyze")
def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF file."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    try:
        resume_id = str(uuid.uuid4())

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            shutil.copyfileobj(file.file, temp_file)
            temp_path = temp_file.name

        try:
            resume_text = extract_text_from_pdf(temp_path)
        finally:
            os.remove(temp_path)

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF."
            )

        chunks = split_text(resume_text)

        vector_store = create_vector_store(
            chunks,
            embedding_model,
            resume_id=resume_id
        )

       
        resume_stores[resume_id] = vector_store

       
        conversation_chains[resume_id] = create_conversation_chain(
            vector_store
        )

        workflow_result = run_resume_workflow(
            question=(
                "Compare the candidate's resume with the provided "
                "job description and identify matching and missing skills."
            ),
            vector_store=vector_store,
            job_description=job_description
        )

        analysis = workflow_result["result"]

        return {
            "resume_id": resume_id,
            "filename": file.filename,
            "analysis": analysis
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(error)}"
        )

    finally:
        file.file.close()


@app.post("/chat")
def chat(request: ChatRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    resume_id = request.resume_id

    if resume_id not in resume_stores:
        raise HTTPException(
            status_code=404,
            detail="Resume not found. Please upload the resume again."
        )

    try:
        session_id = request.session_id or str(uuid.uuid4())

        answer = chat_with_resume(
            conversation_chain=conversation_chains[resume_id],
            vector_store=resume_stores[resume_id],
            question=request.question,
            session_id=session_id
        )

        return {
            "resume_id": resume_id,
            "session_id": session_id,
            "question": request.question,
            "answer": answer
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Chat failed: {str(error)}"
        )
