from google.oauth2.credentials import Credentials as oauth2Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def getCourseByID(creds: oauth2Credentials, course_id: str) -> dict[str, str | bool | dict[str, str]] | None:
    try:
        service = build("classroom", "v1", credentials=creds)
        course = service.courses().get(id=course_id).execute()
        return course
    except HttpError as error:
        print(f"An error occurred: {error}")
        print(f"Course not found: {course_id}")
        return None
    

def getCourses(creds: oauth2Credentials) -> list[dict[str, str | bool | dict[str, str]]] | None:
    """
    Returns the list of courses the user has access to.
    """
    try:
        service = build("classroom", "v1", credentials=creds)
        courses = []
        page_token = None

        while True:
            response = (
                service.courses().list(pageToken=page_token, pageSize=100).execute()
            )
            courses.extend(response.get("courses", []))
            page_token = response.get("nextPageToken", None)
            if not page_token:
                break
        return courses
    except HttpError as error:
        print(f"An error occurred: {error}")
        return None


def getCourseworks(creds: oauth2Credentials, course_id: str):
    """
    Gets info about all the coursework the user has access to in a course.
    """

    try:
        service = build("classroom", "v1", credentials=creds)
        coursework = (
            service.courses()
            .courseWork()
            .list(courseId=course_id)
            .execute()
        )
        return coursework

    except HttpError as error:
        print(f"An error occurred: {error}")
        return None