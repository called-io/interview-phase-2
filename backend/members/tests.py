from datetime import timedelta

import pytest
from django.test import Client
from django.utils import timezone

from members.models import Activity, CareNote, Member, MemberStatus


@pytest.fixture
def members():
    now = timezone.now()
    return [
        Member.objects.create(
            name="Ava Martinez",
            email="ava@example.com",
            status=MemberStatus.ACTIVE,
            assigned_to="Jason",
            last_contacted_at=now - timedelta(days=3),
        ),
        Member.objects.create(
            name="Ben Johnson",
            email="ben@example.com",
            status=MemberStatus.NEEDS_FOLLOW_UP,
            assigned_to="Mia",
            last_contacted_at=now - timedelta(days=40),
        ),
    ]


@pytest.mark.django_db
def test_list_members(members):
    response = Client().get("/api/members")

    assert response.status_code == 200
    assert len(response.json()) == 2


@pytest.mark.django_db
def test_filter_members_by_status(members):
    response = Client().get("/api/members", {"status": "needs_follow_up"})

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Ben Johnson"


@pytest.mark.django_db
def test_search_members(members):
    response = Client().get("/api/members", {"search": "ava"})

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["email"] == "ava@example.com"


@pytest.mark.django_db
def test_update_member_status(members):
    response = Client().patch(
        f"/api/members/{members[0].id}",
        data={"status": "inactive"},
        content_type="application/json",
    )

    assert response.status_code == 200
    members[0].refresh_from_db()
    assert members[0].status == MemberStatus.INACTIVE


@pytest.mark.django_db
def test_create_note(members):
    response = Client().post(
        f"/api/members/{members[0].id}/notes",
        data={"body": "Called and left a voicemail."},
        content_type="application/json",
    )

    assert response.status_code == 201
    assert CareNote.objects.filter(member=members[0]).count() == 1


@pytest.mark.django_db
def test_list_activities():
    now = timezone.now()
    # Created out of order to prove the endpoint returns them sorted by start time.
    Activity.objects.create(title="Prayer Meeting", starts_at=now + timedelta(days=2))
    Activity.objects.create(title="Sunday Service", starts_at=now + timedelta(days=1))

    response = Client().get("/api/activities")

    assert response.status_code == 200
    data = response.json()
    assert [activity["title"] for activity in data] == ["Sunday Service", "Prayer Meeting"]

