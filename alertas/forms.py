from django import forms
from monitoreo.models import PuertoPon
from .models import NotaIncidencia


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


class NotaIncidenciaForm(forms.ModelForm):
    class Meta:
        model = NotaIncidencia
        fields = ["texto"]
        labels = {"texto": "Nota de seguimiento"}
        widgets = {"texto": forms.Textarea(attrs={"rows": 3})}
        error_messages = {"texto": {
            "required": "Escribe una nota de seguimiento.",
            "max_length": "La nota admite hasta 300 caracteres.",
        }}
