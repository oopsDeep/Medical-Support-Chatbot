from typing import Optional, List


def extract_age(text: str) -> Optional[int]:
    for word in text.split():
        if word.isdigit():
            return int(word)
    return None


def parse_list_from_text(text: str) -> List[str]:
    text = text.strip()
    if not text:
        return []

    # comma-separated
    if "," in text:
        return [t.strip() for t in text.split(",") if t.strip()]

    # "and" separator
    if " and " in text.lower():
        return [t.strip() for t in text.split(" and ") if t.strip()]

    return [text]
