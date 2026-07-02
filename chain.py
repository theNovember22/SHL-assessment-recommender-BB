from rag import retrieve_assessments
from llm import ask_llm
from prompts import SYSTEM_PROMPT

from conversation import (
    detect_intent,
    clarification_question,
    build_search_query,
    is_out_of_scope,
)


def _format_recommendation(assessment):
    duration = assessment["duration"]

    if str(duration).lower() == "nan":
        duration = ""

    return {
        "name": assessment["name"],
        "url": assessment["url"],
        "duration": duration,
        "test_type": assessment["test_type"],
        "remote_testing": assessment["remote_testing"],
        "adaptive_irt": assessment["adaptive_irt"],
    }


def generate_response(messages):
    """
    Main recommendation pipeline.
    """

    # -------------------------------------------------------
    # STEP 1: Reject unrelated queries
    # -------------------------------------------------------
    if is_out_of_scope(messages):
        return {
            "reply": "I can only help with SHL assessment recommendations from the SHL catalog.",
            "recommendations": [],
            "end_of_conversation": True,
        }

    # -------------------------------------------------------
    # STEP 2: Detect user intent
    # -------------------------------------------------------
    intent = detect_intent(messages)

    # -------------------------------------------------------
    # STEP 3: Ask clarification if needed
    # -------------------------------------------------------
    if intent == "clarification":
        return {
            "reply": clarification_question(),
            "recommendations": [],
            "end_of_conversation": False,
        }

    # -------------------------------------------------------
    # STEP 4: Build search query from entire conversation
    # -------------------------------------------------------
    search_query = build_search_query(messages)

    # -------------------------------------------------------
    # STEP 5: Retrieve candidate assessments
    # -------------------------------------------------------
    candidates = retrieve_assessments(search_query)

    # -------------------------------------------------------
    # STEP 6: Build context for Groq
    # -------------------------------------------------------
    context = ""

    for i, assessment in enumerate(candidates, start=1):

        duration = assessment["duration"]

        if str(duration).lower() == "nan":
            duration = ""

        context += f"""
Assessment {i}

Name: {assessment['name']}
Type: {assessment['test_type']}
Duration: {duration}
Remote Testing: {assessment['remote_testing']}
Adaptive IRT: {assessment['adaptive_irt']}
URL: {assessment['url']}
Catalog Notes: {assessment.get('content', '')}

"""

    # -------------------------------------------------------
    # STEP 7: Prompt the LLM
    # -------------------------------------------------------
    prompt = f"""
{SYSTEM_PROMPT}

Conversation History:
{search_query}

Candidate Assessments:
{context}

You are an SHL Assessment Recommendation Expert.

Your job is to analyze the ENTIRE conversation, not just the latest message.
Detected intent: {intent}

Rules:

1. If the latest message modifies an earlier request
(example: "also include personality assessments"),
combine both requests.

2. Recommend ONLY assessments listed above.

3. Never invent assessment names.

4. Recommend between 1 and 10 assessments only when the user is asking for a shortlist.

5. Explain WHY every recommended assessment matches.

6. If multiple technical assessments exist,
choose the strongest ones.

7. Prefer assessments that directly match the requested role and skills.

8. For comparison requests, compare only assessments listed in the catalog context.
Return a grounded comparison in "reply" and set "selected_assessments" to [] unless
the user also asks for a final shortlist.

Return ONLY valid JSON.

Example:

{{
    "reply":"...",

    "selected_assessments":[
        "Java 8 (New)",
        "Programming Concepts"
    ]
}}
"""

    try:
        llm_output = ask_llm(prompt)
    except Exception:
        llm_output = {
            "reply": "Here are the strongest catalog matches I found for that hiring need.",
            "selected_assessments": [
                assessment["name"]
                for assessment in candidates[:5]
            ],
        }

    # -------------------------------------------------------
    # STEP 8: Filter only selected assessments
    # -------------------------------------------------------
    selected = {
        name.strip()
        for name in llm_output.get("selected_assessments", [])
        if isinstance(name, str)
    }

    recommendations = []

    for assessment in candidates:

        if assessment["name"] not in selected:
            continue

        recommendations.append(_format_recommendation(assessment))

        if len(recommendations) == 10:
            break

    if intent != "comparison" and not recommendations:
        recommendations = [
            _format_recommendation(assessment)
            for assessment in candidates[:5]
        ]

    # -------------------------------------------------------
    # STEP 9: Return final response
    # -------------------------------------------------------
    return {
        "reply": llm_output.get(
            "reply",
            llm_output.get("response",
            "Here are the recommended assessments."
            )
        ),
        "recommendations": recommendations,
        "end_of_conversation": bool(recommendations) or intent == "comparison",
    }
    
