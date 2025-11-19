
from django.contrib import admin
from .models import Habit, HabitEntry

@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ("name", "streak", "last_marked_date")
    search_fields = ("name",)

@admin.register(HabitEntry)
class HabitEntryAdmin(admin.ModelAdmin):
    list_display = ("habit", "date", "created_at")
    list_filter = ("habit",)
