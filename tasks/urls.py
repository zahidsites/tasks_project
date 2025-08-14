from django.urls import path
from tasks.views import test
urlpatterns = [
    path('test', test)
]