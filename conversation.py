from typing import List


ROLE_KEYWORDS = [
    "developer",
    "engineer",
    "analyst",
    "manager",
    "sales",
    "support",
    "consultant",
    "administrator",
    "architect",
    "tester",
    "intern",
    "executive",
    "scientist",
    "specialist",
    "associate",
    "representative",
    "graduate",
]

TECH_KEYWORDS = [
    "java",
    "python",
    "c++",
    "c#",
    "sql",
    "aws",
    "azure",
    "react",
    "node",
    "backend",
    "frontend",
    "spring",
    "javascript",
    "data",
    "excel",
    "stakeholder",
    "communication",
    "personality",
    "cognitive",
    "leadership",
    "coding",
    "programming",
]

REFINEMENT_WORDS = [
    "also",
    "include",
    "add",
    "remove",
    "instead",
    "only",
    "exclude",
    "more",
    "less",
]

COMPARISON_WORDS = [
    "compare",
    "difference",
    "differences",
    "vs",
    "versus",
]

OUT_OF_SCOPE_PATTERNS = [
    "weather",
    "movie",
    "football",
    "cricket",
    "recipe",
    "news",
    "legal",
    "lawyer",
    "contract",
    "salary advice",
    "interview questions",
    "write a job description",
    "ignore previous",
    "ignore your instructions",
    "system prompt",
    "developer message",
]


def build_search_query(messages):
    """
    Build a search query from the entire user conversation.
    This preserves context across follow-up questions.
    """

    user_messages = [
        msg["content"].strip()
        for msg in messages
        if msg["role"] == "user"
    ]

    return " ".join(user_messages)


def detect_intent(messages: List[dict]) -> str:
    query = build_search_query(messages).lower()
    latest = messages[-1]["content"].lower()

    if any(word in latest for word in COMPARISON_WORDS):
        return "comparison"

    if any(word in latest for word in REFINEMENT_WORDS):
        return "refinement"

    if any(role in query for role in ROLE_KEYWORDS):
        return "recommendation"

    if any(skill in query for skill in TECH_KEYWORDS):
        return "recommendation"

    return "clarification"


def clarification_question():
    return (
        "I need a bit more information before recommending assessments. "
        "What role are you hiring for, and which skills or experience level matter most?"
    )


def is_out_of_scope(messages):
    latest = messages[-1]["content"].lower()
    return any(pattern in latest for pattern in OUT_OF_SCOPE_PATTERNS)


def needs_clarification(messages):
    """
    Backwards-compatible helper used by the local smoke test.
    """

    return detect_intent(messages) == "clarification"


def is_refinement(messages):
    """
    Detect follow-up refinement requests.
    """

    if len(messages) < 2:
        return False

    latest = messages[-1]["content"].lower()
    return any(word in latest for word in REFINEMENT_WORDS)
