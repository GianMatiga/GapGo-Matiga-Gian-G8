from django import forms

from .models import PlaceReport


class ReportForm(forms.ModelForm):
    """Used by students to file or edit a report."""

    class Meta:
        model = PlaceReport
        fields = ("issue_type", "description")
        widgets = {"description": forms.Textarea(attrs={"rows": 4, "maxlength": 500})}
        labels = {"issue_type": "What is wrong?", "description": "Tell us more (what should it be?)"}

    def clean_description(self):
        return self.cleaned_data["description"].strip()

    def clean(self):
        cleaned = super().clean()
        issue_type = cleaned.get("issue_type")
        user, place = self.instance.user, self.instance.place
        if issue_type:
            duplicate = (
                PlaceReport.objects.filter(user=user, place=place, issue_type=issue_type, status=PlaceReport.Status.OPEN)
                .exclude(pk=self.instance.pk)
                .exists()
            )
            if duplicate:
                self.add_error("issue_type", "You already have an open report about this problem for this place.")
        return cleaned


class ReportReviewForm(forms.ModelForm):
    """Used by admins to resolve or dismiss a report."""

    class Meta:
        model = PlaceReport
        fields = ("status", "admin_note")
        widgets = {"admin_note": forms.Textarea(attrs={"rows": 3, "maxlength": 500})}
        labels = {"admin_note": "Note to the student"}

    def clean(self):
        cleaned = super().clean()
        status = cleaned.get("status")
        note = (cleaned.get("admin_note") or "").strip()
        cleaned["admin_note"] = note
        if status == PlaceReport.Status.DISMISSED and not note:
            self.add_error("admin_note", "Please explain why the report is dismissed.")
        return cleaned
