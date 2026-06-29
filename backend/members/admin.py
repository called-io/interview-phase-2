from django.contrib import admin

from members.models import Activity, CareNote, Member


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "assigned_to", "last_contacted_at")
    search_fields = ("name", "email", "assigned_to")
    list_filter = ("status",)


@admin.register(CareNote)
class CareNoteAdmin(admin.ModelAdmin):
    list_display = ("member", "created_at")
    search_fields = ("member__name", "body")


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("title", "starts_at", "location")
    search_fields = ("title", "location")
    list_filter = ("starts_at",)

