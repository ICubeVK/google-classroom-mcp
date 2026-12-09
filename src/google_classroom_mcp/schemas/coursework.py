from typing import TypedDict


class _DriveFileInfo(TypedDict):
    """Drive file information from Google Drive API"""
    id: str
    title: str
    alternateLink: str
    thumbnailUrl: str

class _DriveFile(TypedDict):
    """DriveFile wrapper from materials"""
    driveFile: _DriveFileInfo
    shareMode: str

class _Material(TypedDict):
    """Course material"""
    driveFile: _DriveFile

class _DateInfo(TypedDict):
    """Date information with year, month, day"""
    year: int
    month: int
    day: int

class _TimeInfo(TypedDict):
    """Time information with hours and minutes"""
    hours: int
    minutes: int

class Coursework(TypedDict):
    """Google Classroom course information"""
    courseId: str
    id: str
    title: str
    description: str
    materials: list[_Material]
    state: str
    alternateLink: str
    creationTime: str
    updateTime: str
    dueDate: _DateInfo
    dueTime: _TimeInfo
    workType: str
    submissionModificationMode: str
    creatorUserId: str
    topicId: str
