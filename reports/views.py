from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from accounts.decorators import role_required
from accounts.models import User
from places.models import Place

from .forms import ReportForm, ReportReviewForm
from .models import PlaceReport

student_only = role_required(User.Role.STUDENT)
admin_only = role_required(User.Role.ADMIN)


def _own_report(request, pk):
    """Students can only ever load their own reports. Others get a 404."""
    return get_object_or_404(PlaceReport.objects.select_related("place"), pk=pk, user=request.user)


# ---------------- student ----------------
@student_only
def my_reports(request):
    reports = PlaceReport.objects.filter(user=request.user).select_related("place")
    return render(request, "reports/my_reports.html", {"reports": reports})


@student_only
@require_http_methods(["GET", "POST"])
def report_create(request, place_id):
    place = get_object_or_404(Place, pk=place_id, is_active=True)
    form = ReportForm(request.POST or None, instance=PlaceReport(user=request.user, place=place))
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your report was sent to the admin.")
            return redirect("reports:mine")
        messages.error(request, "Please fix the errors below.")
    return render(request, "reports/report_form.html", {"form": form, "place": place, "title": f"Report a problem: {place.name}"})


@student_only
@require_http_methods(["GET", "POST"])
def report_update(request, pk):
    report = _own_report(request, pk)
    if not report.is_open:
        messages.error(request, "This report was already handled, so it can't be edited.")
        return redirect("reports:mine")
    form = ReportForm(request.POST or None, instance=report)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Your report was updated.")
            return redirect("reports:mine")
        messages.error(request, "Please fix the errors below.")
    return render(request, "reports/report_form.html", {"form": form, "place": report.place, "title": f"Edit report: {report.place.name}"})


@student_only
@require_http_methods(["GET", "POST"])
def report_delete(request, pk):
    report = _own_report(request, pk)
    if not report.is_open:
        messages.error(request, "This report was already handled, so it can't be deleted.")
        return redirect("reports:mine")
    if request.method == "POST":
        report.delete()
        messages.success(request, "Your report was deleted.")
        return redirect("reports:mine")
    return render(request, "reports/report_confirm_delete.html", {"report": report})


# ---------------- admin ----------------
@admin_only
def admin_report_list(request):
    status = request.GET.get("status", "open")
    reports = PlaceReport.objects.select_related("user", "place")
    if status in PlaceReport.Status.values:
        reports = reports.filter(status=status)
    else:
        status = ""
    return render(request, "reports/admin_report_list.html", {"reports": reports, "status": status})


@admin_only
@require_http_methods(["GET", "POST"])
def admin_report_review(request, pk):
    report = get_object_or_404(PlaceReport.objects.select_related("user", "place"), pk=pk)
    form = ReportReviewForm(request.POST or None, instance=report)
    if request.method == "POST":
        if form.is_valid():
            handled = form.save(commit=False)
            handled.handled_by = request.user if not handled.is_open else None
            handled.save()
            messages.success(request, f"Report marked as {handled.get_status_display().lower()}.")
            return redirect("reports:admin_list")
        messages.error(request, "Please fix the errors below.")
    return render(request, "reports/admin_report_review.html", {"report": report, "form": form})
