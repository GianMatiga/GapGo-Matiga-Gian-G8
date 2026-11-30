from django.conf import settings
from django.core.validators import MinLengthValidator
from django.db import models

from places.models import Place


class PlaceReport(models.Model):
    """A student's report that something about a place is wrong. Admins resolve or dismiss it."""

    class IssueType(models.TextChoices):
        ADDRESS = "address", "Wrong address or location"
        HOURS = "hours", "Wrong opening hours"
        WALKING = "walking", "Wrong walking time"
        CLOSED = "closed", "Place is closed or gone"
        OTHER = "other", "Something else"

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        RESOLVED = "resolved", "Resolved"
        DISMISSED = "dismissed", "Dismissed"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="place_reports")
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name="reports")
    issue_type = models.CharField(max_length=10, choices=IssueType.choices)
    description = models.TextField(
        max_length=500,
        validators=[MinLengthValidator(10, "Please describe the problem in at least 10 characters.")],
    )
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.OPEN)
    admin_note = models.TextField(max_length=500, blank=True)
    handled_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="reports_handled", editable=False,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.place} - {self.get_issue_type_display()} ({self.status})"

    @property
    def is_open(self):
        return self.status == self.Status.OPEN
