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

# 1️⃣ Get current user
user_resp = requests.get(
    f"{BASE_URL}/users/me",
    headers=headers
)
user_uri = user_resp.json()["resource"]["uri"]

# 2️⃣ Get scheduled events
events_resp = requests.get(
    f"{BASE_URL}/scheduled_events",
    headers=headers,
    params={"user": user_uri}
)
events = events_resp.json()["collection"]

emails = []

# 3️⃣ For each event, fetch invitees
for event in events:
    event_uuid = event["uri"].split("/")[-1]

    invitees_resp = requests.get(
        f"{BASE_URL}/scheduled_events/{event_uuid}/invitees",
        headers=headers
    )

    invitees = invitees_resp.json()["collection"]

    for invitee in invitees:
        emails.append(invitee["email"])

# 4️⃣ Deduplicate
unique_emails = list(set(emails))

print("Invitee Emails:")
for email in unique_emails:
    print(email)
