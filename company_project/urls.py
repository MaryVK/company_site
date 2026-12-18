from django.contrib import admin
from django.urls import path, include, re_path
from main import views as main_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/diagnostics/', main_views.api_diagnostics_list, name='api_diagnostics'),
    path('diagnostics/', include('services.urls')),
    path('', include('main.urls')),

    re_path(r'^.*$', main_views.redirect_to_home),
]
