from django import forms

from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("rating", "comment")
        widgets = {"comment": forms.Textarea(attrs={"rows": 4, "maxlength": 500})}
        labels = {"comment": "Comment (optional, up to 500 characters)"}

    def clean_comment(self):
        return self.cleaned_data["comment"].strip()
