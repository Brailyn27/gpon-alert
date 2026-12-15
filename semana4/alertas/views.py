from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, render

from monitoreo.models import LecturaOnu, Sondeo
from .forms import HistorialForm
from .models import Incidencia


def incidencias():
    return Incidencia.objects.select_related("puerto__olt").annotate(
        total_afectadas=Count("afectadas")
    ).order_by("-apertura", "-id")


@login_required
def activas(request):
    eventos = incidencias().filter(cierre__isnull=True)
    return render(request, "activas.html", {"eventos": eventos, "total": len(eventos)})


@login_required
def detalle(request, pk):
    evento = get_object_or_404(incidencias(), pk=pk)
    sondeos = Sondeo.objects.filter(puerto=evento.puerto).order_by("-fecha")
    ultimo = sondeos.first()
    valido = sondeos.filter(resultado="VALIDO").first()
    estados = {}
    if valido:
        estados = dict(
            LecturaOnu.objects.filter(sondeo=valido).values_list("onu_id", "estado")
        )
    afectadas = [
        (enlace.onu.numero, estados.get(enlace.onu_id, "SIN_DATOS"))
        for enlace in evento.afectadas.select_related("onu").order_by("onu__numero")
    ]
    return render(request, "detalle.html", {
        "evento": evento, "ultimo": ultimo, "valido": valido, "afectadas": afectadas,
    })


@login_required
def historial(request):
    form = HistorialForm(request.GET)
    eventos = incidencias().none()
    if form.is_valid():
        eventos = incidencias().filter(cierre__isnull=False)
        puerto = form.cleaned_data["puerto"]
        fecha = form.cleaned_data["fecha"]
        if puerto:
            eventos = eventos.filter(puerto=puerto)
        if fecha:
            eventos = eventos.filter(apertura__date=fecha)
    return render(request, "historial.html", {"form": form, "eventos": eventos, "request_get": bool(request.GET)})
