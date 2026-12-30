import math

import requests

from config import get_config

BASE_URL = "https://api.pishock.com"

session = requests.Session()


def get_headers():
    config = get_config()

    api_key = config["api_key"].strip()

    if not api_key:
        raise ValueError("PiShock API key is missing")

    return {"X-PiShock-Api-Key": api_key}


def get_account():
    response = session.get(
        f"{BASE_URL}/Account",
        headers=get_headers(),
        timeout=10,
    )
    response.raise_for_status()

    return response.json()


def get_shockers(user_id):
    response = session.get(
        f"{BASE_URL}/Share/GetShared",
        headers=get_headers(),
        timeout=10,
    )
    response.raise_for_status()

    shockers = response.json()
    shockers = [s for s in shockers if s["OwnerId"] == user_id and not s["Paused"]]

    if any(not s["IsV3"] for s in shockers):
        raise RuntimeError("All PiShock devices must support V3")

    return shockers


def operate(shocker_id, operation, duration, intensity):
    try:
        duration_seconds = float(duration)
        intensity = round(float(intensity))
    except (TypeError, ValueError):
        raise ValueError("Duration and intensity must be numbers")
    
    if operation not in [0, 1, 2]:
        raise ValueError("Operation type must be 0 (shock), 1 (vibrate), or 2 (beep)")

    duration_ms = round(duration_seconds * 1000) # convert seconds to ms
    duration_ms = max(16, min(duration_ms, 15000))  # clamp duration between 16 - 15000 ms
    intensity = max(1, min(intensity, 100))  # clamp intensity between 1 and 100

    response = session.post(
        f"{BASE_URL}/Shockers/OperateById/{shocker_id}",
        headers=get_headers(),
        json={
            "AgentName": "tychos-pishock-integrations",
            "Operation": operation,
            "Duration": duration_ms,
            "Intensity": intensity,
            "IntensityAsPercentage": False,
        },
        timeout=10,
    )

    response.raise_for_status()
    return True


# ref https://pishock.helpscoutdocs.com/article/32-api
# {
#   "AgentName": "string",    // What shows up in the logs
#   "Operation": 0,           // Device Operation, 0 = shock, 1 = vibrate, 2 = beep
#   "Duration": 0,            // Duration in MS 16-15,000ms
#   "Intensity": 0,           // Intensity 1-100
#   "IntensityAsPercentage": false // If the intensity should be treated as a percantage of the users max intensity
# }
