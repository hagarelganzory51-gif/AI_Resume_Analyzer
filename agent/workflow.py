
from agent.router import route_question
from agent.resume_agent import (
    create_resume_agent,
    run_resume_agent
)
from agent.skills_analyzer import analyze_skills
from agent.job_matcher import match_resume_with_job


def run_resume_workflow(
    question,
    vector_store,
    job_description=None
):


    route = route_question(question)



    if route == "skills":

        result = analyze_skills(vector_store)

        return {
            "route": route,
            "result": result
        }

    elif route == "job_match":

        if not job_description or not job_description.strip():
            return {
                "route": route,
                "result": (
                    "Please provide a job description "
                    "to compare with the resume."
                )
            }

        result = match_resume_with_job(
            vector_store,
            job_description
        )

        return {
            "route": route,
            "result": result
        }

    else:

        agent_llm, search_tool = create_resume_agent(
            vector_store
        )

        result = run_resume_agent(
            agent_llm,
            search_tool,
            question
        )

        return {
            "route": "resume_qa",
            "result": result
        }
