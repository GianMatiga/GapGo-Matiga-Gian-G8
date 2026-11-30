from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Category(models.Model):
    """An activity type: Study, Eat, Relax, Socialize."""

    name = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Place(models.Model):
    class PriceRange(models.TextChoices):
        FREE = "free", "Free"
        BUDGET = "budget", "Budget-friendly"
        MODERATE = "moderate", "Moderate"

    name = models.CharField(max_length=120)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="places")
    description = models.TextField(blank=True)
    address = models.CharField(max_length=255)
    walking_minutes = models.PositiveSmallIntegerField(
        "Walking time from campus (minutes)",
        validators=[MaxValueValidator(60, "Walking time cannot be more than 60 minutes.")],
    )
    min_stay_minutes = models.PositiveSmallIntegerField(
        "Suggested minimum stay (minutes)",
        default=20,
        validators=[
            MinValueValidator(10, "Minimum stay must be at least 10 minutes."),
            MaxValueValidator(240, "Minimum stay cannot be more than 240 minutes."),
        ],
    )
    opening_time = models.TimeField(null=True, blank=True)
    closing_time = models.TimeField(null=True, blank=True)
    price_range = models.CharField(max_length=10, choices=PriceRange.choices, default=PriceRange.BUDGET)
    latitude = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True,
        validators=[MinValueValidator(-90), MaxValueValidator(90)],
    )
    longitude = models.DecimalField(
        max_digits=9, decimal_places=6, null=True, blank=True,
        validators=[MinValueValidator(-180), MaxValueValidator(180)],
    )
    is_active = models.BooleanField("Show to students", default=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="places_added", editable=False,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def clean(self):
        errors = {}
        if bool(self.opening_time) != bool(self.closing_time):
            errors["closing_time"] = "Enter both opening and closing time, or leave both empty."
        elif self.opening_time and self.closing_time and self.closing_time <= self.opening_time:
            errors["closing_time"] = "Closing time must be later than opening time."
        if (self.latitude is None) != (self.longitude is None):
            errors["longitude"] = "Enter both latitude and longitude, or leave both empty."
        if errors:
            raise ValidationError(errors)

    @property
    def opening_minutes(self):
        return self.opening_time.hour * 60 + self.opening_time.minute if self.opening_time else None

    @property
    def closing_minutes(self):
        return self.closing_time.hour * 60 + self.closing_time.minute if self.closing_time else None

    @property
    def maps_url(self):
        if self.latitude is not None and self.longitude is not None:
            return f"https://www.google.com/maps/search/?api=1&query={self.latitude},{self.longitude}"
        return ""
