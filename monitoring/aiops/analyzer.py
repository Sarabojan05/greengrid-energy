import sys
import re
import json
from collections import Counter
from datetime import datetime, timezone

def analyze_logs(lines):
    counts = Counter()

    for line in lines:
        # Ignore duplicate detail lines following malformed-request entries
        if "HTTPStatus." in line:
            continue

        match = re.search(r'\bcode (\d{3})\b', line)

        if not match:
            match = re.search(r'"\s+(\d{3})\s', line)

        if match:
            counts[match.group(1)] += 1

    incidents = []

    for status, count in sorted(counts.items()):
        code = int(status)

        if code >= 500:
            severity = "HIGH"
            cause = "Application or server error"
            action = "Review application logs and server health"
        elif code == 400:
            severity = "MEDIUM"
            cause = "Malformed or unsupported client request"
            action = "Review request patterns and protocol configuration"
        elif code == 404:
            severity = "LOW"
            cause = "Requested resource was not found"
            action = "Review requested paths and application routes"
        else:
            severity = "INFO"
            cause = "HTTP response recorded"
            action = "Continue monitoring"

        incidents.append({
            "http_status": code,
            "event_count": count,
            "severity": severity,
            "possible_cause": cause,
            "recommended_action": action,
            "requires_human_review": True
        })

    return {
        "report": "GreenGrid AIOps Log Analysis",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "analysis_type": "Rule-based operational analysis",
        "total_events": sum(counts.values()),
        "status_counts": dict(counts),
        "incidents": incidents,
        "automated_remediation": False
    }

if __name__ == "__main__":
    print(json.dumps(analyze_logs(sys.stdin), indent=4))
