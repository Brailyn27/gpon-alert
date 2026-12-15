from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path
from alertas import views

urlpatterns = [
    path("acceso/", LoginView.as_view(template_name="acceso.html"), name="login"),
    path("salir/", LogoutView.as_view(), name="logout"),
    path("", views.activas, name="activas"),
    path("incidencias/<int:pk>/", views.detalle, name="detalle"),
    path("historial/", views.historial, name="historial"),
]
