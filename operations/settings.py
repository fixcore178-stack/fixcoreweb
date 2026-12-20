import os
from datetime import timedelta
SECRET_KEY=os.environ['FIXCORE_SECRET']
ALLOWED_HOSTS=['localhost','127.0.0.1']
ROOT_URLCONF='urls'
TIME_ZONE='America/Port_of_Spain'
INSTALLED_APPS=['django.contrib.'+x for x in ['admin','auth','contenttypes','sessions','messages','staticfiles']]+['axes','import_export','desk']
MIDDLEWARE=['django.middleware.security.SecurityMiddleware','django.contrib.sessions.middleware.SessionMiddleware','django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware','django.contrib.auth.middleware.AuthenticationMiddleware','django.contrib.messages.middleware.MessageMiddleware','django.middleware.clickjacking.XFrameOptionsMiddleware','axes.middleware.AxesMiddleware']
AUTHENTICATION_BACKENDS=['axes.backends.AxesStandaloneBackend','django.contrib.auth.backends.ModelBackend']
AXES_FAILURE_LIMIT=5
AXES_COOLOFF_TIME=timedelta(minutes=15)
AUTH_PASSWORD_VALIDATORS=[{'NAME':'django.contrib.auth.password_validation.'+x+'Validator'} for x in ['MinimumLength','CommonPassword','NumericPassword','UserAttributeSimilarity']]
SESSION_COOKIE_SAMESITE='Strict'
SESSION_COOKIE_AGE=3600
DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':os.environ['FIXCORE_DB']}}
TEMPLATES=[dict(BACKEND='django.template.backends.django.DjangoTemplates',APP_DIRS=True,OPTIONS=dict(context_processors=['django.template.context_processors.request','django.contrib.auth.context_processors.auth','django.contrib.messages.context_processors.messages']))]
STATIC_URL='/static/'
IMPORT_EXPORT_USE_TRANSACTIONS=True
IMPORT_EXPORT_ESCAPE_FORMULAE_ON_EXPORT=True
IMPORT_EXPORT_IMPORT_PERMISSION_CODE='change'
IMPORT_EXPORT_EXPORT_PERMISSION_CODE='view'
DATA_UPLOAD_MAX_NUMBER_FIELDS=2000
