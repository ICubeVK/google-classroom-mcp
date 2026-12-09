from typing import TypedDict


class _GradebookSettings(TypedDict):
    """Gradebook settings for a course"""
    calculationType: str
    displaySetting: str

class Course(TypedDict):
    """Google Classroom Course information"""
    id: str
    name: str
    section: str
    ownerId: str
    creationTime: str
    updateTime: str
    courseState: str
    alternateLink: str
    teacherGroupEmail: str
    courseGroupEmail: str
    guardiansEnabled: bool
    calendarId: str
    gradebookSettings: _GradebookSettings
