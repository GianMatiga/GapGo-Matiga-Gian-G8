
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from accounts.decorators import role_required
from accounts.models import User
from places.models import Place
from planner.models import FreeTimeEntry

from .forms import ReviewForm
from .models import Review

student_only = role_required(User.Role.STUDENT)


def student_has_visited(user, place):
    """Business rule: a student can review a place after marking a free time there as done."""
    return FreeTimeEntry.objects.filter(
        user=user, selected_place=place, status=FreeTimeEntry.Status.DONE
    ).exists()


@student_only
def my_reviews(request):
    reviews = Review.objects.filter(
        user=request.user, place__is_active=True
    ).select_related("place__category")
    return render(request, "reviews/my_reviews.html", {"reviews": reviews})


@student_only
@require_http_methods(["GET", "POST"])
def review_create(request, place_id):
    place = get_object_or_404(Place, pk=place_id, is_active=True)
    existing = Review.objects.filter(user=request.user, place=place).first()
    if existing:
        messages.error(request, "You already reviewed this place. You can edit your review.")
        return redirect("reviews:update", pk=existing.pk)
    if not student_has_visited(request.user, place):
        messages.error(request, "You can review a place after you mark a free time there as done.")
        return redirect("places:detail", pk=place.pk)

    form = ReviewForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.place = place
            review.save()
            messages.success(request, "Thanks! Your review was posted.")
            return redirect("places:detail", pk=place.pk)
        messages.error(request, "Please fix the errors below.")
    return render(request, "reviews/review_form.html", {"form": form, "place": place, "title": f"Review {place.name}"})


@student_only
@require_http_methods(["GET", "POST"])
def review_update(request, pk):
    # Students can only ever load their own review.
    review = get_object_or_404(
        Review.objects.select_related("place"),
        pk=pk,
        user=request.user,
        place__is_active=True
    )
    form = ReviewForm(request.POST or None, instance=review)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Your review was updated.")
            return redirect("places:detail", pk=review.place_id)
        messages.error(request, "Please fix the errors below.")
    return render(
        request,
        "reviews/review_form.html",
        {"form": form, "place": review.place, "title": f"Edit your review of {review.place.name}"},
    )


@login_required
@require_http_methods(["GET", "POST"])
def review_delete(request, pk):
    """Students delete their own review. Admins can delete any review (moderation)."""
    review = get_object_or_404(Review.objects.select_related("place", "user"), pk=pk)
    is_admin = request.user.is_admin_role
    if not is_admin and review.user_id != request.user.id:
        raise Http404
    if request.method == "POST":
        place = review.place
        review.delete()
        messages.success(request, "The review was deleted.")
        if is_admin:
            return redirect("places:detail", pk=place.pk)
        return redirect("reviews:mine")
    return render(request, "reviews/review_confirm_delete.html", {"review": review})
