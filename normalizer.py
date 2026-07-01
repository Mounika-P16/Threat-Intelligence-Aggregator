def normalize_indicators(indicators):
    normalized = []
    seen = set()

    for item in indicators:
        value = item.strip().lower()

        if value not in seen:
            normalized.append(value)
            seen.add(value)

    return normalized