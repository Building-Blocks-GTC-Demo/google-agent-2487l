
"""One-time Google OAuth setup for workspace-mcp (WSL2-compatible)."""

import os
import pathlib

os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"  # allow http:// redirect URI for local OAuth

from google_auth_oauthlib.flow import Flow

client_config = {
    "installed": {
        "client_id": os.environ["GOOGLE_OAUTH_CLIENT_ID"],
        "client_secret": os.environ["GOOGLE_OAUTH_CLIENT_SECRET"],
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "redirect_uris": ["http://localhost:8080"],
    }
}

# All scopes workspace-mcp requires (from its auth URL)
scopes = [
    "openid",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.modify",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/gmail.labels",
    "https://www.googleapis.com/auth/gmail.settings.basic",
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/calendar.readonly",
    "https://www.googleapis.com/auth/calendar.events",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/drive.file",
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/documents.readonly",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/spreadsheets.readonly",
    "https://www.googleapis.com/auth/presentations",
    "https://www.googleapis.com/auth/presentations.readonly",
    "https://www.googleapis.com/auth/forms.body",
    "https://www.googleapis.com/auth/forms.body.readonly",
    "https://www.googleapis.com/auth/forms.responses.readonly",
    "https://www.googleapis.com/auth/tasks",
    "https://www.googleapis.com/auth/tasks.readonly",
    "https://www.googleapis.com/auth/contacts",
    "https://www.googleapis.com/auth/contacts.readonly",
    "https://www.googleapis.com/auth/chat.spaces",
    "https://www.googleapis.com/auth/chat.messages",
    "https://www.googleapis.com/auth/chat.messages.readonly",
    "https://www.googleapis.com/auth/cse",
    "https://www.googleapis.com/auth/script.projects",
    "https://www.googleapis.com/auth/script.projects.readonly",
    "https://www.googleapis.com/auth/script.processes",
    "https://www.googleapis.com/auth/script.deployments",
    "https://www.googleapis.com/auth/script.deployments.readonly",
    "https://www.googleapis.com/auth/script.metrics",
]

flow = Flow.from_client_config(client_config, scopes, redirect_uri="http://localhost:8080")
auth_url, _ = flow.authorization_url(prompt="consent", access_type="offline")

print("\n=== Google OAuth Setup for workspace-mcp ===\n")
print("1. Open this URL in your browser:\n")
print(auth_url)
print("\n2. Authorize the app. You'll get 'connection refused' -- that's OK.")
print("3. Copy the FULL URL from your browser address bar.")
print("4. Paste it below and press Enter:\n")

redirect_url = input("> ").strip()

flow.fetch_token(authorization_response=redirect_url)

email = os.environ.get("USER_GOOGLE_EMAIL")
if not email:
    email = input("Enter your Google email address: ").strip()
cred_dir = pathlib.Path.home() / ".google_workspace_mcp" / "credentials"
cred_dir.mkdir(parents=True, exist_ok=True)
token_path = cred_dir / f"{email}.json"
token_path.write_text(flow.credentials.to_json())
print(f"\nToken saved to {token_path}")
