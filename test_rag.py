from rag import retrieve_assessments

results = retrieve_assessments(
    "Java developer with 3 years experience"
)

print("=" * 80)

for i, item in enumerate(results, start=1):

    print(f"\nAssessment {i}")

    print("Name:", item["name"])

    print("Duration:", item["duration"])

    print("Type:", item["test_type"])

    print("URL:", item["url"])

    print("-" * 80)