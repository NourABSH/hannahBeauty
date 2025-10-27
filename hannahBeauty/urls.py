from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("scheduling/", include("scheduling.urls")),
    path("admin/", admin.site.urls),
]
