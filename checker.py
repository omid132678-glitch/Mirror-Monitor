import requests
import time

from config import TIMEOUT


# ==========================================
# Check Mirrors
# ==========================================

def check_mirrors(mirror_list):

    results = []

    for mirror in mirror_list:

        try:

            start = time.perf_counter()

            response = requests.get(
                mirror,
                timeout=TIMEOUT
            )

            end = time.perf_counter()

            elapsed = (end - start) * 1000

            if response.status_code == 200:

                results.append({
                    "mirror": mirror,
                    "time": elapsed,
                    "status": "Success",
                    "error": ""
                })

            else:

                results.append({
                    "mirror": mirror,
                    "time": None,
                    "status": f"HTTP {response.status_code}",
                    "error": ""
                })

        except requests.exceptions.Timeout:

            results.append({
                "mirror": mirror,
                "time": None,
                "status": "Timeout",
                "error": "Request timed out"
            })

        except requests.exceptions.ConnectionError:

            results.append({
                "mirror": mirror,
                "time": None,
                "status": "Connection Error",
                "error": "Unable to connect to mirror"
            })

        except requests.exceptions.RequestException as e:

            results.append({
                "mirror": mirror,
                "time": None,
                "status": "Request Error",
                "error": str(e)
            })

    return results

# ==========================================
# Find Best Mirror
# ==========================================

def find_best_mirror(results):

    successful = [
        item
        for item in results
        if item["time"] is not None
    ]

    if not successful:
        return None

    return min(
        successful,
        key=lambda x: x["time"]
    )