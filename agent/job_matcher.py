
import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()




class ResumeJobMatch(BaseModel):

    match_score: int = Field(
        description="Estimated resume match score from 0 to 100",
        ge=0,
        le=100
    )

    score_reason: str = Field(
        description="Explanation of the match score"
    )

    matching_skills: list[str] = Field(
        description="Skills required by the job and mentioned or demonstrated in the resume"
    )

    missing_skills: list[str] = Field(
        description="Job requirements not mentioned or demonstrated in the resume"
    )

    strengths: list[str] = Field(
        description="Candidate strengths based on the resume"
    )

    suggestions: list[str] = Field(
        description="Practical suggestions to improve the resume"
    )


def match_resume_with_job(vector_store, job_description):


   
    documents = vector_store.similarity_search(
        job_description,
        k=10
    )


    
    resume_context = "\n\n".join(
        document.page_content for document in documents
    )

    if not resume_context.strip():
        raise ValueError("No relevant information found in the resume.")


   
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )


    structured_llm = llm.with_structured_output(
        ResumeJobMatch
    )


    prompt = f"""
You are an expert AI Resume Analyzer.

Compare the candidate's resume with the job description.

RESUME INFORMATION:
{resume_context}

JOB DESCRIPTION:
{job_description}

Analyze the match carefully and provide:

1. Match Score:
Give an estimated score from 0 to 100 based on the
candidate's demonstrated qualifications.

2. Matching Skills:
List all job requirements explicitly mentioned or clearly
demonstrated in the resume.

3. Missing Skills:
List only job requirements that are not mentioned
and cannot reasonably be demonstrated by the resume.

4. Strengths:
Identify the candidate's strongest qualifications.

5. Suggestions:
Provide practical suggestions to improve the resume.

IMPORTANT RULES:

- Use only the information in the resume.
- Never invent skills or experience.
- Recognize equivalent wording and demonstrated abilities.
- A skill can be demonstrated through a project or activity,
  even if the exact job-description wording is different.
- For example, building a mobile application using Flutter
  demonstrates mobile application development.
- Do not classify a demonstrated skill as missing.
- Missing from the resume does not necessarily mean the
  candidate does not possess that skill.
- Do not assume that knowing Flutter automatically proves
  knowledge of Dart unless Dart is explicitly mentioned.
- The score is an estimate, not an objective measurement.
- Do not give a candidate credit for skills without evidence.

Return a balanced and accurate analysis.
"""


    response = structured_llm.invoke(prompt)


    return response.model_dump()
