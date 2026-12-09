from .auth import login
from .classroom import getCourseByName, getCourses, getCourseworks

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
    courseworks = getCourseworks(
        creds, 
        courses[4]["id"],
        True)
    if not courseworks:
        print("No coursework found.")
        return
    print(getCourseByName(creds, "huh")["name"])

if __name__ == "__main__":
    main()