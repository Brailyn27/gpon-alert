from django import forms
from monitoreo.models import PuertoPon


class HistorialForm(forms.Form):
    puerto = forms.ModelChoiceField(
        queryset=PuertoPon.objects.select_related("olt").order_by("olt__nombre", "codigo"),
        required=False,
        label="Puerto PON",
        empty_label="Todos los puertos",
    )
    fecha = forms.DateField(
        required=False,
        label="Fecha de apertura",
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        input_formats=["%Y-%m-%d"],
    )
