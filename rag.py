import json
import re
from functools import lru_cache
from pathlib import Path


CATALOG_PATH = Path(__file__).with_name("data").joinpath("shl_product_catalog.json")

ROLE_EXPANSIONS = {
    "developer": ["developer", "programming", "coding", "software", "java", "python"],
    "engineer": ["engineer", "programming", "coding", "software", "technical"],
    "backend": ["backend", "java", "python", "sql", "programming"],
    "frontend": ["frontend", "javascript", "react", "html", "css"],
    "manager": ["manager", "leadership", "supervisor", "management"],
    "sales": ["sales", "account", "customer", "business"],
    "support": ["support", "service", "customer", "contact"],
    "analyst": ["analyst", "data", "excel", "sql", "analysis"],
    "personality": ["personality", "opq", "motivation", "behavior"],
    "cognitive": ["cognitive", "verify", "ability", "reasoning"],
    "stakeholder": ["communication", "collaboration", "personality"],
}


def _tokens(text):
    return re.findall(r"[a-z0-9+#.]+", text.lower())


def _expanded_tokens(query):
    tokens = _tokens(query)
    expanded = list(tokens)

    for token in tokens:
        expanded.extend(ROLE_EXPANSIONS.get(token, []))

    return expanded


def _is_job_solution(name):
    lowered = name.lower()
    return (
        "solution" in lowered
        or "job focused assessment" in lowered
    )


def _normalize_test_type(item):
    keys = item.get("keys", [])
    if isinstance(keys, list):
        return ", ".join(key.strip() for key in keys if key and key.strip())
    return str(keys or "").strip()


def _normalize_job_levels(item):
    job_levels = item.get("job_levels", [])
    if isinstance(job_levels, list):
        return ", ".join(level.strip() for level in job_levels if level and level.strip())
    return str(job_levels or "").strip()


@lru_cache(maxsize=1)
def _load_catalog():
    rows = []
    seen = set()

    with CATALOG_PATH.open(encoding="utf-8") as file:
        catalog = json.load(file)

    for item in catalog:
        name = str(item.get("name", "")).strip()
        url = str(item.get("link", "")).strip()

        if not name or not url or name in seen or _is_job_solution(name):
            continue

        seen.add(name)

        test_type = _normalize_test_type(item)
        duration = str(item.get("duration", "")).strip()
        remote_testing = str(item.get("remote", "")).strip()
        adaptive_irt = str(item.get("adaptive", "")).strip()
        description = str(item.get("description", "")).strip()
        job_levels = _normalize_job_levels(item)
        languages = item.get("languages", [])
        languages_text = ", ".join(
            language.strip()
            for language in languages
            if isinstance(language, str) and language.strip()
        )

        content = " ".join(
            part for part in [
                name,
                test_type,
                duration,
                description,
                job_levels,
                languages_text,
            ]
            if part
        )

        rows.append({
            "name": name,
            "url": url,
            "duration": duration,
            "test_type": test_type,
            "remote_testing": remote_testing,
            "adaptive_irt": adaptive_irt,
            "content": content,
            "_tokens": set(_tokens(content)),
        })

    return rows


def _score(row, query_tokens, query_text):
    score = 0
    name = row["name"].lower()
    token_set = row["_tokens"]

    for token in query_tokens:
        if token in token_set:
            score += 4
        elif len(token) > 2 and not token.isdigit() and token in name:
            score += 2

    if "personality" in query_text and "p" in row["test_type"].lower():
        score += 6
    if "cognitive" in query_text and "a" in row["test_type"].lower():
        score += 6
    if any(word in query_text for word in ["knowledge", "skill", "technical", "coding", "programming"]):
        if "k" in row["test_type"].lower():
            score += 5
    if "java" in query_text and "java" in name:
        score += 12
    if "python" in query_text and "python" in name:
        score += 12
    if "sql" in query_text and "sql" in name:
        score += 12
    if "excel" in query_text and "excel" in name:
        score += 12

    return score


def retrieve_assessments(query: str):
    query_text = query.lower()
    query_tokens = _expanded_tokens(query)

    scored = []
    for row in _load_catalog():
        score = _score(row, query_tokens, query_text)
        if score > 0:
            scored.append((score, row))

    scored.sort(key=lambda item: (-item[0], item[1]["name"]))
    rows = [row for _, row in scored[:30]]

    if rows:
        return rows

    return _load_catalog()[:30]
