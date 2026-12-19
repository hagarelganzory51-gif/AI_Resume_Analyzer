# AI Resume Analyzer

## Project Overview
AI Resume Analyzer is an AI-powered web application designed to analyze resumes (CVs) and evaluate how well they match a specific job description.

The system uses Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG) to extract relevant information from uploaded resumes, identify skills and qualifications, and provide intelligent feedback based on job requirements.

## Key Features
- Upload and analyze PDF resumes.
- Extract relevant information from CVs.
- Compare candidate skills and experience with job descriptions.
- Identify matching and missing skills.
- Generate AI-powered analysis and recommendations.
- Provide feedback to help candidates improve their resumes.

## Technologies Used
- **Python** – Main programming language.
- **FastAPI** – Backend API development.
- **LLM (Gemini API)** – AI-powered resume analysis.
- **RAG (Retrieval-Augmented Generation)** – Context-aware information retrieval.
- **LangChain** – LLM application development and orchestration.
- **ChromaDB** – Vector database for storing and retrieving embeddings.
- **HTML, CSS, JavaScript** – Frontend development.

## Project Workflow
1. Upload a CV in PDF format.
2. Extract and process resume content.
3. Split the extracted text into smaller chunks.
4. Generate embeddings and store them in a vector database.
5. Retrieve relevant information based on the job description.
6. Use the AI model to analyze the resume and generate feedback.
7. Display the analysis results to the user.

## Project Structure
- `agent/` – AI agent implementation.
- `backend/` – FastAPI backend.
- `frontend/` – Web application interface.
- `rag/` – Retrieval-Augmented Generation pipeline.
- `requirements.txt` – Project dependencies.
- `screenshots/` – Application screenshots.

## Project Goal
The main goal is to help job seekers understand how well their resumes match job opportunities and identify areas for improvement using AI.

