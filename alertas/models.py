from django.conf import settings
from django.db import models
from monitoreo.models import Onu, PuertoPon


class Incidencia(models.Model):
    puerto = models.ForeignKey(PuertoPon, models.DO_NOTHING)
    apertura = models.DateTimeField()
    cierre = models.DateTimeField(null=True)

    class Meta:
        managed = False
        db_table = "incidencia"

    @property
    def duracion_minutos(self):
        if self.cierre is not None:
            return int((self.cierre - self.apertura).total_seconds() // 60)


class IncidenciaOnu(models.Model):
    incidencia = models.ForeignKey(Incidencia, models.DO_NOTHING, related_name="afectadas")
    onu = models.ForeignKey(Onu, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = "incidencia_onu"


class NotaIncidencia(models.Model):
    incidencia = models.ForeignKey(Incidencia, models.PROTECT, related_name="notas")
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, models.PROTECT)
    texto = models.CharField(max_length=300)
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creada", "-pk"]
