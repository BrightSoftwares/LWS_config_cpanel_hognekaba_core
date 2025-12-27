# -*- coding: utf-8 -*-
import os, sys

# source /home/c2159855c/virtualenv/public_html/hkstaging.clients.bright-softwares.com/3.9/bin/activate && cd /home/c2159855c/public_html/hkstaging.clients.bright-softwares.com

sys.path.insert(0, '/home/c2159855c/public_html/hkstaging.clients.bright-softwares.com')
sys.path.insert(1, '/home/c2159855c/virtualenv/public_html/hkstaging.clients.bright-softwares.com/3.9/lib/python3.6/site-packages')

# Use python from virtual env.
INTERP = os.path.expanduser("/home/c2159855c/virtualenv/public_html/hkstaging.clients.bright-softwares.com/3.9/bin/python")
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

os.environ['DJANGO_SETTINGS_MODULE'] = 'hognekaba_core.settings'
from django.core.wsgi import get_wsgi_application

# Use SatticFilesHandler in DEBUG mode
from django.conf import settings
from django.contrib.staticfiles.handlers import StaticFilesHandler
if settings.DEBUG:
    application = StaticFilesHandler(get_wsgi_application())
else:
    application = get_wsgi_application()