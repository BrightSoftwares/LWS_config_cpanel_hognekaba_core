from .base import *

DEBUG = True
# ALLOWED_HOSTS = ['.ngrok.io', 'localhost', '127.0.0.1', '565nq31tjk.execute-api.eu-west-1.amazonaws.com', 'hkdev.bright-softwares.com']
# Add the new API Gateway url
ALLOWED_HOSTS = ['.ngrok.io', 'localhost', '127.0.0.1', 'k5iybjrw1e.execute-api.eu-west-1.amazonaws.com',
                 'hkdev.bright-softwares.com', 'd1uf3fenmq0j3n.cloudfront.net']

INSTALLED_APPS += [
    'debug_toolbar',
    'django_s3_storage',
]

MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware', ]

# DEBUG TOOLBAR SETTINGS

DEBUG_TOOLBAR_PANELS = [
    'debug_toolbar.panels.versions.VersionsPanel',
    'debug_toolbar.panels.timer.TimerPanel',
    'debug_toolbar.panels.settings.SettingsPanel',
    'debug_toolbar.panels.headers.HeadersPanel',
    'debug_toolbar.panels.request.RequestPanel',
    'debug_toolbar.panels.sql.SQLPanel',
    'debug_toolbar.panels.staticfiles.StaticFilesPanel',
    'debug_toolbar.panels.templates.TemplatesPanel',
    'debug_toolbar.panels.cache.CachePanel',
    'debug_toolbar.panels.signals.SignalsPanel',
    'debug_toolbar.panels.logging.LoggingPanel',
    'debug_toolbar.panels.redirects.RedirectsPanel',
]


def show_toolbar(request):
    return True


DEBUG_TOOLBAR_CONFIG = {
    'INTERCEPT_REDIRECTS': False,
    'SHOW_TOOLBAR_CALLBACK': show_toolbar
}

# DATABASES = {
#    'default': {
#        'ENGINE': 'django.db.backends.sqlite3',
#        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
#    }
# }

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'u839277077_hognekaba_dev',
        'USER': 'u839277077_hognekaba_dev',
        'PASSWORD': 'Ag734gNABBgg734B34Bgg34NA7g7N6:AgN',
        'HOST': 'sql443.main-hosting.eu',
        'PORT': '3306',
        # 'OPTIONS': {
        #    'sslmode': 'verify-full',
        #    'sslrootcert': './certs/root.crt',
        # },
    },
}


CSRF_TRUSTED_ORIGINS = ['https://hkdev.bright-softwares.com', 'https://d1uf3fenmq0j3n.cloudfront.net',
                        'hkdev.bright-softwares.com', 'd1uf3fenmq0j3n.cloudfront.net']


STRIPE_PUBLIC_KEY = config('STRIPE_LIVE_PUBLIC_KEY')
STRIPE_SECRET_KEY = config('STRIPE_LIVE_SECRET_KEY')
TWILIO_ACCOUNT_SID = config('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = config('TWILIO_AUTH_TOKEN')


# USE_S3 = True
USE_S3 = config('USE_S3') == 'TRUE'
print("Are we going to use S3 ?", USE_S3)

if USE_S3:
    # aws settings
    AWS_ACCESS_KEY_ID = config('AWS_THE_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = config('AWS_THE_SECRET_ACCESS_KEY')
    AWS_STORAGE_BUCKET_NAME = config('AWS_STORAGE_BUCKET_NAME')
    AWS_DEFAULT_ACL = 'public-read'
    # f'{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com'
    AWS_S3_CUSTOM_DOMAIN = 'hkdev.bright-softwares.com'
    AWS_S3_OBJECT_PARAMETERS = {'CacheControl': 'max-age=86400'}
    # s3 static settings
    AWS_LOCATION = 'static'
    STATIC_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/{AWS_LOCATION}/'
    STATICFILES_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
else:
    # # STATIC_URL = '/staticfiles/'
    # STATIC_URL = 'static/'
    # STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

    STATIC_URL = '/static/'
    YOUR_S3_BUCKET = "zappa-hognekaba-u3wax8wo5-static"
    STATICFILES_STORAGE = "django_s3_storage.storage.StaticS3Storage"
    AWS_S3_BUCKET_NAME_STATIC = YOUR_S3_BUCKET
    # These next two lines will serve the static files directly
    # from the s3 bucket
    # AWS_S3_CUSTOM_DOMAIN = '%s.s3.amazonaws.com' % YOUR_S3_BUCKET
    # STATIC_URL = "https://%s/dev/" % AWS_S3_CUSTOM_DOMAIN

    # OR...if you create a fancy custom domain for your static files use:
    AWS_S3_PUBLIC_URL_STATIC = "https://hkdev.bright-softwares.com/"


STATICFILES_DIRS = (os.path.join(BASE_DIR, 'static'),)

MEDIA_URL = '/mediafiles/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'mediafiles')
