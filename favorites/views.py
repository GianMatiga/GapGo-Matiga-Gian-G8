from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from accounts.decorators import role_required
from accounts.models import User
from places.models import Place

from .models import Favorite

student_only = role_required(User.Role.STUDENT)


@student_only
def favorite_list(request):
    favorites = (
        Favorite.objects.filter(user=request.user, place__is_active=True)
        .select_related("place__category")
    )
    return render(request, "favorites/favorite_list.html", {"favorites": favorites})


@student_only
@require_POST
def toggle_favorite(request, place_id):
    """Save the place if it is not saved yet, otherwise remove it."""
    place = get_object_or_404(Place, pk=place_id, is_active=True)
    favorite, created = Favorite.objects.get_or_create(user=request.user, place=place)
    if created:
        messages.success(request, f"{place.name} was saved to your favorites.")
    else:
        favorite.delete()
        messages.success(request, f"{place.name} was removed from your favorites.")

    next_url = request.POST.get("next", "")
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        next_url = reverse("favorites:list")
    return redirect(next_url)
