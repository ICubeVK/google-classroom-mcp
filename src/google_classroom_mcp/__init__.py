from .auth import login
from .classroom import getCourseByID, getCourses, getCourseworks

SCOPES = [
    "https://www.googleapis.com/auth/classroom.courses",
    "https://www.googleapis.com/auth/classroom.announcements.readonly",
    "https://www.googleapis.com/auth/classroom.coursework.me",
]

def main() -> None:
    creds = login(SCOPES)
    courses = getCourses(creds) 
    if not courses:
        print("No courses found.")
        return 
    print(type(courses[0]))
    for k, v in courses[0].items():
        print(k, ":", v, f"({type(v)})")
    print(courses[4]["id"])
    courseworks = getCourseworks(creds, courses[4]["id"]) # ty: ignore[invalid-argument-type]
    for k, v in courseworks[0].items():
        print(k, ":", v, f"({type(v)})")

if __name__ == "__main__":
    main()