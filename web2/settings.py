# web2/settings.py
import os
from pathlib import Path

# from dotenv import load_dotenv  # <-- 1. IMPORTAR A BIBLIOTECA

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# <-- 2. CHAMAR A FUNÇÃO PARA CARREGAR O ARQUIVO .ENV
# load_dotenv(BASE_DIR / ".env")

# <-- 3. LER TODAS AS VARIÁVEIS SENSÍVEIS DO .ENV
SECRET_KEY = "1561531451.knmjkbjkklnmklnlk"
# Ativar o modo de debug para ver os erros na tela
DEBUG = True

ALLOWED_HOSTS = [
    "88a4ddf70a5e4c3a85f075f9c63c5cd9.vfs.cloud9.us-east-1.amazonaws.com",
    "localhost",
    "127.0.0.1",
    "3.231.215.173",
    "3.89.243.33",
]

# CSRF_TRUSTED_ORIGINS = [
#    'https://88a4ddf70a5e4c3a85f075f9c63c5cd9.vfs.cloud9.us-east-1.amazonaws.com'
# ]

# Application definition
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
    "django_otp",
    "django_otp.plugins.otp_totp",
    "cofre",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django_otp.middleware.OTPMiddleware",
    "cofre.middleware.TwoFactorMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "allauth.account.middleware.AccountMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
]

ROOT_URLCONF = "web2.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "web2.wsgi.application"

# DATABASES = {
#    "default": {
#        "ENGINE": "django.db.backends.sqlite3",
#        "NAME": BASE_DIR / "db.sqlite3",
#    }
# }

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("DB_NAME", "meubanco"),
        "USER": os.environ.get("DB_USER", "usuario"),
        "PASSWORD": os.environ.get("DB_PASSWORD", "senha"),
        "HOST": os.environ.get(
            "DB_HOST", "db"
        ),  # 'db' é o nome do serviço no docker-compose
        "PORT": "5432",
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend",
    "cofre.backends.EmailOrUsernameBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
]

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

SITE_ID = 1
SOCIALACCOUNT_EMAIL_VERIFICATION = "none"
SOCIALACCOUNT_EMAIL_REQUIRED = False

LOGIN_REDIRECT_URL = "/dashboard/"
LOGOUT_REDIRECT_URL = "/login/"
LOGIN_URL = "login"

SOCIALACCOUNT_PROVIDERS = {
    "google": {
        "APP": {
            "client_id": "392635830187-llpniqtd287gi2jreptfri983ds92244.apps.googleusercontent.com",
            "secret": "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",
            "key": "",
        },
        "SCOPE": [
            "profile",
            "email",
        ],
        "AUTH_PARAMS": {
            "access_type": "online",
        },
    }
}

# Chave de Criptografia
# FERNET_KEY = os.getenv("FERNET_KEY")
FERNET_KEY = "bHB2eXJxc3R1dnd4eXphYmNkZWZnaGlqa2xtbm9wcXI="

# Configurações de Email
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD")
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL")

# URL do site para links de reset
SITE_URL = os.getenv("SITE_URL", "http://localhost:8000")
