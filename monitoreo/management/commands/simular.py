from datetime import datetime, timedelta, timezone

from django.core.management.base import BaseCommand
from django.db import transaction

from alertas.models import Incidencia
from monitoreo.models import PuertoPon
from monitoreo.sondeos import registrar


CASOS = {"aislada": ("1/1/2", 1), "colectiva": ("1/1/3", 3)}


class Command(BaseCommand):
    help = "Carga tres sondeos reproducibles del inventario de demostración."

    def add_arguments(self, parser):
        parser.add_argument("caso", choices=CASOS)

    @transaction.atomic
    def handle(self, caso, **options):
        codigo, cantidad = CASOS[caso]
        puerto = PuertoPon.objects.get(olt__nombre="OLT Piloto ZTE", codigo=codigo)
        inicio = datetime(2026, 12, 15, 15, tzinfo=timezone.utc)
        for minuto in (0, 5, 10):
            estados = {
                n: "CAIDA" if minuto and n <= cantidad else "EN_LINEA"
                for n in puerto.onu_set.values_list("numero", flat=True)
            }
            registrar(puerto, inicio + timedelta(minutes=minuto), estados)
        total = Incidencia.objects.filter(puerto=puerto, cierre=None).count()
        self.stdout.write(f"PON {codigo} | ONU caídas: {cantidad} | alertas activas: {total}")
