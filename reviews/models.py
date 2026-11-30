from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from places.models import Place


class Review(models.Model):
    """A student's rating and comment for one place. One review per student per place."""

    RATING_CHOICES = [
        (5, "5 - Excellent"),
        (4, "4 - Good"),
        (3, "3 - Okay"),
        (2, "2 - Poor"),
        (1, "1 - Bad"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviews")
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField(
        choices=RATING_CHOICES,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    comment = models.TextField(max_length=500, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "place"], name="one_review_per_user_place"),
        ]

    def __str__(self):
        return f"{self.user} rated {self.place} {self.rating}/5"
