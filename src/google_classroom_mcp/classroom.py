import json
import os
from pathlib import Path

from google.oauth2.credentials import Credentials as oauth2Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from .schemas.course import Course
from .schemas.coursework import Coursework

CACHE_PATH: Path = Path(__file__).parent / ".cache"


def getCourseByID(creds: oauth2Credentials, course_id: str) -> Course | None:
    try:
        service = build("classroom", "v1", credentials=creds)
        course: Course = service.courses().get(id=course_id).execute()
        return course
    except HttpError as error:
        print(f"An error occurred: {error}")
        print(f"Course not found: {course_id}")
        return None
    

def getCourses(
    creds: oauth2Credentials, useCache: bool = True
) -> list[Course] | None:
    """
    Returns cached cources if not forced and cache exists, else fetches and caches 
    the cources the user has access to. 
    """ 
    COURSES_CACHE_PATH: Path = CACHE_PATH/"courses.json"
    os.makedirs(CACHE_PATH, exist_ok=True)

    courses: list[Course] = []
    if useCache:
        try:
            with open(COURSES_CACHE_PATH, "r") as f:
                courses: list[Course] = json.load(f)
        except FileNotFoundError:
            return getCourses(creds, False)
    else:
        try:
            service = build("classroom", "v1", credentials=creds)
            page_token = None

            while True:
                response = (
                    service.courses().list(pageToken=page_token, pageSize=100).execute()
                )
                courses.extend(response.get("courses", []))
                page_token = response.get("nextPageToken", None)
                if not page_token:
                    break

        except HttpError as error:
            print(f"An error occurred: {error}")
            return None

    with open(COURSES_CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(courses, f, indent=2, ensure_ascii=False)
    
    return courses


def getCourseworks(
    creds: oauth2Credentials, course_id: str, useCache: bool = False
) -> list[Coursework] | None:
    """
    Gets info about all the coursework the user has access to in a course.
    """
    COURSEWORK_CACHE_PATH: Path = CACHE_PATH / f"coursework/{course_id}.json"
    os.makedirs(name=COURSEWORK_CACHE_PATH.parent, exist_ok=True)

    if useCache:
        try:
            with open(COURSEWORK_CACHE_PATH, "r") as f:
                courseworks: list[Coursework] =  json.load(f)
                return courseworks
        except FileNotFoundError:
            return getCourseworks(creds, course_id)

    try:
        service = build("classroom", "v1", credentials=creds)
        courseworks: list[Coursework] = (
            service.courses()
            .courseWork()
            .list(courseId=course_id)
            .execute()
        )["courseWork"]
    except HttpError as error:
        print(f"An error occurred: {error}")
        return None

    with open(COURSEWORK_CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(courseworks, f, indent=2, ensure_ascii=False)
    
    return courseworks