
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST, require_http_methods

from accounts.decorators import role_required
from accounts.models import User

from .forms import FreeTimeEntryForm
from .models import FreeTimeEntry

student_only = role_required(User.Role.STUDENT)
admin_only = role_required(User.Role.ADMIN)


def _own_entry(request, pk):
    return get_object_or_404(
        FreeTimeEntry.objects.select_related("category", "selected_place"),
        pk=pk,
        user=request.user,
    )


@student_only
def entry_list(request):
    entries = FreeTimeEntry.objects.filter(user=request.user).select_related(
        "category", "selected_place"
    )

    status = request.GET.get("status", "")
    if status in FreeTimeEntry.Status.values:
        entries = entries.filter(status=status)
    else:
        status = ""

    return render(request, "planner/entry_list.html", {
        "entries": entries,
        "status": status,
    })


@student_only
@require_http_methods(["GET", "POST"])
def entry_create(request):
    form = FreeTimeEntryForm(
        request.POST if request.method == "POST" else None,
        instance=FreeTimeEntry(user=request.user),
    )

    if request.method == "POST":
        if form.is_valid():
            entry = form.save()
            messages.success(request, "Free time saved. Here are places that fit.")
            return redirect("planner:detail", pk=entry.pk)

        messages.error(request, "Please fix the errors below.")

    return render(request, "planner/entry_form.html", {
        "form": form,
        "title": "Add free time",
    })


@student_only
def entry_detail(request, pk):
    entry = _own_entry(request, pk)
    recommendations = entry.recommended_places() if entry.is_planned else []

    return render(request, "planner/entry_detail.html", {
        "entry": entry,
        "recommendations": recommendations,
    })


@student_only
@require_http_methods(["GET", "POST"])
def entry_update(request, pk):
    entry = _own_entry(request, pk)

    if not entry.is_planned:
        messages.error(request, "Only planned free time can be edited.")
        return redirect("planner:detail", pk=entry.pk)

    form = FreeTimeEntryForm(
        request.POST if request.method == "POST" else None,
        instance=entry,
    )

    if request.method == "POST":
        if form.is_valid():
            with transaction.atomic():
                entry = form.save()
                fitting_ids = {
                    result["place"].pk
                    for result in entry.recommended_places()
                }

                if entry.selected_place_id and entry.selected_place_id not in fitting_ids:
                    entry.selected_place = None
                    entry.save(update_fields=["selected_place", "updated_at"])
                    messages.success(
                        request,
                        "Free time updated. Your place choice no longer fits, so it was cleared.",
                    )
                else:
                    messages.success(request, "Free time updated.")

            return redirect("planner:detail", pk=entry.pk)

        messages.error(request, "Please fix the errors below.")

    return render(request, "planner/entry_form.html", {
        "form": form,
        "title": "Edit free time",
    })


@student_only
@require_http_methods(["GET", "POST"])
def entry_delete(request, pk):
    entry = _own_entry(request, pk)

    if request.method == "POST":
        entry.delete()
        messages.success(request, "Free time deleted.")
        return redirect("planner:list")

    return render(request, "planner/entry_confirm_delete.html", {
        "entry": entry,
    })


@student_only
@require_POST
def choose_place(request, pk, place_id):
    entry = _own_entry(request, pk)

    if not entry.is_planned:
        messages.error(request, "You can only choose a place for planned free time.")
        return redirect("planner:detail", pk=entry.pk)

    match = next(
        (result["place"] for result in entry.recommended_places()
         if result["place"].pk == place_id),
        None,
    )

    if match is None:
        messages.error(request, "That place does not fit this free time.")
    else:
        entry.selected_place = match
        entry.save(update_fields=["selected_place", "updated_at"])
        messages.success(request, f"You chose {match.name}.")

    return redirect("planner:detail", pk=entry.pk)


@student_only
@require_POST
def clear_place(request, pk):
    entry = _own_entry(request, pk)
    entry.selected_place = None
    entry.save(update_fields=["selected_place", "updated_at"])
    messages.success(request, "Place choice cleared.")

    return redirect("planner:detail", pk=entry.pk)


@student_only
@require_POST
def set_status(request, pk):
    entry = _own_entry(request, pk)
    new_status = request.POST.get("status")

    if not entry.is_planned or new_status not in (
        FreeTimeEntry.Status.DONE,
        FreeTimeEntry.Status.CANCELLED,
    ):
        messages.error(request, "That status change is not allowed.")
    else:
        entry.status = new_status
        entry.save(update_fields=["status", "updated_at"])
        messages.success(
            request,
            f"Marked as {entry.get_status_display().lower()}.",
        )

    return redirect("planner:detail", pk=entry.pk)


@admin_only
def admin_entry_list(request):
    entries = FreeTimeEntry.objects.select_related(
        "user", "category", "selected_place"
    )

    status = request.GET.get("status", "")
    if status in FreeTimeEntry.Status.values:
        entries = entries.filter(status=status)
    else:
        status = ""

    q = request.GET.get("q", "").strip()
    if q:
        entries = entries.filter(
            Q(user__username__icontains=q)
            | Q(user__first_name__icontains=q)
            | Q(user__last_name__icontains=q)
        )

    return render(request, "planner/admin_entry_list.html", {
        "entries": entries.order_by("-date", "-start_time"),
        "status": status,
        "q": q,
    })
