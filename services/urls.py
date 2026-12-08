from django.urls import path
from . import views

urlpatterns = [
    path('', views.diagnostics, name='diagnostics'),
]