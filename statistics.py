def calculate_statistics(results):
    stats = {
        "total": len(results),
        "ip": 0,
        "domain": 0,
        "url": 0,
        "email": 0,
        "hash": 0
    }

    for item in results:
        if item["type"] == "IP Address":
            stats["ip"] += 1
        elif item["type"] == "Domain":
            stats["domain"] += 1
        elif item["type"] == "URL":
            stats["url"] += 1
        elif item["type"] == "Email":
            stats["email"] += 1
        elif "Hash" in item["type"]:
            stats["hash"] += 1

    return stats