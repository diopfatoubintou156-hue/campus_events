from django.contrib import admin
from .models import Category, Event, Registration

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "organizer", "date", "location", "validated")
    list_filter = ("validated", "category", "date")
    search_fields = ("title", "description", "organizer__username")

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("event", "user", "created_at")
    search_fields = ("event__title", "user__username", "user__email")
