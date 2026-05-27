from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI

from members.api import router as members_router


api = NinjaAPI(title="Ministry Care Tracker API", version="1.0.0")
api.add_router("/members", members_router)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]

