
from agent.conversation_memory import (
    create_conversation_chain,
    chat_with_resume
)



conversation_chain = create_conversation_chain()


session_id = "test_session_1"



question1 = """
The candidate knows Python and Flutter.
What skills does the candidate have?
"""

answer1 = chat_with_resume(
    conversation_chain,
    question1,
    session_id
)

print("\n===== FIRST ANSWER =====\n")
print(answer1)



question2 = "Which framework does the candidate know?"

answer2 = chat_with_resume(
    conversation_chain,
    question2,
    session_id
)

print("\n===== SECOND ANSWER =====\n")
print(answer2)
