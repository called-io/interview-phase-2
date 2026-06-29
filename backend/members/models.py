from django.db import models


class MemberStatus(models.TextChoices):
    NEW = "new", "New"
    ACTIVE = "active", "Active"
    NEEDS_FOLLOW_UP = "needs_follow_up", "Needs Follow Up"
    INACTIVE = "inactive", "Inactive"


class Member(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    status = models.CharField(
        max_length=30,
        choices=MemberStatus.choices,
        default=MemberStatus.NEW,
    )
    assigned_to = models.CharField(max_length=120, blank=True)
    last_contacted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class CareNote(models.Model):
    member = models.ForeignKey(Member, related_name="notes", on_delete=models.CASCADE)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Note for {self.member.name}"


class Activity(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    location = models.CharField(max_length=120, blank=True)
    starts_at = models.DateTimeField()

    class Meta:
        ordering = ["starts_at"]

    def __str__(self) -> str:
        return self.title

