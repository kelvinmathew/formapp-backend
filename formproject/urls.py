from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Including the app urls
    path('api/', include('formapp.urls')),
]