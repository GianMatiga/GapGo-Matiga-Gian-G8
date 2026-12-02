
from datetime import datetime, time, timedelta

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from places.models import Category, Place


class FreeTimeEntry(models.Model):
    """One free-time gap in a student's day, with the activity they want to do."""

    class Status(models.TextChoices):
        PLANNED = "planned", "Planned"
        DONE = "done", "Done"
        CANCELLED = "cancelled", "Cancelled"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="free_time_entries",
    )
    date = models.DateField()
    start_time = models.TimeField()
    duration_minutes = models.PositiveSmallIntegerField(
        "Free time (minutes)",
        validators=[
            MinValueValidator(15, "Free time must be at least 15 minutes."),
            MaxValueValidator(480, "Free time cannot be more than 8 hours (480 minutes)."),
        ],
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="entries",
        verbose_name="Activity",
    )
    notes = models.CharField(max_length=200, blank=True)
    selected_place = models.ForeignKey(
        Place,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="entries",
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PLANNED,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["date", "start_time"]
        verbose_name_plural = "free time entries"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    duration_minutes__gte=15,
                    duration_minutes__lte=480,
                ),
                name="valid_free_time_duration",
            ),
            models.CheckConstraint(
                condition=models.Q(
                    status__in=["planned", "done", "cancelled"],
                ),
                name="valid_free_time_status",
            ),
        ]

    def __str__(self):
        return f"{self.user} - {self.date} {self.start_time:%H:%M} ({self.duration_minutes} min)"

    # Time helpers (minutes since midnight)
    @property
    def start_minutes(self):
        return self.start_time.hour * 60 + self.start_time.minute

    @property
    def end_minutes(self):
        return self.start_minutes + self.duration_minutes

    @property
    def end_time(self):
        end = min(self.end_minutes, 24 * 60 - 1)
        return time(end // 60, end % 60)

    @property
    def is_planned(self):
        return self.status == self.Status.PLANNED

    # Business rules
    def clean(self):
        errors = {}

        if self.start_time and self.duration_minutes:
            if self.end_minutes > 24 * 60 - 1:
                errors["duration_minutes"] = "Your free time must end before midnight."

            elif self.date and self.user_id:
                others = (
                    FreeTimeEntry.objects.filter(
                        user_id=self.user_id,
                        date=self.date,
                    )
                    .exclude(status=self.Status.CANCELLED)
                    .exclude(pk=self.pk)
                )

                for other in others:
                    if (
                        self.start_minutes < other.end_minutes
                        and other.start_minutes < self.end_minutes
                    ):
                        errors["start_time"] = (
                            f"This overlaps another free time you added "
                            f"({other.start_time:%I:%M %p} to "
                            f"{other.end_time:%I:%M %p})."
                        )
                        break

        if errors:
            raise ValidationError(errors)

    def recommended_places(self):
        """Active places for this activity that fit the free time.

        A place fits when the student can walk there, stay at least its minimum stay,
        and walk back, and the place is open when they arrive.
        """
        results = []

        places = Place.objects.filter(
            is_active=True,
            category=self.category,
        ).select_related("category")

        for place in places:
            stay = self.duration_minutes - 2 * place.walking_minutes

            if stay < place.min_stay_minutes:
                continue

            if place.opening_minutes is not None:
                arrive = self.start_minutes + place.walking_minutes

                if arrive < place.opening_minutes:
                    continue

                if arrive + place.min_stay_minutes > place.closing_minutes:
                    continue

                stay = min(stay, place.closing_minutes - arrive)

            results.append({
                "place": place,
                "stay": stay,
            })

        results.sort(
            key=lambda result: (
                result["place"].walking_minutes,
                result["place"].name,
            )
        )

        return results
