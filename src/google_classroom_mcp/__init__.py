from .auth import login
from .classroom import getCourseByID, getCourses

SCOPES = [
    "https://www.googleapis.com/auth/classroom.courses",
    "https://www.googleapis.com/auth/classroom.announcements.readonly",
    "https://www.googleapis.com/auth/classroom.coursework.me",
]

def main() -> None:
    creds = login(SCOPES)
    courses: list[dict[str, str | bool | dict[str, str]]] = getCourses(creds)
    print(type(courses[0]))
    for k, v in courses[0].items():
        print(k, ":", v)
    print(courses[0]["id"])
    print(getCourseByID(creds, courses[0]["id"]))  # ty: ignore[invalid-argument-type]

if __name__ == "__main__":
    main()