import requests

API_KEY = "sk-live-suuqGtdIYZLqNHDxBJWCmkSd1iBtfcnQqD22eofc"
BASE_URL = "https://jobs.indianapi.in/jobs"


def fetch_jobs(limit=20):

    headers = {
        "X-Api-Key": API_KEY
    }

    params = {
        "limit": str(limit)
    }

    try:
        res = requests.get(BASE_URL, headers=headers, params=params)
        res.raise_for_status()
        return res.json()

    except Exception as e:
        print("Job API error:", e)
        return []
