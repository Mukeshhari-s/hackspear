from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from fastapi import Request
import os

app = FastAPI()

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

SCOPES = ["https://www.googleapis.com/auth/calendar"]

flow = Flow.from_client_secrets_file(
    "client_secret.json",
    scopes=SCOPES,
    redirect_uri="http://localhost:8000/auth/callback"
)

@app.get("/")
def home():
    return {"message": "Go to /login to connect Google Calendar"}

@app.get("/login")
def login():
    auth_url, state = flow.authorization_url()
    return RedirectResponse(auth_url)

@app.get("/auth/callback")


@app.get("/auth/callback")
def callback(request: Request):
    flow.fetch_token(authorization_response=str(request.url))
    credentials = flow.credentials

    service = build("calendar", "v3", credentials=credentials)

    event = {
        "summary": "AI Demo Meeting",
        "description": "Scheduled via AI system",
        "start": {
            "dateTime": "2026-02-18T10:00:00",
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": "2026-02-18T11:00:00",
            "timeZone": "Asia/Kolkata",
        },
    }

    service.events().insert(calendarId="primary", body=event).execute()

    return {"message": "Event Created Successfully"}
