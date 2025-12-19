import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_TOKEN = os.getenv("CALENDY_API_KEY")
BASE_URL = "https://api.calendly.com"
headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}
def check_status(emailz:str = None):
    #  Get current user
    user_resp = requests.get(
        f"{BASE_URL}/users/me",
        headers=headers
    )
    user_uri = user_resp.json()["resource"]["uri"]

    #  Get scheduled events
    events_resp = requests.get(
        f"{BASE_URL}/scheduled_events",
        headers=headers,
        params={"user": user_uri}
    )
    events = events_resp.json()["collection"]

    emails = []
    eventx = []

    # For each event, fetch invitees
    for event in events:
        event_uuid = event["uri"].split("/")[-1]
      
        invitees_resp = requests.get(
            f"{BASE_URL}/scheduled_events/{event_uuid}/invitees",
            headers=headers
        )

        invitees = invitees_resp.json()["collection"]

        for invitee in invitees:
            emails.append(invitee["email"])
            eventx.append({
        "uuid": event["uri"].split("/")[-1],
        "name": invitee["name"],
        "email": invitee["email"],
        "start_time": event["start_time"],
        "end_time": event["end_time"]

    })

    #  Deduplicate
    unique_emails = list(set(emails))
    if emailz in unique_emails:
        return True,eventx
    return False,eventx
