# # import environ
# # import os
# # from pathlib import Path
# #
# # BASE_DIR = Path(__file__).resolve().parent.parent
# #
# # # Initialize environment
# # env = environ.Env(
# #     DEBUG=(bool, False),
# #     USE_SQLITE=(bool, False),
# # )
# # environ.Env.read_env(BASE_DIR / ".env")  # 👈 Load .env file
# #
# # # Security
# # SECRET_KEY = env("SECRET_KEY", default="fallback-secret-key")
# # DEBUG = env.bool("DEBUG", default=True)
# # ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["*"])
# #
# # # Database
# # if env.bool("USE_SQLITE", default=True):
# #     DATABASES = {
# #         "default": {
# #             "ENGINE": "django.db.backends.sqlite3",
# #             "NAME": BASE_DIR / "db.sqlite3",
# #         }
# #     }
# # else:
# #     DATABASES = {
# #         "default": {
# #             "ENGINE": "django.db.backends.postgresql",
# #             "NAME": env("POSTGRES_DB"),
# #             "USER": env("POSTGRES_USER"),
# #             "PASSWORD": env("POSTGRES_PASSWORD"),
# #             "HOST": env("POSTGRES_HOST"),
# #             "PORT": env("POSTGRES_PORT"),
# #         }
# #     }
# import environ
# import os
# from pathlib import Path
#
# BASE_DIR = Path(__file__).resolve().parent.parent
#
# # Initialize environment
# env = environ.Env(
#     DEBUG=(bool, False),
#     USE_SQLITE=(bool, False),
# )
# environ.Env.read_env(BASE_DIR / ".env")  # 👈 Load .env file
#
# # Security
# SECRET_KEY = env("SECRET_KEY", default="fallback-secret-key")
# DEBUG = env.bool("DEBUG", default=True)
# ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["*"])
#
# # Installed apps
# INSTALLED_APPS = [
#     # Django apps
#     "django.contrib.admin",
#     "django.contrib.auth",
#     "django.contrib.contenttypes",
#     "django.contrib.sessions",
#     "django.contrib.messages",
#     "django.contrib.staticfiles",
#
#     # Third-party
#     "rest_framework",
#
#     # Local app
#     "crud",
# ]
#
# # Middleware
# MIDDLEWARE = [
#     "django.middleware.security.SecurityMiddleware",
#     "django.contrib.sessions.middleware.SessionMiddleware",
#     "django.middleware.common.CommonMiddleware",
#     "django.middleware.csrf.CsrfViewMiddleware",
#     "django.contrib.auth.middleware.AuthenticationMiddleware",
#     "django.contrib.messages.middleware.MessageMiddleware",
#     "django.middleware.clickjacking.XFrameOptionsMiddleware",
# ]
#
# # Root URL configuration
# ROOT_URLCONF = "demo_project.urls"
#
# # Templates
# TEMPLATES = [
#     {
#         "BACKEND": "django.template.backends.django.DjangoTemplates",
#         "DIRS": [BASE_DIR / "templates"],  # 👈 You can put templates here
#         "APP_DIRS": True,
#         "OPTIONS": {
#             "context_processors": [
#                 "django.template.context_processors.debug",
#                 "django.template.context_processors.request",
#                 "django.contrib.auth.context_processors.auth",
#                 "django.contrib.messages.context_processors.messages",
#             ],
#         },
#     },
# ]
#
# WSGI_APPLICATION = "demo_project.wsgi.application"
#
# # Database
# if env.bool("USE_SQLITE", default=True):
#     DATABASES = {
#         "default": {
#             "ENGINE": "django.db.backends.sqlite3",
#             "NAME": BASE_DIR / "db.sqlite3",
#         }
#     }
# else:
#     DATABASES = {
#         "default": {
#             "ENGINE": "django.db.backends.postgresql",
#             "NAME": env("POSTGRES_DB"),
#             "USER": env("POSTGRES_USER"),
#             "PASSWORD": env("POSTGRES_PASSWORD"),
#             "HOST": env("POSTGRES_HOST"),
#             "PORT": env("POSTGRES_PORT"),
#         }
#     }
#
# # Password validation
# AUTH_PASSWORD_VALIDATORS = [
#     {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
#     {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
#     {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
#     {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
# ]
#
# # Internationalization
# LANGUAGE_CODE = "en-us"
# TIME_ZONE = "UTC"
# USE_I18N = True
# USE_TZ = True
#
# # Static files
# STATIC_URL = "static/"
# #STATICFILES_DIRS = [BASE_DIR / "static"]
#
# # Default primary key field type
# DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

import environ
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Initialize environment
env = environ.Env(
    DEBUG=(bool, False),
    USE_SQLITE=(bool, True),
)
environ.Env.read_env(BASE_DIR / ".env")  # Load .env file

# Security
SECRET_KEY = env("SECRET_KEY", default="fallback-secret-key")
DEBUG = env.bool("DEBUG", default=False)
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["*"])

# Installed apps
INSTALLED_APPS = [
    # Django apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party
    "rest_framework",

    # Local app
    "crud",
]

# Middleware
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # Added for static files
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Root URL configuration
ROOT_URLCONF = "demo_project.urls"

# Templates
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

WSGI_APPLICATION = "demo_project.wsgi.application"

# Database
if env.bool("USE_SQLITE", default=True):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": env("POSTGRES_DB"),
            "USER": env("POSTGRES_USER"),
            "PASSWORD": env("POSTGRES_PASSWORD"),
            "HOST": env("POSTGRES_HOST"),
            "PORT": env("POSTGRES_PORT"),
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Internationalization
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"  # For Render deployment
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

# Default primary key field type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
