from conversation import (
    needs_clarification,
    build_search_query,
)

messages = [
    {
        "role": "user",
        "content": "I need an assessment."
    }
]

print(needs_clarification(messages))

messages = [
    {
        "role": "user",
        "content": "I need a Java backend developer with 3 years experience."
    }
]

print(needs_clarification(messages))

print(build_search_query(messages))