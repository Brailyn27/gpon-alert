from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.db import IntegrityError, OperationalError
from django.db.models import Count, OuterRef, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from monitoreo.models import LecturaOnu, Sondeo
from .forms import HistorialForm, NotaIncidenciaForm
from .models import Incidencia


def incidencias():
    return Incidencia.objects.select_related("puerto__olt").annotate(
        total_afectadas=Count("afectadas")
    ).order_by("-apertura", "-id")


@login_required
def activas(request):
    eventos = incidencias().filter(cierre__isnull=True)
    ultimo = Sondeo.objects.filter(puerto_id=OuterRef("puerto_id")).order_by("-fecha")
    sondeos = Sondeo.objects.filter(pk=ultimo.values("pk")[:1]).select_related(
        "puerto__olt"
    ).annotate(
        caidas=Count("lecturaonu", filter=Q(lecturaonu__estado="CAIDA")),
        total=Count("lecturaonu"),
    ).order_by("puerto__olt__nombre", "puerto__codigo")
    return render(request, "activas.html", {
        "eventos": eventos, "total": len(eventos), "sondeos": sondeos,
        "umbral": settings.GPON_UMBRAL, "ventana": settings.GPON_VENTANA_MINUTOS,
    })


@login_required
@require_http_methods(["GET", "HEAD", "POST"])
def detalle(request, pk):
    evento = get_object_or_404(incidencias(), pk=pk)
    form = NotaIncidenciaForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        nota = form.save(commit=False)
        nota.incidencia = evento
        nota.autor = request.user
        try:
            nota.save()
        except (IntegrityError, OperationalError):
            form.add_error(None, "No se pudo guardar la nota. Inténtalo de nuevo.")
        else:
            return redirect(reverse("detalle", args=[evento.pk]) + "#seguimiento")

    sondeos = Sondeo.objects.filter(puerto=evento.puerto).order_by("-fecha")
    if evento.cierre:
        sondeos = sondeos.filter(fecha__lte=evento.cierre)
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
        "form": form, "notas": evento.notas.select_related("autor"),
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
