from django.contrib import admin

from .models import Attempt, Profile

admin.site.register(Profile)


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ["user", "kind", "level", "total", "passed", "finished_at"]
    list_filter = ["kind", "level", "passed"]
