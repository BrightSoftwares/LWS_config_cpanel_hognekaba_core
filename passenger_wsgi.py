import imp
import os
import sys


sys.path.insert(0, os.path.dirname(__file__))

wsgi = imp.load_source('wsgi', 'hognekaba_core/wsgi_itworks.py')
application = wsgi.application
