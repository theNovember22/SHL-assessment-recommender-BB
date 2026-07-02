from chain import generate_response

messages = [
    {
        "role": "user",
        "content": "I need a Java backend developer with 3 years experience."
    }
]

result = generate_response(messages)

print(result)