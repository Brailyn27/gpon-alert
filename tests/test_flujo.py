from datetime import datetime, timedelta, timezone

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import connection
from django.test import TestCase

from alertas.models import Incidencia, NotaIncidencia
from monitoreo.models import PuertoPon, Sondeo
from monitoreo.sondeos import registrar


class FlujoTest(TestCase):
    @classmethod
    def setUpClass(cls):
        # Las tablas del dominio son externas a las migraciones de Django.
        connection.ensure_connection()
        connection.connection.executescript(
            (settings.BASE_DIR / "crear_bd.sql").read_text(encoding="utf-8")
        )
        super().setUpClass()

    def setUp(self):
        self.puerto = PuertoPon.objects.get(pk=3)
        self.activas = Incidencia.objects.filter(puerto=self.puerto, cierre=None)

    def leer(self, minuto, cantidad, puerto=None):
        fecha = datetime(2026, 12, 15, 15, tzinfo=timezone.utc) + timedelta(minutes=minuto)
        estados = None if cantidad is None else {
            n: "CAIDA" if n <= cantidad else "EN_LINEA" for n in (1, 2, 3)
        }
        return registrar(puerto or self.puerto, fecha, estados)

    def test_panel(self):
        self.assertEqual(self.client.get("/").status_code, 302)
        self.client.force_login(get_user_model().objects.create_user("operador"))
        call_command("simular", "aislada")
        self.assertFalse(Incidencia.objects.filter(puerto_id=2, cierre=None).exists())
        self.assertContains(self.client.get("/"), "1 de 3 ONU caídas")
        call_command("simular", "colectiva")
        call_command("simular", "colectiva")
        self.assertEqual(Sondeo.objects.count(), 11)
        evento = self.activas.get()
        self.assertEqual(set(evento.afectadas.values_list("onu_id", flat=True)), {7, 8, 9})
        self.assertContains(self.client.get("/"), f'href="/incidencias/{evento.pk}/"', count=1)
        self.assertContains(self.client.get(f"/incidencias/{evento.pk}/"), "Caída", count=3)

    def test_confirmacion_y_recuperacion(self):
        self.leer(0, 0)
        self.leer(5, 3)
        self.assertFalse(self.activas.exists())
        self.leer(10, 3)
        evento = self.activas.get()
        self.leer(15, 3)
        self.leer(20, 1)
        self.leer(25, None)
        self.leer(30, 0)
        self.assertEqual(self.activas.get(), evento)
        fin = self.leer(35, 0)
        evento.refresh_from_db()
        self.assertEqual(evento.cierre, fin.fecha)

    def test_seguimiento_guarda_y_muestra_nota_en_su_incidencia(self):
        ruta = "/incidencias/1/"
        texto = "Se verificó el puerto en el panel."
        self.assertEqual(self.client.post(ruta, {"texto": texto}).status_code, 302)
        self.assertFalse(NotaIncidencia.objects.exists())
        operador = get_user_model().objects.create_user("operador")
        self.client.force_login(operador)

        respuesta = self.client.post(ruta, {"texto": f" {texto} "})

        self.assertRedirects(respuesta, ruta + "#seguimiento")
        nota = NotaIncidencia.objects.get()
        self.assertEqual((nota.incidencia_id, nota.autor, nota.texto), (1, operador, texto))
        self.assertContains(self.client.get(ruta), texto)
        self.assertNotContains(self.client.get("/incidencias/2/"), texto)
        self.assertEqual(NotaIncidencia.objects.count(), 1)

    def test_seguimiento_rechaza_notas_invalidas(self):
        self.client.force_login(get_user_model().objects.create_user("operador"))
        for texto, mensaje in (
            ("  ", "Escribe una nota de seguimiento."),
            ("a" * 301, "La nota admite hasta 300 caracteres."),
        ):
            with self.subTest(texto=texto):
                respuesta = self.client.post("/incidencias/1/", {"texto": texto})
                self.assertContains(respuesta, mensaje)
        self.assertFalse(NotaIncidencia.objects.exists())

    def test_puertos_separados(self):
        otro = PuertoPon.objects.get(pk=2)
        for minuto in (0, 5, 10):
            self.leer(minuto, 2 if minuto else 0)
            self.leer(minuto, 1 if minuto else 0, otro)
        self.assertEqual(Incidencia.objects.filter(cierre=None).count(), 1)

    def test_fuera_de_ventana(self):
        self.leer(0, 0)
        self.leer(1, 1)
        self.leer(15, 3)
        self.leer(20, 3)
        self.assertFalse(self.activas.exists())

    def test_fallo_interrumpe_confirmacion(self):
        self.leer(0, 0)
        self.leer(1, 3)
        self.leer(2, None)
        self.leer(3, 3)
        self.assertFalse(self.activas.exists())
