from django.core.management.base import BaseCommand

from places.models import Category, Place

# Placeholder data for testing only. Replace with real places through the admin pages.
SAMPLES = [
    ("Sample Study Hall", "Study", 5, 30, "08:00", "20:00", "free"),
    ("Sample Library Corner", "Study", 8, 45, "09:00", "18:00", "free"),
    ("Sample Quiet Cafe", "Study", 12, 30, "10:00", "22:00", "budget"),
    ("Sample Canteen", "Eat", 3, 15, "07:00", "19:00", "budget"),
    ("Sample Noodle House", "Eat", 10, 25, "10:00", "21:00", "moderate"),
    ("Sample Park", "Relax", 7, 20, None, None, "free"),
    ("Sample Garden Bench", "Relax", 4, 15, None, None, "free"),
    ("Sample Game Lounge", "Socialize", 9, 30, "11:00", "22:00", "moderate"),
]


class Command(BaseCommand):
    help = "Adds a few sample places so recommendations can be tested."

    def handle(self, *args, **options):
        created = 0
        for name, cat, walk, stay, opens, closes, price in SAMPLES:
            category = Category.objects.get(name=cat)
            _, was_created = Place.objects.get_or_create(
                name=name,
                defaults={
                    "category": category,
                    "address": "Near campus (sample data)",
                    "walking_minutes": walk,
                    "min_stay_minutes": stay,
                    "opening_time": opens,
                    "closing_time": closes,
                    "price_range": price,
                },
            )
            created += was_created
        self.stdout.write(self.style.SUCCESS(f"Added {created} sample place(s)."))
