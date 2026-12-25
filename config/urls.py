from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("compte/", include("django.contrib.auth.urls")),
    path("", include("training.urls")),
]
