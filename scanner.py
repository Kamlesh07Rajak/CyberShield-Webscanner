import random

def start_scan(target_url):

    sample_vulnerabilities = [

        {
            "name": "SQL Injection",
            "risk": "High",
            "confidence": "High",
            "description": "Possible SQL Injection vulnerability detected.",
            "solution": "Use parameterized queries.",
            "url": target_url
        },

        {
            "name": "Cross Site Scripting (XSS)",
            "risk": "Medium",
            "confidence": "Medium",
            "description": "User input is not properly sanitized.",
            "solution": "Validate and sanitize user input.",
            "url": target_url
        },

        {
            "name": "Missing Content Security Policy",
            "risk": "Low",
            "confidence": "High",
            "description": "Content Security Policy header is missing.",
            "solution": "Configure the CSP header.",
            "url": target_url
        },

        {
            "name": "Missing X-Frame-Options Header",
            "risk": "Low",
            "confidence": "High",
            "description": "Clickjacking protection is missing.",
            "solution": "Add the X-Frame-Options header.",
            "url": target_url
        },

        {
            "name": "Information Disclosure",
            "risk": "Info",
            "confidence": "Low",
            "description": "Server reveals software version.",
            "solution": "Hide server version information.",
            "url": target_url
        }

    ]

    alerts = random.sample(sample_vulnerabilities, random.randint(3,5))

    high = sum(1 for a in alerts if a["risk"] == "High")
    medium = sum(1 for a in alerts if a["risk"] == "Medium")
    low = sum(1 for a in alerts if a["risk"] == "Low")
    info = sum(1 for a in alerts if a["risk"] == "Info")

    return {

        "target": target_url,

        "high": high,

        "medium": medium,

        "low": low,

        "info": info,

        "total": len(alerts),

        "alerts": alerts

    }