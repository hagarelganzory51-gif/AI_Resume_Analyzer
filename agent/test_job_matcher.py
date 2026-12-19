
import json

from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store
from agent.job_matcher import match_resume_with_job



chunks = [
    "The candidate knows Python and Java.",
    "The candidate has experience in Flutter development.",
    "The candidate built a mobile application using Flutter.",
    "The candidate knows HTML, CSS, and JavaScript.",
    "The candidate uses Git and GitHub."
]


job_description = """
We are looking for a Flutter Developer.

Required skills:
- Flutter
- Dart
- Firebase
- Git
- REST API
- Mobile application development
"""


embedding_model = get_embedding_model()


vector_store = create_vector_store(
    chunks,
    embedding_model,
    resume_id="job_match_test_v1"
)


result = match_resume_with_job(
    vector_store,
    job_description
)


print("\n===== JOB MATCH ANALYSIS =====\n")

print(
    json.dumps(
        result,
        ensure_ascii=False,
        indent=4
    )
)
