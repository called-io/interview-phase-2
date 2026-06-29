from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI

from members.activities import router as activities_router
from members.api import router as members_router


api = NinjaAPI(title="Ministry Care Tracker API", version="1.0.0")
api.add_router("/members", members_router)
api.add_router("/activities", activities_router)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]

