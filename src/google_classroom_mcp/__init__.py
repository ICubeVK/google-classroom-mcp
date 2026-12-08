from .auth import getCredentials

SCOPES = [
    "https://www.googleapis.com/auth/classroom.courses",
    "https://www.googleapis.com/auth/classroom.announcements.readonly",
    "https://www.googleapis.com/auth/classroom.coursework.me",
]

def main() -> None:
    creds = getCredentials(SCOPES, True)
    print(creds)

if __name__ == "__main__":
    main()