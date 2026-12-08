from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials as oauth2Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

CLIENT_SECRETS_FILE = Path(__file__).parent / ".secrets/client_secret.json"
TOKEN_FILE = Path(__file__).parent / ".secrets/token.json"

def getCredentials(SCOPES: list[str]) -> oauth2Credentials:
    """Create new OAuth2 credentials by browser for Google login and caches them."""
    # Create OAuth2 flow using client secrets and API scope, then start local server and open browser
    creds: oauth2Credentials = (
        InstalledAppFlow
        .from_client_secrets_file(CLIENT_SECRETS_FILE, SCOPES)
        .run_local_server(port=0)
    )
    # Persist credentials for future runs
    _ = TOKEN_FILE.write_text(creds.to_json(), "utf-8")
    print(f"Saved token to {TOKEN_FILE}")
    return creds


def login(SCOPES: list[str], force: bool = False) -> oauth2Credentials:
    """Get valid credentials from file, log in if necessary."""
    if not CLIENT_SECRETS_FILE.exists():
        raise FileNotFoundError("Client secrets file not found. Please get it from Google.")

    # Force new login or no cached token?
    if force or not TOKEN_FILE.exists():
        return login(SCOPES)

    creds: oauth2Credentials = oauth2Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    # Token expired but we have refresh token
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_FILE.write_text(creds.to_json(), encoding="utf-8")

    # Token invalid and no refresh token
    if not creds.valid:
        return login(SCOPES)

    return creds