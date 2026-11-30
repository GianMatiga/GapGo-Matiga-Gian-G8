from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from accounts.models import User

from favorites.models import Favorite

from .forms import PlaceForm
from .models import Category, Place


def _favorite_ids(user):
    """IDs of places this student saved (empty for admins)."""
    if user.is_admin_role:
        return set()
    return set(Favorite.objects.filter(user=user).values_list("place_id", flat=True))


def _visible_places(user):
    """Students only see active places. Admins see everything."""
    places = Place.objects.select_related("category")
    if not user.is_admin_role:
        places = places.filter(is_active=True)
    return places


@login_required
def place_list(request):
    places = _visible_places(request.user)
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    if q:
        places = places.filter(Q(name__icontains=q) | Q(address__icontains=q))
    if category.isdigit():
        places = places.filter(category_id=int(category))
    context = {
        "places": places,
        "categories": Category.objects.all(),
        "q": q,
        "selected_category": category,
        "favorite_ids": _favorite_ids(request.user),
    }
    return render(request, "places/place_list.html", context)


@login_required
def place_detail(request, pk):
    place = get_object_or_404(_visible_places(request.user), pk=pk)
    return render(request, "places/place_detail.html", {"place": place, "favorite_ids": _favorite_ids(request.user)})


@role_required(User.Role.ADMIN)
def place_create(request):
    form = PlaceForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            place = form.save(commit=False)
            place.created_by = request.user
            place.save()
            messages.success(request, f"{place.name} was added.")
            return redirect("places:detail", pk=place.pk)
        messages.error(request, "Please fix the errors below.")
    return render(request, "places/place_form.html", {"form": form, "title": "Add a place"})


@role_required(User.Role.ADMIN)
def place_update(request, pk):
    place = get_object_or_404(Place, pk=pk)
    form = PlaceForm(request.POST or None, instance=place)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, f"{place.name} was updated.")
            return redirect("places:detail", pk=place.pk)
        messages.error(request, "Please fix the errors below.")
    return render(request, "places/place_form.html", {"form": form, "title": f"Edit {place.name}"})


@role_required(User.Role.ADMIN)
def place_delete(request, pk):
    place = get_object_or_404(Place, pk=pk)
    if request.method == "POST":
        name = place.name
        place.delete()
        messages.success(request, f"{name} was deleted.")
        return redirect("places:list")
    return render(request, "places/place_confirm_delete.html", {"place": place})
