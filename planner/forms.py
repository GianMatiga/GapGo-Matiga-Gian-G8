
from datetime import datetime, timedelta

from django import forms
from django.utils import timezone

from .models import FreeTimeEntry


class FreeTimeEntryForm(forms.ModelForm):
    class Meta:
        model = FreeTimeEntry
        fields = ("date", "start_time", "duration_minutes", "category", "notes")
        widgets = {
            "date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"},
            ),
            "start_time": forms.TimeInput(
                format="%H:%M",
                attrs={"type": "time"},
            ),
            "duration_minutes": forms.NumberInput(
                attrs={"min": 15, "max": 480, "step": 5},
            ),
        }
        labels = {
            "notes": "Notes (optional)",
        }

    def clean(self):
        cleaned = super().clean()

        day = cleaned.get("date")
        start = cleaned.get("start_time")
        duration = cleaned.get("duration_minutes")

        if day and start and duration:
            end = timezone.make_aware(
                datetime.combine(day, start),
                timezone.get_current_timezone(),
            ) + timedelta(minutes=duration)

            if end <= timezone.now():
                self.add_error(
                    "date",
                    "That free time has already ended. Pick a time that is still ahead.",
                )

        return cleaned
