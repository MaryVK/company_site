from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name = 'login'),
    path('register/', views.register_view, name = 'register'),
    path('logout/', views.logout_view, name = 'logout'),


    # Раздел Новости
    path('news/', views.news, name='news'),
    path('news/cardio/', views.news_category, {'category': 'cardio'}, name='news_cardio'),
    path('news/neuro/', views.news_category, {'category': 'neuro'}, name='news_neuro'),

    # Раздел Руководство
    path('management/', views.management, name='management'),

    # Раздел О центре
    path('about/', views.about, name='about'),

    # Раздел Контакты
    path('contacts/', views.contacts, name='contacts'),
    path('contacts/ukraine/', views.contacts_branch, {'country': 'ukraine'}, name='contacts_ukraine'),
    path('contacts/germany/', views.contacts_branch, {'country': 'germany'}, name='contacts_germany'),
    path('contacts/switzerland/', views.contacts_branch, {'country': 'switzerland'}, name='contacts_switzerland'),
    path('panel/', views.custom_admin, name='custom_admin'),
    path('api/diagnostics/', views.api_diagnostics_list, name='api_diagnostics'),
]

