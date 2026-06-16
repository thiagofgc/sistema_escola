from django.contrib import admin
from django.urls import path, include  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('escola.urls')),  # Essa linha precisa estar idêntica a essa, com as barras
]