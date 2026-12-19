from django.db import models


class Olt(models.Model):
    nombre = models.TextField()

    class Meta:
        managed = False
        db_table = "olt"


class PuertoPon(models.Model):
    olt = models.ForeignKey(Olt, models.DO_NOTHING)
    codigo = models.TextField()

    class Meta:
        managed = False
        db_table = "puerto_pon"

    def __str__(self):
        return f"{self.olt.nombre} · PON {self.codigo}"


class Onu(models.Model):
    puerto = models.ForeignKey(PuertoPon, models.DO_NOTHING)
    numero = models.IntegerField()

    class Meta:
        managed = False
        db_table = "onu"


class Sondeo(models.Model):
    puerto = models.ForeignKey(PuertoPon, models.DO_NOTHING)
    fecha = models.DateTimeField()
    resultado = models.TextField()

    class Meta:
        managed = False
        db_table = "sondeo"


class LecturaOnu(models.Model):
    sondeo = models.ForeignKey(Sondeo, models.DO_NOTHING)
    onu = models.ForeignKey(Onu, models.DO_NOTHING)
    estado = models.TextField()

    class Meta:
        managed = False
        db_table = "lectura_onu"
