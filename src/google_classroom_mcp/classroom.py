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
    creds: oauth2Credentials, useCache: bool = True, filterState: str = "ACTIVE"
) -> list[Course]:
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
                courses: list[Course] = [
                    c for c in json.load(f) if c["courseState"] == filterState
                ]
            if not courses:
                _ = getCourses(creds, False, "")
                return getCourses(creds)
        except FileNotFoundError:
            return getCourses(creds, False)
    else:
        service = build("classroom", "v1", credentials=creds)
        page_token = None

        while True:
            response = (
                service.courses().list(pageToken=page_token, pageSize=100, courseStates=filterState).execute()
            )
            courses.extend(response.get("courses", []))
            page_token = response.get("nextPageToken", None)
            if not page_token:
                break

        with open(COURSES_CACHE_PATH, "w", encoding="utf-8") as f:
            json.dump(courses, f, indent=2, ensure_ascii=False)
    
    return courses


def getCourseByName(creds: oauth2Credentials, course_name: str, useCache: bool = True) -> Course:
    """Gets the first matching course by name"""
    courses = getCourses(creds, useCache)
    for course in courses:
        if course["name"].lower().find(course_name.lower()) >= 0:
            return course
    raise ValueError(f"Course not found \"{course_name}\"")

def getCourseworks(
    creds: oauth2Credentials, course_id: str, useCache: bool = False
) -> list[Coursework]:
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

    service = build("classroom", "v1", credentials=creds)
    courseworks: list[Coursework] = (
        service.courses()
        .courseWork()
        .list(courseId=course_id)
        .execute()
    )["courseWork"]

    with open(COURSEWORK_CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(courseworks, f, indent=2, ensure_ascii=False)
    
    return courseworks