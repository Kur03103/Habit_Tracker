
from django.urls import path
from . import views

app_name = "habits"

urlpatterns = [
    path("", views.habit_list, name="habit_list"),
    path("add/", views.add_habit, name="add_habit"),
    path("edit/<int:habit_id>/", views.edit_habit, name="edit_habit"),
    path("delete/<int:habit_id>/", views.delete_habit, name="delete_habit"),
    path("mark_done/<int:habit_id>/", views.mark_done, name="mark_done"),
    path("streak/<int:habit_id>/", views.view_streak, name="view_streak"),
]
