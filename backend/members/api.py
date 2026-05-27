from django.db.models import Q, QuerySet
from django.shortcuts import get_object_or_404
from ninja import Router

from members.models import CareNote, Member, MemberStatus
from members.schemas import (
    CareNoteCreateSchema,
    CareNoteSchema,
    ErrorSchema,
    MemberSchema,
    MemberUpdateSchema,
)


router = Router(tags=["members"])


@router.get("", response=list[MemberSchema])
def list_members(request, status: str | None = None, search: str | None = None) -> QuerySet[Member]:
    members = Member.objects.all()

    if status:
        members = members.filter(status=status)

    if search:
        members = members.filter(
            Q(name__icontains=search)
            | Q(email__icontains=search)
            | Q(assigned_to__icontains=search)
        )

    return members


@router.get("/{member_id}", response={200: MemberSchema, 404: ErrorSchema})
def get_member(request, member_id: int):
    return get_object_or_404(Member, id=member_id)


@router.patch("/{member_id}", response={200: MemberSchema, 400: ErrorSchema, 404: ErrorSchema})
def update_member(request, member_id: int, payload: MemberUpdateSchema):
    member = get_object_or_404(Member, id=member_id)

    if payload.status is not None:
        valid_statuses = {choice.value for choice in MemberStatus}
        if payload.status not in valid_statuses:
            return 400, {"error": "Invalid status"}
        member.status = payload.status

    if payload.assigned_to is not None:
        member.assigned_to = payload.assigned_to

    if "last_contacted_at" in payload.model_fields_set:
        member.last_contacted_at = payload.last_contacted_at

    member.save()
    return member


@router.get("/{member_id}/notes", response={200: list[CareNoteSchema], 404: ErrorSchema})
def list_notes(request, member_id: int):
    member = get_object_or_404(Member, id=member_id)
    return member.notes.all()


@router.post("/{member_id}/notes", response={201: CareNoteSchema, 400: ErrorSchema, 404: ErrorSchema})
def create_note(request, member_id: int, payload: CareNoteCreateSchema):
    member = get_object_or_404(Member, id=member_id)
    body = payload.body.strip()

    if not body:
        return 400, {"error": "Note body is required"}

    return 201, CareNote.objects.create(member=member, body=body)

