import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEBUG = os.environ.get("GPON_DEBUG", "1") == "1"
SECRET_KEY = os.environ.get("GPON_SECRET_KEY") or (
    "django-insecure-gpon-alert-local-demo" if DEBUG else ""
)
ALLOWED_HOSTS = (
    ["localhost", "127.0.0.1"] if DEBUG
    else os.environ.get("GPON_ALLOWED_HOSTS", "").split()
)
ROOT_URLCONF = "config.urls"
INSTALLED_APPS = [
    "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.staticfiles", "monitoreo", "alertas",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
]
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": ["django.contrib.auth.context_processors.auth"]},
}]
DATABASES = {"default": {
    "ENGINE": "django.db.backends.sqlite3",
    "NAME": BASE_DIR / "gpon_alert.sqlite3",
}}
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
LANGUAGE_CODE = "es"
TIME_ZONE = "America/Santo_Domingo"
USE_TZ = True
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "activas"
LOGOUT_REDIRECT_URL = "login"
GPON_UMBRAL = 3
GPON_VENTANA_MINUTOS = 10
