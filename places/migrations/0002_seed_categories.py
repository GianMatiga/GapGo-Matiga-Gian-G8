from django.db import migrations

CATEGORIES = [
    ("Study", "Quiet places to read, review, or work on assignments."),
    ("Eat", "Places to get a meal or a snack."),
    ("Relax", "Places to rest and clear your head."),
    ("Socialize", "Places to hang out with friends."),
]


def add_categories(apps, schema_editor):
    Category = apps.get_model("places", "Category")
    for name, description in CATEGORIES:
        Category.objects.get_or_create(name=name, defaults={"description": description})


def remove_categories(apps, schema_editor):
    apps.get_model("places", "Category").objects.filter(name__in=[c[0] for c in CATEGORIES]).delete()


class Migration(migrations.Migration):
    dependencies = [("places", "0001_initial")]
    operations = [migrations.RunPython(add_categories, remove_categories)]
