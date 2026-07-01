from collections import Counter

def correlate_indicators(indicators):

    counts = Counter(indicators)

    correlated = []

    for indicator, count in counts.items():

        if count >= 3:
            severity = "High"

        elif count == 2:
            severity = "Medium"

        else:
            severity = "Low"

        correlated.append({
            "indicator": indicator,
            "count": count,
            "severity": severity
        })

    return correlated