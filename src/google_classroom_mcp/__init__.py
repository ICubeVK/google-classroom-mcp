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
    courseworks = getCourseworks(
        creds, 
        str(courses[4]["id"]),
        True)
    print(courseworks)

if __name__ == "__main__":
    main()