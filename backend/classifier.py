import re


def classify_issue(title: str, description: str):
    text = f"{title} {description}".lower()

    def contains(words):
        return any(re.search(r"\b" + re.escape(word) + r"\b", text) for word in words)

    category = "General"
    priority = "Low"

    if contains(["streetlight", "light", "dark", "unsafe"]):
        category = "Public Safety"

    elif contains(["crosswalk", "intersection", "traffic", "car", "road safety"]):
        category = "Road Safety"

    elif contains(["wheelchair", "accessible", "accessibility", "ramp"]):
        category = "Accessibility"

    elif contains(["pothole", "sidewalk", "road damage", "damaged road"]):
        category = "Infrastructure"

    elif contains(["trash", "garbage", "litter", "waste"]):
        category = "Sanitation"

    if contains(["dangerous", "unsafe", "injury", "crash", "blocked"]):
        priority = "High"

    elif contains(["broken", "damaged", "difficult", "large"]):
        priority = "Medium"

    return {
        "category": category,
        "priority": priority,
    }