from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from members.models import CareNote, Member, MemberStatus


class Command(BaseCommand):
    help = "Seed sample members and care notes."

    def handle(self, *args, **options):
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

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(created)} members."))

