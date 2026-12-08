from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name='home'),

    # Раздел Новости
    path('news/', views.news, name='news'),
    path('news/cardio/', views.news_category, {'category': 'cardio'}, name='news_cardio'),
    path('news/neuro/', views.news_category, {'category': 'neuro'}, name='news_neuro'),
    path('news/<path:subpath>', views.news),

    # Раздел Руководство
    path('management/', views.management, name='management'),
    path('management/<path:subpath>', views.management),

    # Раздел О центре
    path('about/', views.about, name='about'),
    path('about/<path:subpath>', views.about),

    # Раздел Контакты
    path('contacts/', views.contacts, name='contacts'),
    path('contacts/ukraine/', views.contacts_branch, {'country': 'ukraine'}, name='contacts_ukraine'),
    path('contacts/germany/', views.contacts_branch, {'country': 'germany'}, name='contacts_germany'),
    path('contacts/switzerland/', views.contacts_branch, {'country': 'switzerland'}, name='contacts_switzerland'),
    path('contacts/<path:subpath>', views.contacts),
]
