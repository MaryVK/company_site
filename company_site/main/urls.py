from . import views
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('', views.home, name='home'),

    path('news/', views.news, name='news'),
    path('news/<path:subpath>', views.news),

    path('management/', views.management, name='management'),
    path('management/<path:subpath>', views.management),

    path('about/', views.about, name='about'),
    path('about/<path:subpath>', views.about),

    path('contacts/', views.contacts, name='contacts'),
    path('contacts/<path:subpath>', views.contacts),
    path('contact/', views.contacts),
    path('contact/<path:subpath>', views.contacts),
]