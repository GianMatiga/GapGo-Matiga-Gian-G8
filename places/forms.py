from django import forms

from .models import Place


class PlaceForm(forms.ModelForm):
    class Meta:
        model = Place
        fields = (
            "name", "category", "address", "description", "walking_minutes",
            "min_stay_minutes", "opening_time", "closing_time", "price_range",
            "latitude", "longitude", "is_active",
        )
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "opening_time": forms.TimeInput(format="%H:%M", attrs={"type": "time"}),
            "closing_time": forms.TimeInput(format="%H:%M", attrs={"type": "time"}),
            "latitude": forms.NumberInput(attrs={"step": "any"}),
            "longitude": forms.NumberInput(attrs={"step": "any"}),
        }
