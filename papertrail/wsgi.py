<<<<<<< HEAD
"""
WSGI config for PaperTrail project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PaperTrail.settings')

application = get_wsgi_application()
=======
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "PaperTrail.settings")
application = get_wsgi_application()
 
>>>>>>> cc2be5880203d1610b89f4d7ea77b8047003dc5b
