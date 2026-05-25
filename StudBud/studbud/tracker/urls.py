from django.urls import path
from .views import test_rabbit

urlpatterns = [
    path("test-rabbit/", test_rabbit),
]