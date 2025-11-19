# habits/forms.py
from django import forms
from .models import Habit

class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Read 20 pages", "class": "input-text"}),
        }
        labels = {"name": "Habit"}

class HabitEditForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "input-text"}),
        }
        labels = {"name": "Edit habit name"}
