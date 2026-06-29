from datetime import datetime

from ninja import Schema


class MemberSchema(Schema):
    id: int
    name: str
    email: str
    phone: str
    status: str
    assigned_to: str
    last_contacted_at: datetime | None
    created_at: datetime


class MemberUpdateSchema(Schema):
    status: str | None = None
    assigned_to: str | None = None
    last_contacted_at: datetime | None = None


class CareNoteSchema(Schema):
    id: int
    member_id: int
    body: str
    created_at: datetime


class CareNoteCreateSchema(Schema):
    body: str


class ActivitySchema(Schema):
    id: int
    title: str
    description: str
    location: str
    starts_at: datetime


class ErrorSchema(Schema):
    error: str

