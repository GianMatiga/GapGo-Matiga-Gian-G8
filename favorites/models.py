from django.conf import settings
from django.db import models

from places.models import Place


class Favorite(models.Model):
    """A place a student saved to find again quickly."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="favorites")
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name="favorited_by")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "place"], name="unique_favorite_per_user_place"),
        ]

    def __str__(self):
        return f"{self.user} saved {self.place}"
