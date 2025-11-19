# habits/models.py
from django.db import models
from datetime import date, timedelta
from typing import Optional

class Habit(models.Model):
    name = models.CharField(max_length=100)
    streak = models.IntegerField(default=0)
    last_marked_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name

    def mark_done(self, mark_date: Optional[date] = None):
        """
        Mark the habit done for mark_date (defaults to today).
        Creates a HabitEntry for mark_date (if not exists).
        Returns (changed: bool, message: str).
        """
        if mark_date is None:
            mark_date = date.today()

        # If already marked that date -> no change (but ensure entry exists)
        if self.last_marked_date == mark_date:
            HabitEntry.objects.get_or_create(habit=self, date=mark_date)
            return False, "Already marked done for that date."

        # If last marked yesterday -> continue streak
        if self.last_marked_date == (mark_date - timedelta(days=1)):
            self.streak += 1
            self.last_marked_date = mark_date
            self.save()
            HabitEntry.objects.get_or_create(habit=self, date=mark_date)
            return True, "Streak continued."

        # Otherwise start/reset streak to 1
        self.streak = 1
        self.last_marked_date = mark_date
        self.save()
        HabitEntry.objects.get_or_create(habit=self, date=mark_date)
        return True, "Streak started/reset to 1."


class HabitEntry(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name="entries")
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("habit", "date")
        ordering = ("-date",)

    def __str__(self):
        return f"{self.habit.name} - {self.date}"
