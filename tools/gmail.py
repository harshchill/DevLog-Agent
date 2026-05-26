import os 
from datetime import datetime , timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials  import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery  import build

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]



def get_email_service ():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json",SCOPES)
    if not creds or not creds.valid:
        if creds  and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json",SCOPES)
            creds = flow.run_local_server(port=0)


            with open("token.json", "w") as token:
                token.write(creds.to_json())

    return build("gmail","v1",credentials=creds)

def read_recent_gmails():
    service = get_email_service()

    yesterday = datetime.now() - timedelta(days=1)
    timestamp = int(yesterday.timestamp())

    query = f"after:{timestamp} in:inbox"

    result = service.users().messages().list(
        userId="me",
        q= query,
        maxResults=20
    ).execute()

    messages = result.get("messages", [])

    if not messages :
        return "no email in the past 24 hours"
    
    emails_text=[]

    for msg in messages:

        email = service.users().messages().get(
            userId = "me",
            id = msg["id"],
            format = "metadata",
            metadataHeaders = ["subject","from","date"]

        ).execute()

        headers = {
            h["name"].lower():h["value"]
            for h in email["payload"]["headers"]
        }

        subject = headers.get("subject","no subject")
        sender = headers.get("from","unknow sender")
        date = headers.get("date","unknown date")

        emails_text.append(f"From : {sender}\nDate : {date}\nsubject : {subject}")

    return "\n\n---\n\n".join(emails_text)

if __name__ == "__main__":
    result = read_recent_gmails()
    print(result)
