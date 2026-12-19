from django.db import transaction
from django.utils.timezone import is_naive

from alertas.deteccion import evaluar
from .models import LecturaOnu, Onu, Sondeo


@transaction.atomic
def registrar(puerto, fecha, estados):
    """Recibe el mapa número de ONU → estado, o None si falló el sondeo."""
    if is_naive(fecha):
        raise ValueError("La fecha requiere zona horaria.")
    inventario = dict(Onu.objects.filter(puerto=puerto).values_list("numero", "id"))
    if estados is not None and (
        not inventario or estados.keys() != inventario.keys()
        or not set(estados.values()) <= {"EN_LINEA", "CAIDA"}
    ):
        raise ValueError("Se requiere un estado válido por cada ONU del puerto.")

    resultado = "FALLIDO" if estados is None else "VALIDO"
    historial = Sondeo.objects.filter(puerto=puerto)
    existente = historial.filter(fecha=fecha).first()
    if existente:
        guardados = dict(existente.lecturaonu_set.values_list("onu__numero", "estado"))
        if existente.resultado != resultado or guardados != (estados or {}):
            raise ValueError("La fecha ya tiene otro sondeo.")
        return existente
    anterior = historial.order_by("-fecha").first()
    if anterior and fecha < anterior.fecha:
        raise ValueError("Los sondeos deben llegar en orden cronológico.")

    actual = Sondeo.objects.create(puerto=puerto, fecha=fecha, resultado=resultado)
    if estados is not None:
        LecturaOnu.objects.bulk_create([
            LecturaOnu(sondeo=actual, onu_id=inventario[numero], estado=estado)
            for numero, estado in estados.items()
        ])
        if anterior and anterior.resultado == "VALIDO":
            evaluar(anterior, actual)
    return actual
