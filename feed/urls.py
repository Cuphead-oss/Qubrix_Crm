from rest_framework import routers

from django.urls import path
from .views import Feed

urlpatterns = [
]

router = routers.SimpleRouter()
router.register(r'', Feed)
urlpatterns = router.urls