from django.contrib import admin

from .models import FreeTimeEntry


@admin.register(FreeTimeEntry)
class FreeTimeEntryAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "start_time", "duration_minutes", "category", "status")
    list_filter = ("status", "category")
