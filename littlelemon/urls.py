from django.contrib import admin
from django.urls import path, include
from restaurant.home import home

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include('restaurant.urls')),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]
