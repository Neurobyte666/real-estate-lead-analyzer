import re


def extract_location(text):
    cities = [
        "Mannheim",
        "Heidelberg",
        "Frankfurt",
        "Berlin",
        "Hamburg",
        "Munich",
        "Stuttgart"
    ]

    for city in cities:
        if re.search(r"\b" + city + r"\b", text, re.IGNORECASE):
            return city

    return None


def extract_budget(text):
    pattern = (
        r"\bbudget\s*(?:is|of|:)?\s*"
        r"(?:up to\s*)?€\s*"
        r"(\d{1,3}(?:,\d{3})+|\d+)(?!\d|[.,]\d)"
    )

    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        budget = int(match.group(1).replace(",", ""))

        if budget > 0:
            return budget

    return None


def extract_timeline(text):
    pattern = (
        r"\b(?:buy|purchase)\s+(?:within|in)\s+"
        r"([1-9]\d*)\s+months?\b"
    )

    match = re.search(pattern, text, re.IGNORECASE)

    if match:
        return int(match.group(1))

    return None


def analyze_lead(text):
    location = extract_location(text)
    budget = extract_budget(text)
    timeline = extract_timeline(text)

    score = 0
    missing_information = []

    if location is not None:
        score += 30
    else:
        missing_information.append("Location")

    if budget is not None:
        score += 40
    else:
        missing_information.append("Budget")

    if timeline is not None:
        score += 30
    else:
        missing_information.append("Purchasing timeline")

    return {
        "location": location,
        "budget": budget,
        "timeline_months": timeline,
        "score": score,
        "missing_information": missing_information
    }