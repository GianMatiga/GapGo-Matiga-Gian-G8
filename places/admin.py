from django.contrib import admin

from .models import Category, Place

admin.site.register(Category)


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "walking_minutes", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("name", "address")
