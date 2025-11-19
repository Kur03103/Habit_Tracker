
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from datetime import date, timedelta
from .models import Habit, HabitEntry
from .forms import HabitForm, HabitEditForm

def habit_list(request):
    habits = Habit.objects.all().order_by("-streak", "name")
    form = HabitForm()
    edit_form = HabitEditForm()
    return render(request, "habits/habit_list.html", {"habits": habits, "form": form, "edit_form": edit_form})

def add_habit(request):
    if request.method == "POST":
        form = HabitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Habit added.")
        else:
            messages.error(request, "Could not add habit.")
    return redirect("habits:habit_list")

def edit_habit(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id)
    if request.method == "POST":
        form = HabitEditForm(request.POST, instance=habit)
        if form.is_valid():
            form.save()
            messages.success(request, "Habit updated.")
        else:
            messages.error(request, "Could not update habit.")
    return redirect("habits:habit_list")

def delete_habit(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id)
    if request.method == "POST":
        habit.delete()
        messages.success(request, "Habit deleted.")
    return redirect("habits:habit_list")

def mark_done(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id)
    if request.method == "POST":
        changed, msg = habit.mark_done()
        if changed:
            messages.success(request, f"Marked '{habit.name}' as done. {msg}")
        else:
            messages.info(request, f"'{habit.name}': {msg}")
    return redirect("habits:habit_list")

def view_streak(request, habit_id):
    habit = get_object_or_404(Habit, id=habit_id)

    # Build heatmap for the last 30 days
    days = []
    today = date.today()
    start = today - timedelta(days=29)  # last 30 days inclusive
    entries = set(HabitEntry.objects.filter(habit=habit, date__gte=start, date__lte=today).values_list("date", flat=True))
    for i in range(30):
        d = start + timedelta(days=i)
        days.append({"date": d, "marked": d in entries})

    total_marked = len(entries)

    # longest consecutive in the last 30 days
    longest = 0
    current = 0
    for i in range(30):
        if days[i]["marked"]:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0

    context = {
        "habit": habit,
        "today": today,
        "heatmap": days,
        "total_marked": total_marked,
        "longest_recent": longest,
    }
    return render(request, "habits/view_streak.html", context)
