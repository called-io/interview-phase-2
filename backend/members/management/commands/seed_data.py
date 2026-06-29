from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from members.models import Activity, CareNote, Member, MemberStatus


class Command(BaseCommand):
    help = "Seed sample members, care notes, and activities."

    def handle(self, *args, **options):
        Activity.objects.all().delete()
        CareNote.objects.all().delete()
        Member.objects.all().delete()

        now = timezone.now()
        members = [
            {
                "name": "Ava Martinez",
                "email": "ava@example.com",
                "phone": "555-0101",
                "status": MemberStatus.ACTIVE,
                "assigned_to": "Jason",
                "last_contacted_at": now - timedelta(days=7),
            },
            {
                "name": "Ben Johnson",
                "email": "ben@example.com",
                "phone": "555-0102",
                "status": MemberStatus.NEEDS_FOLLOW_UP,
                "assigned_to": "Mia",
                "last_contacted_at": now - timedelta(days=45),
            },
            {
                "name": "Caroline Smith",
                "email": "caroline@example.com",
                "phone": "555-0103",
                "status": MemberStatus.NEW,
                "assigned_to": "Jason",
                "last_contacted_at": None,
            },
            {
                "name": "Daniel Lee",
                "email": "daniel@example.com",
                "phone": "555-0104",
                "status": MemberStatus.ACTIVE,
                "assigned_to": "Nora",
                "last_contacted_at": now - timedelta(days=2),
            },
            {
                "name": "Elena Rivera",
                "email": "elena@example.com",
                "phone": "555-0105",
                "status": MemberStatus.INACTIVE,
                "assigned_to": "Mia",
                "last_contacted_at": now - timedelta(days=90),
            },
            {
                "name": "Marcus Brown",
                "email": "marcus@example.com",
                "phone": "555-0106",
                "status": MemberStatus.ACTIVE,
                "assigned_to": "Nora",
                "last_contacted_at": now - timedelta(days=16),
            },
            {
                "name": "Priya Patel",
                "email": "priya@example.com",
                "phone": "555-0107",
                "status": MemberStatus.NEW,
                "assigned_to": "",
                "last_contacted_at": None,
            },
            {
                "name": "Thomas Walker",
                "email": "thomas@example.com",
                "phone": "555-0108",
                "status": MemberStatus.NEEDS_FOLLOW_UP,
                "assigned_to": "Jason",
                "last_contacted_at": now - timedelta(days=31),
            },
        ]

        created = [Member.objects.create(**member) for member in members]
        CareNote.objects.create(member=created[0], body="Checked in after Sunday service.")
        CareNote.objects.create(member=created[1], body="Needs a follow-up call this week.")
        CareNote.objects.create(member=created[2], body="New visitor from the welcome card.")

        activities = [
            {
                "title": "Sunday Worship Service",
                "description": "Weekly gathering for worship and teaching.",
                "location": "Main Sanctuary",
                "starts_at": now + timedelta(days=2, hours=10),
            },
            {
                "title": "Midweek Bible Study",
                "description": "Small-group study working through the Gospel of John.",
                "location": "Fellowship Hall",
                "starts_at": now + timedelta(days=3, hours=19),
            },
            {
                "title": "Youth Group",
                "description": "Games, worship, and a short message for students.",
                "location": "Youth Room",
                "starts_at": now + timedelta(days=4, hours=18, minutes=30),
            },
            {
                "title": "Prayer Meeting",
                "description": "Open time of prayer for the congregation and community.",
                "location": "Chapel",
                "starts_at": now + timedelta(days=5, hours=7),
            },
            {
                "title": "Worship Team Practice",
                "description": "Rehearsal for Sunday's worship set.",
                "location": "Main Sanctuary",
                "starts_at": now + timedelta(days=6, hours=17),
            },
            {
                "title": "Community Outreach",
                "description": "Serving meals at the downtown shelter.",
                "location": "Grace Street Shelter",
                "starts_at": now + timedelta(days=6, hours=12),
            },
        ]
        for activity in activities:
            Activity.objects.create(**activity)

        self.stdout.write(
            self.style.SUCCESS(f"Seeded {len(created)} members and {len(activities)} activities.")
        )

